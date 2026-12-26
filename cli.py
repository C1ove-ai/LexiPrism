#!/usr/bin/env python3
"""Interactive Multi-Round CLI for LexiPrism."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.knowledge import DomainKnowledgeBase
from src.llm_client import DemoMockClient, OpenAICompatibleClient, load_dotenv
from src.pipeline import LexiPrismPipeline
from src.renderer import render_turn_result


HELP_TEXT = """
可用命令：
  直接输入修改意见   -> 进入下一轮增量返修
  满意 / ok / /done -> 确认定稿并导出 Markdown + JSON 至 outputs/
  /mode t2v         -> 仅展示 T2V 端到端视频 Prompt
  /mode dual        -> 展示双段动画工作流（首帧 T2I + I2V 动态）
  /mode t2i         -> 展示 T2I 单帧大片 Prompt
  /mode all         -> 一次性展示全部 4 套编译方言
  /ir               -> 查看当前版本的底层 IntentIR JSON
  /undo             -> 撤销上一轮返修
  /history          -> 查看所有迭代版本
  /export           -> 导出当前版本
  /new              -> 开启新需求
  /quit             -> 退出
""".strip()

SATISFIED_WORDS = {"满意", "很满意", "可以", "可以了", "定稿", "ok", "yes", "y", "/done", "done"}


def build_pipeline(force_demo: bool = False, domain: str = "aigc") -> LexiPrismPipeline:
    load_dotenv()
    kb = DomainKnowledgeBase(domain=domain)
    if force_demo:
        client = DemoMockClient(kb)
    else:
        try:
            client = OpenAICompatibleClient()
        except ValueError as err:
            print(f"[提示] {err}")
            print("[提示] 已切换至内置离线 Demo 模式。\n")
            client = DemoMockClient(kb)
    return LexiPrismPipeline(client=client, knowledge_base=kb)


def run_interactive(
    pipeline: LexiPrismPipeline,
    initial_prompt: str | None = None,
    display_mode: str = "t2v",
) -> None:
    export_dir = Path(__file__).resolve().parent / "outputs"

    print("\n" + "=" * 76)
    print("  LexiPrism CLI — Intent Compiler（大白话 → 专业术语 · 支持多轮返修）")
    print(f"  运行模式: {'离线 Demo' if pipeline.client.mode_name == 'demo' else 'LLM API'} | 领域: {pipeline.kb.domain_id}")
    print("  输入 /help 查看命令，输入 /quit 退出。")
    print("=" * 76)

    while True:
        if initial_prompt:
            raw_input_text = initial_prompt
            initial_prompt = None
            print(f"\n[输入] > {raw_input_text}")
        else:
            try:
                raw_input_text = input("\n请输入你的大白话需求（或 /quit 退出）> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\n已退出。")
                return

        if not raw_input_text:
            continue
        if raw_input_text.lower() in ("/quit", "quit", "exit"):
            print("已退出。")
            return
        if raw_input_text.lower() == "/help":
            print("\n" + HELP_TEXT)
            continue

        print("\n正在编译（意图诊断 -> 词库召回 -> IR 重构 -> 方言编译 -> 保真质检）...")
        try:
            turn = pipeline.generate(raw_input_text, task_type="auto")
        except Exception as exc:
            print(f"\n[错误] 编译失败：{exc}")
            continue

        effective_mode = (
            "t2i"
            if display_mode == "t2v" and turn.ir.meta.task_type == "image"
            else display_mode
        )
        print("\n" + render_turn_result(turn, display_mode=effective_mode))

        while True:
            try:
                feedback = input(
                    "\n是否满意当前版本？输入「满意」定稿，或直接输入修改意见返修（/mode all / /undo / /help）> "
                ).strip()
            except (EOFError, KeyboardInterrupt):
                print("\n已退出。")
                return

            if not feedback:
                continue

            low = feedback.lower()
            if low in ("/quit", "quit", "exit"):
                print("已退出。")
                return
            if low == "/help":
                print("\n" + HELP_TEXT)
                continue
            if low == "/new":
                print("\n--- 已开启新创作任务 ---")
                break
            if low.startswith("/mode"):
                parts = low.split()
                if len(parts) == 2 and parts[1] in ("t2v", "dual", "i2v", "t2i", "all"):
                    display_mode = parts[1]
                    if pipeline.current:
                        print("\n" + render_turn_result(pipeline.current, display_mode=display_mode))
                else:
                    print("用法: /mode t2v | dual | t2i | all")
                continue
            if low == "/ir":
                if pipeline.current:
                    print(json.dumps(pipeline.current.ir.to_dict(), ensure_ascii=False, indent=2))
                continue
            if low == "/history":
                for h in pipeline.history:
                    tag = "首轮" if not h.is_revision else "返修"
                    print(f"  - v{h.ir.version} [{tag}] {h.user_input} | 质检 {h.drift_check.score}/100")
                continue
            if low == "/undo":
                reverted = pipeline.undo()
                if reverted is None:
                    print("已经是 v1，无法继续撤销。")
                else:
                    print("\n" + render_turn_result(reverted, display_mode=display_mode))
                continue
            if low == "/export":
                files = pipeline.export_session(export_dir)
                print(f"\n已导出：\n  - Markdown: {files['markdown']}\n  - IR JSON : {files['json']}")
                continue
            if low in SATISFIED_WORDS:
                files = pipeline.export_session(export_dir)
                print(
                    f"\nv{pipeline.current.ir.version} 已确认定稿并导出：\n"
                    f"  - Markdown: {files['markdown']}\n"
                    f"  - IR JSON : {files['json']}\n"
                )
                break

            print("\n正在按修改意见执行增量返修...")
            try:
                revised_turn = pipeline.revise(feedback)
            except Exception as exc:
                print(f"\n[错误] 返修失败：{exc}")
                continue
            print("\n" + render_turn_result(revised_turn, display_mode=display_mode))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="LexiPrism CLI — Domain-Aware Intent Compiler with Multi-Round Revisions"
    )
    parser.add_argument("--demo", action="store_true", help="使用离线 Demo 引擎")
    parser.add_argument("--domain", default="aigc", help="领域包 ID（默认 aigc）")
    parser.add_argument(
        "--mode",
        choices=["t2v", "dual", "t2i", "all"],
        default="t2v",
        help="默认展示的编译视图",
    )
    parser.add_argument("-p", "--prompt", type=str, default=None, help="首轮输入需求")
    args = parser.parse_args()

    pipeline = build_pipeline(force_demo=args.demo, domain=args.domain)
    run_interactive(pipeline, initial_prompt=args.prompt, display_mode=args.mode)


if __name__ == "__main__":
    main()
