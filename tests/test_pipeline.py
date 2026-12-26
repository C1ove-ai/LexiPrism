"""End-to-end unit tests for LexiPrism core pipeline, domain packs, and Web Studio API."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

from src.knowledge import DomainKnowledgeBase, list_available_domains
from src.llm_client import DemoMockClient
from src.pipeline import LexiPrismPipeline
from src.renderer import render_turn_result
from web_app import create_server


class TestLexiPrismPipeline(unittest.TestCase):
    def setUp(self) -> None:
        self.kb = DomainKnowledgeBase(domain="aigc")
        self.client = DemoMockClient(self.kb)
        self.pipeline = LexiPrismPipeline(client=self.client, knowledge_base=self.kb)

    def test_domain_packs_discovery(self) -> None:
        domains = list_available_domains()
        ids = {d["id"] for d in domains}
        for expected in ("aigc", "ecommerce_photo", "ui_design", "architecture", "music_audio", "coding"):
            self.assertIn(expected, ids)
        aigc_pack = next(d for d in domains if d["id"] == "aigc")
        self.assertGreaterEqual(aigc_pack["term_count"], 50)

    def test_initial_generate_and_multi_round_revision_loop(self) -> None:
        raw_input = (
            "我想做一段5秒的国风动画，一个小女孩在竹林里打伞走路，突然起风了，"
            "落叶飞起来，感觉很唯美、有点孤单，像电影一样高级。"
        )
        turn1 = self.pipeline.generate(raw_input, task_type="auto")

        self.assertEqual(turn1.ir.version, 1)
        self.assertEqual(turn1.ir.meta.task_type, "video")
        self.assertFalse(turn1.is_revision)
        self.assertEqual(turn1.ir.meta.duration_sec, 5)
        self.assertTrue(turn1.compiled.t2v_prompt)
        self.assertTrue(turn1.compiled.i2v_keyframe_prompt)
        self.assertTrue(turn1.compiled.i2v_motion_prompt)
        self.assertGreaterEqual(len(turn1.ir.leverage_terms), 3)
        term_names = [t.term for t in turn1.ir.leverage_terms]
        self.assertEqual(len(term_names), len(set(term_names)))
        self.assertNotIn("secondary motion", turn1.ir.visual_spec.camera.movement.lower())
        self.assertTrue(turn1.drift_check.passed)

        orig_anchors = list(turn1.ir.visual_spec.subject.consistency_anchors)
        orig_style = turn1.ir.visual_spec.art_texture.style

        turn2 = self.pipeline.revise("不要那么孤单，改成夕阳温暖治愈的感觉，镜头改成缓慢推近看她的表情")
        self.assertEqual(turn2.ir.version, 2)
        self.assertTrue(turn2.is_revision)
        self.assertGreaterEqual(len(turn2.revision_deltas), 2)
        self.assertIn("golden hour", turn2.ir.visual_spec.lighting_color.lighting.lower())
        self.assertIn("push-in", turn2.ir.visual_spec.camera.movement.lower())
        self.assertEqual(turn2.ir.visual_spec.subject.consistency_anchors, orig_anchors)
        self.assertEqual(turn2.ir.visual_spec.art_texture.style, orig_style)

        turn3 = self.pipeline.revise("换成3D皮克斯动画风格，时长改成8秒，再加一点细雨")
        self.assertEqual(turn3.ir.version, 3)
        self.assertEqual(turn3.ir.meta.duration_sec, 8)
        self.assertEqual(turn3.ir.meta.medium, "pixar_3d_stylized")
        self.assertIn("rain", turn3.ir.visual_spec.staging.background.lower())
        self.assertTrue(turn3.drift_check.passed)

        rendered = render_turn_result(turn3, display_mode="all")
        self.assertIn("给 AI 的专业指令", rendered)
        self.assertIn("通俗解释与术语对照", rendered)
        self.assertIn("本轮增量修改明细", rendered)
        self.assertIn("推荐微调方向", rendered)

        reverted = self.pipeline.undo()
        self.assertIsNotNone(reverted)
        assert reverted is not None
        self.assertEqual(reverted.ir.version, 2)

        with tempfile.TemporaryDirectory() as tmpdir:
            files = self.pipeline.export_session(Path(tmpdir))
            self.assertTrue(files["json"].exists())
            self.assertTrue(files["markdown"].exists())

    def test_baize_image_mode_and_haute_couture_revision(self) -> None:
        t1 = self.pipeline.generate(
            "我想要一张以山海经生物-白泽为原型的拟人形象（女生），画风要像日系的漫画一样，穿着现代前卫，画面有张力和强透视感",
            task_type="auto",
        )
        self.assertEqual(t1.ir.meta.task_type, "image")
        self.assertEqual(t1.ir.meta.medium, "japanese_manga_color_cover")
        orig_style = t1.ir.visual_spec.art_texture.style

        t2 = self.pipeline.revise("衣服的设计可以参考巴黎时装秀和名牌设计")
        self.assertEqual(t2.ir.version, 2)
        self.assertIn("paris haute couture", t2.ir.visual_spec.subject.wardrobe.lower())
        self.assertEqual(t2.ir.visual_spec.art_texture.style, orig_style)
        self.assertTrue(t2.drift_check.passed)

    def test_shuihu_ink_video_mode_and_character_swap(self) -> None:
        t1 = self.pipeline.generate("水浒传人物，2d水墨风，炫酷特效打斗", task_type="video")
        self.assertEqual(t1.ir.meta.task_type, "video")
        self.assertEqual(t1.ir.meta.medium, "chinese_ink_sakuga")
        self.assertIn("feibai", t1.compiled.t2v_prompt.lower())

        t2 = self.pipeline.revise("换成武松双戒刀，改成8秒")
        self.assertEqual(t2.ir.meta.duration_sec, 8)
        self.assertIn("wu song", t2.ir.visual_spec.subject.description.lower())
        self.assertTrue(t2.drift_check.passed)

    def test_buzzword_sanitization_and_drift_guard(self) -> None:
        turn = self.pipeline.generate("赛博朋克雨夜街头一个机甲战士慢慢回头，震撼大片感")
        t2v_lower = turn.compiled.t2v_prompt.lower()
        self.assertNotIn("8k", t2v_lower)
        self.assertNotIn("masterpiece", t2v_lower)
        self.assertNotIn("best quality", t2v_lower)
        self.assertGreaterEqual(turn.drift_check.score, 80)


class TestWebStudioAPI(unittest.TestCase):
    def setUp(self) -> None:
        self.server, _ = create_server(host="127.0.0.1", port=0, force_demo=True)
        self.port = self.server.server_address[1]
        self.base = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def _request_json(self, path: str, payload: dict | None = None) -> dict:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(
            f"{self.base}{path}",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST" if payload is not None else "GET",
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            self.assertEqual(resp.status, 200)
            return json.loads(resp.read().decode("utf-8"))

    def test_web_studio_end_to_end_http_flow(self) -> None:
        with urllib.request.urlopen(f"{self.base}/", timeout=5) as resp:
            self.assertEqual(resp.status, 200)
            html = resp.read().decode("utf-8")
            self.assertIn("LexiPrism", html)
            self.assertIn('lang="en" data-theme="light"', html)
            self.assertIn("id=\"langSelector\"", html)

        status = self._request_json("/api/status")
        self.assertEqual(status["name"], "LexiPrism")
        self.assertEqual(status["mode"], "demo")
        self.assertGreaterEqual(len(status["domains"]), 6)

        lexicon = self._request_json("/api/domains/ecommerce_photo")
        self.assertEqual(lexicon["domain_id"], "ecommerce_photo")
        self.assertGreaterEqual(len(lexicon["emotion_to_visual_physics"]), 4)

        gen = self._request_json(
            "/api/generate",
            {"prompt": "I want a Japanese manga female character based on Bai Ze, modern fashion, strong perspective", "task_type": "image", "lang": "en"},
        )
        sid = gen["session_id"]
        self.assertEqual(gen["turn"]["ir"]["version"], 1)
        # Ensure pure English output in EN mode (zero CJK characters)
        en_blob = json.dumps(gen["turn"], ensure_ascii=False)
        self.assertFalse(any("\u4e00" <= ch <= "\u9fff" for ch in en_blob))

        rev = self._request_json(
            "/api/revise",
            {"session_id": sid, "feedback": "Paris Haute Couture runway luxury tailoring", "lang": "en"},
        )
        self.assertEqual(rev["turn"]["ir"]["version"], 2)
        self.assertGreaterEqual(len(rev["turn"]["revision_deltas"]), 1)
        rev_blob = json.dumps(rev["turn"], ensure_ascii=False)
        self.assertFalse(any("\u4e00" <= ch <= "\u9fff" for ch in rev_blob))

        undone = self._request_json("/api/undo", {"session_id": sid})
        self.assertEqual(undone["turn"]["ir"]["version"], 1)

        exported = self._request_json("/api/export", {"session_id": sid})
        self.assertIn("markdown_content", exported)
        self.assertIn("LexiPrism 定稿输出", exported["markdown_content"])


if __name__ == "__main__":
    unittest.main()
