#!/usr/bin/env python3
"""Zero-dependency local Web Studio for LexiPrism (stdlib ThreadingHTTPServer)."""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import threading
import uuid
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, Optional

from src.knowledge import DomainKnowledgeBase, list_available_domains
from src.llm_client import (
    BaseLLMClient,
    DemoMockClient,
    OpenAICompatibleClient,
    load_dotenv,
)
from src.pipeline import LexiPrismPipeline

ROOT_DIR = Path(__file__).resolve().parent
WEB_DIR = ROOT_DIR / "web"
OUTPUTS_DIR = ROOT_DIR / "outputs"


class StudioState:
    """Thread-safe in-memory session and runtime API configuration manager."""

    def __init__(self, force_demo: bool = False) -> None:
        load_dotenv()
        self.lock = threading.Lock()
        self.sessions: Dict[str, LexiPrismPipeline] = {}
        self.force_demo = force_demo
        self.api_config: Dict[str, str] = {
            "api_key": os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY", ""),
            "base_url": (
                os.environ.get("LLM_BASE_URL")
                or os.environ.get("OPENAI_BASE_URL")
                or "https://api.deepseek.com/v1"
            ),
            "model": os.environ.get("LLM_MODEL") or "deepseek-chat",
        }

    def build_client(self, kb: DomainKnowledgeBase) -> BaseLLMClient:
        if not self.force_demo and self.api_config.get("api_key"):
            return OpenAICompatibleClient(
                api_key=self.api_config["api_key"],
                base_url=self.api_config["base_url"],
                model=self.api_config["model"],
            )
        return DemoMockClient(kb)

    def get_status(self) -> Dict[str, Any]:
        using_api = (not self.force_demo) and bool(self.api_config.get("api_key"))
        return {
            "name": "LexiPrism",
            "version": "1.0.0",
            "mode": "api" if using_api else "demo",
            "model": self.api_config["model"] if using_api else "offline-lexicon-engine",
            "base_url": self.api_config["base_url"],
            "has_api_key": bool(self.api_config.get("api_key")),
            "domains": list_available_domains(),
        }

    def update_config(
        self, api_key: str, base_url: str, model: str, use_demo: bool = False
    ) -> Dict[str, Any]:
        with self.lock:
            self.force_demo = use_demo
            if api_key is not None:
                self.api_config["api_key"] = api_key.strip()
            if base_url:
                self.api_config["base_url"] = base_url.strip().rstrip("/")
            if model:
                self.api_config["model"] = model.strip()
            for pipe in self.sessions.values():
                pipe.client = self.build_client(pipe.kb)
                pipe.compiler.client = pipe.client
        return self.get_status()

    def create_session(self, domain: str = "aigc") -> tuple[str, LexiPrismPipeline]:
        kb = DomainKnowledgeBase(domain=domain)
        client = self.build_client(kb)
        pipeline = LexiPrismPipeline(client=client, knowledge_base=kb)
        sid = uuid.uuid4().hex[:12]
        with self.lock:
            self.sessions[sid] = pipeline
        return sid, pipeline

    def get_session(self, sid: str) -> Optional[LexiPrismPipeline]:
        with self.lock:
            return self.sessions.get(sid)


def make_handler(state: StudioState):
    class StudioRequestHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _send_json(self, status: int, payload: Dict[str, Any]) -> None:
            raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def _read_json_body(self) -> Dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                return {}
            body = self.rfile.read(length).decode("utf-8")
            return json.loads(body) if body.strip() else {}

        def _serve_static(self, rel_path: str) -> None:
            clean = rel_path.lstrip("/") or "index.html"
            target = (WEB_DIR / clean).resolve()
            if not str(target).startswith(str(WEB_DIR.resolve())) or not target.is_file():
                self.send_error(HTTPStatus.NOT_FOUND, "File not found")
                return
            mime, _ = mimetypes.guess_type(str(target))
            data = target.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", f"{mime or 'application/octet-stream'}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:  # noqa: N802
            path = self.path.split("?", 1)[0]
            if path == "/api/status":
                self._send_json(HTTPStatus.OK, state.get_status())
                return
            if path.startswith("/api/domains/"):
                domain_id = path.rsplit("/", 1)[-1].strip()
                try:
                    kb = DomainKnowledgeBase(domain=domain_id)
                    self._send_json(HTTPStatus.OK, kb.data)
                except Exception as exc:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": str(exc)})
                return
            if path.startswith("/api/sessions/"):
                sid = path.rsplit("/", 1)[-1]
                pipe = state.get_session(sid)
                if not pipe:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "会话不存在"})
                    return
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "session_id": sid,
                        "history": [h.to_api_dict() for h in pipe.history],
                    },
                )
                return
            self._serve_static("index.html" if path == "/" else path)

        def do_POST(self) -> None:  # noqa: N802
            path = self.path.split("?", 1)[0]
            try:
                body = self._read_json_body()
            except json.JSONDecodeError:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "无效的 JSON 请求体"})
                return

            try:
                if path == "/api/config":
                    updated = state.update_config(
                        api_key=body.get("api_key", ""),
                        base_url=body.get("base_url", ""),
                        model=body.get("model", ""),
                        use_demo=bool(body.get("use_demo", False)),
                    )
                    self._send_json(HTTPStatus.OK, updated)
                    return

                if path == "/api/generate":
                    prompt = str(body.get("prompt", "")).strip()
                    if not prompt:
                        self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Prompt is required"})
                        return
                    task_type = str(body.get("task_type", "auto"))
                    domain = str(body.get("domain", "aigc"))
                    lang = str(body.get("lang", "en"))
                    sid, pipe = state.create_session(domain=domain)
                    turn = pipe.generate(prompt, task_type=task_type, lang=lang)
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "session_id": sid,
                            "turn": turn.to_api_dict(),
                            "history": [h.to_api_dict() for h in pipe.history],
                        },
                    )
                    return

                if path == "/api/revise":
                    sid = str(body.get("session_id", ""))
                    feedback = str(body.get("feedback", "")).strip()
                    lang = str(body.get("lang", "en"))
                    pipe = state.get_session(sid)
                    if not pipe:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Session expired, please start a new compilation"})
                        return
                    if not feedback:
                        self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Revision feedback is required"})
                        return
                    turn = pipe.revise(feedback, lang=lang)
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "session_id": sid,
                            "turn": turn.to_api_dict(),
                            "history": [h.to_api_dict() for h in pipe.history],
                        },
                    )
                    return

                if path == "/api/undo":
                    sid = str(body.get("session_id", ""))
                    pipe = state.get_session(sid)
                    if not pipe:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "会话不存在"})
                        return
                    reverted = pipe.undo()
                    if reverted is None:
                        self._send_json(HTTPStatus.BAD_REQUEST, {"error": "已经是 v1，无法继续撤销"})
                        return
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "session_id": sid,
                            "turn": reverted.to_api_dict(),
                            "history": [h.to_api_dict() for h in pipe.history],
                        },
                    )
                    return

                if path == "/api/export":
                    sid = str(body.get("session_id", ""))
                    pipe = state.get_session(sid)
                    if not pipe or not pipe.current:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "当前没有可导出的版本"})
                        return
                    files = pipe.export_session(OUTPUTS_DIR)
                    self._send_json(
                        HTTPStatus.OK,
                        {
                            "version": pipe.current.ir.version,
                            "markdown_path": str(files["markdown"]),
                            "json_path": str(files["json"]),
                            "markdown_content": pipe.render_export_markdown(),
                        },
                    )
                    return

                self._send_json(HTTPStatus.NOT_FOUND, {"error": f"未知接口: {path}"})
            except Exception as exc:
                self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(exc)})

    return StudioRequestHandler


def create_server(
    host: str = "127.0.0.1", port: int = 8765, force_demo: bool = False
) -> tuple[ThreadingHTTPServer, StudioState]:
    state = StudioState(force_demo=force_demo)
    server = ThreadingHTTPServer((host, port), make_handler(state))
    return server, state


def main() -> None:
    parser = argparse.ArgumentParser(description="LexiPrism Web Studio")
    parser.add_argument("--host", default="127.0.0.1", help="监听地址（默认 127.0.0.1）")
    parser.add_argument("--port", type=int, default=8765, help="监听端口（默认 8765）")
    parser.add_argument("--demo", action="store_true", help="强制启用离线 Demo 模式")
    parser.add_argument("--no-browser", action="store_true", help="启动时不自动打开浏览器")
    args = parser.parse_args()

    server, state = create_server(host=args.host, port=args.port, force_demo=args.demo)
    url = f"http://{args.host}:{args.port}"
    status = state.get_status()

    print("=" * 72)
    print("  LexiPrism Studio")
    print(f"  URL  : {url}")
    print(f"  Mode : {'LLM API (' + status['model'] + ')' if status['mode'] == 'api' else 'Offline Demo'}")
    print("  Press Ctrl+C to stop.")
    print("=" * 72)

    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
