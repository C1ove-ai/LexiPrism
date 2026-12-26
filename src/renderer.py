"""Terminal output renderer separating AI-facing prompts and human-facing explanations."""

from __future__ import annotations

from typing import List

from .schemas import PipelineTurnResult


def render_turn_result(
    turn: PipelineTurnResult,
    display_mode: str = "t2v",
) -> str:
    lines: List[str] = []
    ir = turn.ir
    mode_badge = "离线 Demo 模式" if turn.raw_model_mode == "demo" else "LLM API 模式"
    header_tag = f"v{ir.version} · {'增量返修' if turn.is_revision else '首轮编译'}"

    lines.append("=" * 76)
    lines.append(f"  LexiPrism  |  {header_tag}  |  [{mode_badge}]")
    lines.append(
        f"  媒介: {ir.meta.medium}  |  时长: {ir.meta.duration_sec}s  |  画幅: {ir.meta.aspect_ratio}"
    )
    lines.append("=" * 76)

    if turn.is_revision and turn.revision_deltas:
        lines.append("\n【本轮增量修改明细（未提及维度已锁定不变）】")
        for idx, delta in enumerate(turn.revision_deltas, 1):
            lines.append(f"  {idx}. 修改维度: {delta.dimension}")
            lines.append(f"     - 改前: {delta.before}")
            lines.append(f"     - 改后: {delta.after}")
            lines.append(f"     - 效果: {delta.reason}")

    lines.append("\n" + "-" * 76)
    lines.append("【Part 1 · 给 AI 的专业指令】")
    lines.append("-" * 76)

    if display_mode in ("t2v", "all"):
        lines.append("\n▶ 端到端视频生成（T2V）：")
        lines.append(turn.compiled.t2v_prompt)

    if display_mode in ("dual", "i2v", "all"):
        lines.append("\n▶ 双段动画工作流 · Step 1 首帧静态（Keyframe T2I）：")
        lines.append(turn.compiled.i2v_keyframe_prompt)
        lines.append("\n▶ 双段动画工作流 · Step 2 图生视频动态（I2V Motion）：")
        lines.append(turn.compiled.i2v_motion_prompt)

    if display_mode in ("t2i", "all"):
        lines.append("\n▶ 单帧视觉大片（T2I）：")
        lines.append(turn.compiled.t2i_prompt)

    lines.append("\n" + "-" * 76)
    lines.append("【Part 2 · 通俗解释与术语对照】")
    lines.append("-" * 76)

    lines.append("\n▶ 画面成片预告：")
    lines.append(f"  {ir.plain_preview}")

    if ir.leverage_terms:
        lines.append("\n▶ 核心专业术语对照（行话 ↔ 大白话）：")
        for idx, item in enumerate(ir.leverage_terms, 1):
            lines.append(f"  {idx}. [{item.term}]")
            lines.append(f"     → {item.plain_explain}")

    if not turn.is_revision and ir.auto_filled_assumptions:
        lines.append("\n▶ 自动补全的默认设定（随时可改）：")
        for note in ir.auto_filled_assumptions:
            lines.append(f"  • {note}")

    dc = turn.drift_check
    status_icon = "PASS" if dc.passed else "WARN"
    lines.append(f"\n▶ 质检 [{status_icon} · {dc.score}/100]：{dc.intent_coverage_notes}")
    for w in dc.warnings:
        lines.append(f"  [!] 留意：{w}")

    if turn.retrieved_knowledge_summary:
        lines.append("▶ 词库命中：" + " | ".join(turn.retrieved_knowledge_summary[:5]))

    if ir.clarification_suggestions:
        lines.append("\n▶ 推荐微调方向（直接输入大白话即可增量修改）：")
        for tip in ir.clarification_suggestions[:3]:
            lines.append(f"  · {tip}")

    lines.append("\n" + "=" * 76)
    return "\n".join(lines)
