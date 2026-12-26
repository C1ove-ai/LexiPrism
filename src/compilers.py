"""Target-Model Dialect Compilers (T2V / Keyframe + I2V / T2I)."""

from __future__ import annotations

import json
import re
from typing import Dict

from .llm_client import BaseLLMClient, DemoMockClient
from .prompts import COMPILER_SYSTEM_PROMPT
from .schemas import CompiledPrompts, IntentIR


class TargetModelCompiler:
    """Compiles a model-agnostic IntentIR into engine-specific prompt dialects."""

    def __init__(self, client: BaseLLMClient) -> None:
        self.client = client

    def compile(self, ir: IntentIR, use_llm: bool = True) -> CompiledPrompts:
        if use_llm:
            try:
                user_payload = (
                    "请将以下 IntentIR 编译为 t2v_prompt、i2v_keyframe_prompt、"
                    "i2v_motion_prompt、t2i_prompt 四个英文提示词：\n\n"
                    + json.dumps(ir.to_dict(), ensure_ascii=False, indent=2)
                )
                result = self.client.chat_json(
                    system_prompt=COMPILER_SYSTEM_PROMPT,
                    user_prompt=user_payload,
                    temperature=0.3,
                    task_hint="compile",
                    context={"ir": ir.to_dict()},
                )
                return CompiledPrompts(
                    t2v_prompt=self._sanitize(result.get("t2v_prompt", "")),
                    i2v_keyframe_prompt=self._sanitize(
                        result.get("i2v_keyframe_prompt", "")
                    ),
                    i2v_motion_prompt=self._sanitize(
                        result.get("i2v_motion_prompt", "")
                    ),
                    t2i_prompt=self._sanitize(result.get("t2i_prompt", "")),
                )
            except Exception:
                pass

        return self.compile_deterministic(ir)

    @classmethod
    def compile_deterministic(cls, ir: IntentIR) -> CompiledPrompts:
        raw: Dict[str, str] = DemoMockClient._mock_compile(ir.to_dict())
        return CompiledPrompts(
            t2v_prompt=cls._sanitize(raw["t2v_prompt"]),
            i2v_keyframe_prompt=cls._sanitize(raw["i2v_keyframe_prompt"]),
            i2v_motion_prompt=cls._sanitize(raw["i2v_motion_prompt"]),
            t2i_prompt=cls._sanitize(raw["t2i_prompt"]),
        )

    @staticmethod
    def _sanitize(text: str) -> str:
        banned_patterns = [
            r"\b8k\b",
            r"\b4k\b",
            r"\bmasterpiece\b",
            r"\bbest quality\b",
            r"\btrending on artstation\b",
            r"\bhighly detailed\b",
        ]
        cleaned = text.strip()
        for pat in banned_patterns:
            cleaned = re.sub(pat, "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r",\s*,+", ",", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" ,")
        return cleaned
