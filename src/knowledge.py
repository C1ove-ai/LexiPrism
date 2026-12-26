"""Pluggable domain lexicon packs and lightweight keyword retriever."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


ROOT_DIR = Path(__file__).resolve().parent.parent
DOMAINS_DIR = ROOT_DIR / "domains"


def count_lexicon_entries(data: Dict[str, Any]) -> int:
    keys = (
        "emotion_to_visual_physics",
        "style_recipes",
        "fashion_and_wardrobe_lexicon",
        "camera_and_motion_lexicon",
        "anti_patterns",
    )
    return sum(len(data.get(k, [])) for k in keys)


def list_available_domains() -> List[Dict[str, Any]]:
    packs: List[Dict[str, Any]] = []
    if DOMAINS_DIR.exists():
        for lexicon_file in sorted(DOMAINS_DIR.glob("*/lexicon.json")):
            try:
                data = json.loads(lexicon_file.read_text(encoding="utf-8"))
                packs.append(
                    {
                        "id": str(data.get("domain_id", lexicon_file.parent.name)),
                        "name": str(data.get("domain_name", lexicon_file.parent.name)),
                        "version": str(data.get("version", "1.0.0")),
                        "description": str(data.get("description", "")),
                        "term_count": count_lexicon_entries(data),
                    }
                )
            except Exception:
                continue
    packs.sort(key=lambda p: (0 if p["id"] == "aigc" else 1, -p["term_count"], p["id"]))
    return packs


class DomainKnowledgeBase:
    """Loads a domain lexicon pack and retrieves matched terms and anti-patterns."""

    def __init__(
        self, lexicon_path: Path | None = None, domain: str = "aigc"
    ) -> None:
        self.path = lexicon_path or (DOMAINS_DIR / domain / "lexicon.json")
        if not self.path.exists():
            raise FileNotFoundError(f"Domain pack not found: {domain}")
        with self.path.open("r", encoding="utf-8") as f:
            self.data: Dict[str, Any] = json.load(f)
        self.domain_id = str(self.data.get("domain_id", domain))

    def retrieve(self, user_text: str, top_k: int = 3) -> Dict[str, Any]:
        text_lower = user_text.lower()

        emotions = self._match_entries(
            self.data.get("emotion_to_visual_physics", []), text_lower, top_k=top_k
        )
        styles = self._match_entries(
            self.data.get("style_recipes", []), text_lower, top_k=2
        )
        wardrobes = self._match_entries(
            self.data.get("fashion_and_wardrobe_lexicon", []), text_lower, top_k=2
        )
        cameras = self._match_entries(
            self.data.get("camera_and_motion_lexicon", []), text_lower, top_k=top_k
        )

        if not cameras and self.data.get("camera_and_motion_lexicon"):
            cameras = self.data["camera_and_motion_lexicon"][:2]

        anti_patterns = self.data.get("anti_patterns", [])

        summary_labels: List[str] = []
        for e in emotions:
            summary_labels.append(f"意图物理化: {e['concept']}")
        for s in styles:
            summary_labels.append(f"风格配方: {s['name']}")
        for w in wardrobes:
            summary_labels.append(f"造型剪裁: {w['term']}")
        for c in cameras:
            summary_labels.append(f"视听术语: {c['term']}")

        return {
            "emotions": emotions,
            "styles": styles,
            "wardrobes": wardrobes,
            "cameras": cameras,
            "anti_patterns": anti_patterns,
            "summary_labels": summary_labels,
        }

    @staticmethod
    def _match_entries(
        entries: List[Dict[str, Any]], text_lower: str, top_k: int
    ) -> List[Dict[str, Any]]:
        scored = []
        for entry in entries:
            score = sum(
                1 for kw in entry.get("keywords", []) if kw.lower() in text_lower
            )
            if score > 0:
                scored.append((score, entry))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [item[1] for item in scored[:top_k]]

    @staticmethod
    def format_for_prompt(retrieved: Dict[str, Any]) -> str:
        lines: List[str] = []
        if retrieved.get("emotions"):
            lines.append("【命中意图→专业物理/工程映射】")
            for item in retrieved["emotions"]:
                lines.append(
                    f"- {item['concept']}: {', '.join(item['english_terms'])} "
                    f"（通俗效果：{item['plain_explanation']}）"
                )
        if retrieved.get("styles"):
            lines.append("\n【命中风格配方】")
            for item in retrieved["styles"]:
                lines.append(
                    f"- {item['name']}: {item['english_spec']} "
                    f"（通俗效果：{item['plain_explanation']}）"
                )
        if retrieved.get("wardrobes"):
            lines.append("\n【命中服饰与造型词库】")
            for item in retrieved["wardrobes"]:
                lines.append(
                    f"- {item['term']}: {item['english_spec']} "
                    f"（通俗效果：{item['plain_explanation']}）"
                )
        if retrieved.get("cameras"):
            lines.append("\n【推荐高杠杆视听/构图/动作术语】")
            for item in retrieved["cameras"]:
                lines.append(
                    f"- {item['term']}: {item['english_phrase']} "
                    f"（通俗效果：{item['plain_explanation']}）"
                )
        if retrieved.get("anti_patterns"):
            lines.append("\n【防崩坏硬规则】")
            for item in retrieved["anti_patterns"]:
                lines.append(f"- [{item['id']}] {item['rule']} -> 正确做法：{item['fix']}")
        return "\n".join(lines)
