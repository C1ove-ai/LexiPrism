"""5-Stage LexiPrism Intent Compiler with Dual-Mode Routing, Incremental Revision & History."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from .compilers import TargetModelCompiler
from .knowledge import DomainKnowledgeBase
from .llm_client import BaseLLMClient
from .prompts import INITIAL_COMPILE_SYSTEM_PROMPT, REVISION_SYSTEM_PROMPT
from .schemas import (
    CompiledPrompts,
    DriftCheckResult,
    IntentIR,
    PipelineTurnResult,
    RevisionDelta,
)


def infer_task_type(plain_text: str, requested: str = "auto") -> str:
    if requested in ("image", "video"):
        return requested
    text = plain_text.lower()
    image_hints = [
        "一张", "图片", "海报", "封面", "壁纸", "插画", "立绘", "概念图", "人设图", "照片", "漫画页",
        "image", "illustration", "poster", "cover", "portrait", "character", "photo", "still", "manga",
    ]
    video_hints = [
        "视频", "动画", "镜头", "秒", "运镜", "打斗", "走路", "起风", "转场", "分镜", "大片片段",
        "video", "animation", "shot", "second", "5s", "8s", "camera", "fight", "walking", "wind", "clip",
    ]
    img_score = sum(1 for k in image_hints if k in text)
    vid_score = sum(1 for k in video_hints if k in text)
    return "image" if img_score > vid_score else "video"


class DriftGuardValidator:
    """Deterministic fidelity, motion-budget, and anti-pattern validator."""

    BANNED_BUZZWORDS = [
        "masterpiece",
        "best quality",
        "trending on artstation",
        "8k resolution",
    ]
    CONFLICTING_CAMERA_PAIRS = [
        ("static", "tracking"),
        ("static", "dolly"),
        ("push-in", "pull-back"),
        ("zoom in", "pull back"),
    ]

    def validate(self, ir: IntentIR, compiled: CompiledPrompts, lang: str = "zh") -> DriftCheckResult:
        warnings: List[str] = []
        score = 100
        is_en = lang == "en"

        primary_prompt = (
            compiled.t2i_prompt if ir.meta.task_type == "image" else compiled.t2v_prompt
        )
        primary_lower = primary_prompt.lower()

        for bad in self.BANNED_BUZZWORDS:
            if bad in primary_lower:
                warnings.append(
                    f'Legacy low-signal tag "{bad}" detected; may dilute model attention.'
                    if is_en
                    else f"检测到旧式无效标签「{bad}」，可能稀释现代模型注意力。"
                )
                score -= 10

        if ir.meta.task_type == "video":
            cam_lower = ir.visual_spec.camera.movement.lower()
            for a, b in self.CONFLICTING_CAMERA_PAIRS:
                if a in cam_lower and b in cam_lower:
                    warnings.append(
                        f"Conflicting camera moves detected ({a} vs {b}); keep a single trajectory."
                        if is_en
                        else f"运镜存在冲突（同时包含 {a} 与 {b}），建议只保留单一轨迹。"
                    )
                    score -= 20

            beats = len(ir.visual_spec.action_timeline)
            if 0 < ir.meta.duration_sec <= 5 and beats > 3:
                warnings.append(
                    f"{beats} action beats exceed the motion budget for a {ir.meta.duration_sec}s shot."
                    if is_en
                    else f"{ir.meta.duration_sec}秒单镜头内包含 {beats} 个动作节点，超出动态预算。"
                )
                score -= 15

        word_count = len(re.findall(r"[A-Za-z0-9'-]+", primary_prompt))
        max_words = 220 if ir.meta.task_type == "image" else 230
        if word_count > max_words:
            warnings.append(
                f"Primary prompt length is high ({word_count} words); consider trimming."
                if is_en
                else f"主 Prompt 词数偏长（{word_count} 词），建议适当精简。"
            )
            score -= 8
        elif word_count < 25:
            warnings.append(
                f"Primary prompt is too sparse ({word_count} words); add concrete visual anchors."
                if is_en
                else f"主 Prompt 信息密度偏低（仅 {word_count} 词），可能缺乏视觉锚点。"
            )
            score -= 15

        if not ir.visual_spec.subject.consistency_anchors:
            warnings.append(
                "Missing explicit subject consistency anchors."
                if is_en
                else "主体缺少显式一致性锚点（Consistency Anchors）。"
            )
            score -= 10
        if len(ir.leverage_terms) < 2:
            warnings.append(
                "Few high-leverage domain terms injected."
                if is_en
                else "高杠杆专业术语数量偏少。"
            )
            score -= 5

        score = max(0, score)
        passed = score >= 75 and not any(("冲突" in w or "Conflicting" in w) for w in warnings)
        mode_label = "T2I" if ir.meta.task_type == "image" else "T2V"
        coverage_note = (
            f"Locked {len(ir.intent_lock)} intent item(s), {mode_label} length {word_count} words, "
            f"{len(ir.leverage_terms)} high-leverage domain terms injected."
            if is_en
            else f"已锁定 {len(ir.intent_lock)} 项核心意图，{mode_label} 词数 {word_count} 词，注入 {len(ir.leverage_terms)} 个高杠杆专业术语。"
        )
        return DriftCheckResult(
            passed=passed,
            score=score,
            intent_coverage_notes=coverage_note,
            warnings=warnings,
        )


class LexiPrismPipeline:
    """Stateful multi-round intent compiler: Plaintext -> IntentIR -> Dialects -> Revisions."""

    def __init__(
        self,
        client: BaseLLMClient,
        knowledge_base: Optional[DomainKnowledgeBase] = None,
    ) -> None:
        self.client = client
        self.kb = knowledge_base or DomainKnowledgeBase(domain="aigc")
        self.compiler = TargetModelCompiler(client)
        self.validator = DriftGuardValidator()
        self.history: List[PipelineTurnResult] = []

    @property
    def current(self) -> Optional[PipelineTurnResult]:
        return self.history[-1] if self.history else None

    @staticmethod
    def _format_hit_labels(retrieved: Dict[str, Any], lang: str) -> List[str]:
        if lang != "en":
            return retrieved.get("summary_labels", [])
        labels: List[str] = []
        for e in retrieved.get("emotions", []):
            labels.append("Physics: " + str(e["concept"]).split("（", 1)[0])
        for s in retrieved.get("styles", []):
            labels.append("Style: " + str(s["id"]).replace("_", " ").title())
        for w in retrieved.get("wardrobes", []):
            labels.append("Wardrobe: " + str(w["term"]).split("（", 1)[0])
        for c in retrieved.get("cameras", []):
            labels.append("Camera: " + str(c["term"]).split("（", 1)[0])
        return labels

    def generate(
        self, plain_user_prompt: str, task_type: str = "auto", lang: str = "zh"
    ) -> PipelineTurnResult:
        resolved_type = infer_task_type(plain_user_prompt, requested=task_type)
        retrieved = self.kb.retrieve(plain_user_prompt)
        kb_context = self.kb.format_for_prompt(retrieved)
        lang_instruction = (
            "IMPORTANT: Write plain_preview, leverage_terms[].term (English only, no Chinese), "
            "leverage_terms[].plain_explain, auto_filled_assumptions, clarification_suggestions, "
            "and intent_lock strictly in concise, natural English."
            if lang == "en"
            else "请确保 plain_preview、术语通俗解释与默认补全说明使用自然中文。"
        )

        user_payload = (
            f"[Task Modality] {resolved_type}\n"
            f"[Output Language Rule] {lang_instruction}\n\n"
            f"[Raw User Input]\n{plain_user_prompt.strip()}\n\n"
            f"[Retrieved Domain Lexicon]\n{kb_context}\n\n"
            "Return the complete IntentIR JSON."
        )
        raw_ir = self.client.chat_json(
            system_prompt=INITIAL_COMPILE_SYSTEM_PROMPT,
            user_prompt=user_payload,
            temperature=0.4,
            task_hint="initial_compile",
            context={"user_input": plain_user_prompt, "task_type": resolved_type, "lang": lang},
        )
        ir = IntentIR.from_dict(raw_ir, version=1)
        ir.meta.task_type = resolved_type
        compiled = self.compiler.compile(ir, use_llm=True)
        drift_check = self.validator.validate(ir, compiled, lang=lang)

        turn = PipelineTurnResult(
            ir=ir,
            compiled=compiled,
            drift_check=drift_check,
            user_input=plain_user_prompt,
            is_revision=False,
            revision_deltas=[],
            retrieved_knowledge_summary=self._format_hit_labels(retrieved, lang),
            raw_model_mode=self.client.mode_name,
        )
        self.history = [turn]
        return turn

    def revise(self, feedback: str, lang: str = "zh") -> PipelineTurnResult:
        if not self.current:
            return self.generate(feedback, lang=lang)

        prev_ir = self.current.ir
        retrieved = self.kb.retrieve(feedback)
        kb_context = self.kb.format_for_prompt(retrieved)
        lang_instruction = (
            "IMPORTANT: Write revision_deltas (dimension, before, after, reason), plain_preview, "
            "and leverage_terms strictly in concise natural English (no Chinese characters)."
            if lang == "en"
            else "请确保 revision_deltas 说明与 plain_preview 使用自然中文。"
        )

        user_payload = (
            f"[Previous IntentIR (v{prev_ir.version})]\n"
            f"{json.dumps(prev_ir.to_dict(), ensure_ascii=False, indent=2)}\n\n"
            f"[User Revision Feedback]\n{feedback.strip()}\n\n"
            f"[Output Language Rule] {lang_instruction}\n\n"
            f"[Retrieved Domain Lexicon]\n{kb_context}\n\n"
            "Patch only affected dimensions, lock untouched dimensions, and return updated_ir + revision_deltas JSON."
        )
        raw_rev = self.client.chat_json(
            system_prompt=REVISION_SYSTEM_PROMPT,
            user_prompt=user_payload,
            temperature=0.35,
            task_hint="revision",
            context={"current_ir": prev_ir.to_dict(), "feedback": feedback, "lang": lang},
        )

        next_version = prev_ir.version + 1
        updated_ir_dict = raw_rev.get("updated_ir", raw_rev)
        updated_ir = IntentIR.from_dict(updated_ir_dict, version=next_version)
        updated_ir.version = next_version

        deltas = [
            RevisionDelta(
                dimension=str(d.get("dimension", "general")),
                before=str(d.get("before", "")),
                after=str(d.get("after", "")),
                reason=str(d.get("reason", "")),
            )
            for d in raw_rev.get("revision_deltas", [])
            if isinstance(d, dict)
        ]

        compiled = self.compiler.compile(updated_ir, use_llm=True)
        drift_check = self.validator.validate(updated_ir, compiled, lang=lang)

        turn = PipelineTurnResult(
            ir=updated_ir,
            compiled=compiled,
            drift_check=drift_check,
            user_input=feedback,
            is_revision=True,
            revision_deltas=deltas,
            retrieved_knowledge_summary=self._format_hit_labels(retrieved, lang),
            raw_model_mode=self.client.mode_name,
        )
        self.history.append(turn)
        return turn

    def undo(self) -> Optional[PipelineTurnResult]:
        if len(self.history) <= 1:
            return None
        self.history.pop()
        return self.current

    def render_export_markdown(self) -> str:
        if not self.current:
            raise ValueError("当前没有可导出的生成结果。")
        cur = self.current
        ver = cur.ir.version
        term_rows = "\n".join(
            f"| {t.term} | {t.plain_explain} |" for t in cur.ir.leverage_terms
        )
        return f"""# LexiPrism 定稿输出（v{ver} · {cur.ir.meta.task_type.upper()}）

- **媒介风格**：`{cur.ir.meta.medium}`
- **推荐画幅**：`{cur.ir.meta.aspect_ratio}`{" ｜ **时长**：`" + str(cur.ir.meta.duration_sec) + "s`" if cur.ir.meta.task_type == "video" else ""}
- **质检评分**：`{cur.drift_check.score}/100`（{"PASS" if cur.drift_check.passed else "WARN"}）

---

## 一、给 AI 的专业指令

### 1. 端到端视频生成（T2V：Veo / Sora / Kling / Runway）
```text
{cur.compiled.t2v_prompt}
```

### 2. 双段动画工作流（先生成首帧图，再图生视频）
- **Keyframe 首帧静态 Prompt**：
```text
{cur.compiled.i2v_keyframe_prompt}
```
- **I2V Motion 动态控制 Prompt**：
```text
{cur.compiled.i2v_motion_prompt}
```

### 3. 单帧视觉大片（T2I）
```text
{cur.compiled.t2i_prompt}
```

---

## 二、通俗解释与术语对照

### 画面成片预告
{cur.ir.plain_preview}

### 核心专业术语对照表
| 专业术语 | 通俗解释 |
| :--- | :--- |
{term_rows}

### 质检说明
- {cur.drift_check.intent_coverage_notes}
"""

    def export_session(self, output_dir: Path) -> Dict[str, Path]:
        if not self.current:
            raise ValueError("当前没有可导出的生成结果。")
        output_dir.mkdir(parents=True, exist_ok=True)
        cur = self.current
        ver = cur.ir.version

        json_path = output_dir / f"lexiprism_ir_v{ver}.json"
        md_path = output_dir / f"lexiprism_prompt_v{ver}.md"

        export_payload: Dict[str, Any] = {
            "version": ver,
            "ir": cur.ir.to_dict(),
            "compiled_prompts": {
                "t2v_prompt": cur.compiled.t2v_prompt,
                "i2v_keyframe_prompt": cur.compiled.i2v_keyframe_prompt,
                "i2v_motion_prompt": cur.compiled.i2v_motion_prompt,
                "t2i_prompt": cur.compiled.t2i_prompt,
            },
            "drift_check": {
                "passed": cur.drift_check.passed,
                "score": cur.drift_check.score,
                "notes": cur.drift_check.intent_coverage_notes,
                "warnings": cur.drift_check.warnings,
            },
        }
        json_path.write_text(
            json.dumps(export_payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        md_path.write_text(self.render_export_markdown(), encoding="utf-8")
        return {"json": json_path, "markdown": md_path}
