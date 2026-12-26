"""Core Domain IR and pipeline data schemas for LexiPrism."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


@dataclass
class ActionBeat:
    t: str
    motion: str


@dataclass
class SubjectSpec:
    description: str
    consistency_anchors: List[str] = field(default_factory=list)
    wardrobe: str = ""


@dataclass
class StagingSpec:
    foreground: str = ""
    midground: str = ""
    background: str = ""


@dataclass
class CameraSpec:
    shot_size: str = "medium wide shot"
    angle: str = "eye-level"
    movement: str = "slow steady camera motion"
    optics: str = "35mm cinematic lens, shallow depth of field"


@dataclass
class LightingColorSpec:
    lighting: str = ""
    palette: str = ""


@dataclass
class ArtTextureSpec:
    style: str = ""
    details: str = ""


@dataclass
class VisualSpec:
    subject: SubjectSpec
    staging: StagingSpec
    action_timeline: List[ActionBeat]
    camera: CameraSpec
    lighting_color: LightingColorSpec
    art_texture: ArtTextureSpec


@dataclass
class LeverageTerm:
    term: str
    plain_explain: str
    impact: str = "high"
    dimension: str = ""


@dataclass
class Guardrails:
    max_camera_moves: int = 1
    avoid: List[str] = field(default_factory=list)


@dataclass
class MetaSpec:
    medium: str = "2D_anime_film"
    task_type: str = "video"
    duration_sec: int = 5
    aspect_ratio: str = "16:9"
    pacing: str = "steady_cinematic"


@dataclass
class RevisionDelta:
    dimension: str
    before: str
    after: str
    reason: str


@dataclass
class DriftCheckResult:
    passed: bool
    score: int
    intent_coverage_notes: str
    warnings: List[str] = field(default_factory=list)


@dataclass
class CompiledPrompts:
    t2v_prompt: str
    i2v_keyframe_prompt: str
    i2v_motion_prompt: str
    t2i_prompt: str


@dataclass
class IntentIR:
    """Model-agnostic structured intermediate representation."""

    version: int
    meta: MetaSpec
    intent_lock: List[str]
    visual_spec: VisualSpec
    leverage_terms: List[LeverageTerm]
    guardrails: Guardrails
    plain_preview: str
    auto_filled_assumptions: List[str] = field(default_factory=list)
    clarification_suggestions: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any], version: int = 1) -> "IntentIR":
        meta_raw = data.get("meta", {})
        vs_raw = data.get("visual_spec", {})
        subj_raw = vs_raw.get("subject", {})
        stg_raw = vs_raw.get("staging", {})
        cam_raw = vs_raw.get("camera", {})
        lc_raw = vs_raw.get("lighting_color", {})
        art_raw = vs_raw.get("art_texture", {})
        guard_raw = data.get("guardrails", {})

        timeline = [
            ActionBeat(t=str(b.get("t", "0-5s")), motion=str(b.get("motion", "")))
            for b in vs_raw.get("action_timeline", [])
            if isinstance(b, dict)
        ]
        task_type = str(meta_raw.get("task_type", "video"))
        if not timeline:
            default_motion = (
                "dynamic frozen key-pose with kinetic hair and fabric flow"
                if task_type == "image"
                else "subject moves naturally with subtle secondary physics"
            )
            timeline = [ActionBeat(t="0s" if task_type == "image" else "0-5s", motion=default_motion)]

        terms = [
            LeverageTerm(
                term=str(t.get("term", "")),
                plain_explain=str(t.get("plain_explain", "")),
                impact=str(t.get("impact", "high")),
                dimension=str(t.get("dimension", "")),
            )
            for t in data.get("leverage_terms", [])
            if isinstance(t, dict) and t.get("term")
        ]

        return cls(
            version=int(data.get("version", version)),
            meta=MetaSpec(
                medium=str(meta_raw.get("medium", "cinematic_video")),
                task_type=task_type,
                duration_sec=int(meta_raw.get("duration_sec", 0 if task_type == "image" else 5)),
                aspect_ratio=str(meta_raw.get("aspect_ratio", "3:4" if task_type == "image" else "16:9")),
                pacing=str(meta_raw.get("pacing", "still_editorial" if task_type == "image" else "steady_cinematic")),
            ),
            intent_lock=[str(x) for x in data.get("intent_lock", [])],
            visual_spec=VisualSpec(
                subject=SubjectSpec(
                    description=str(subj_raw.get("description", "")),
                    consistency_anchors=[
                        str(x) for x in subj_raw.get("consistency_anchors", [])
                    ],
                    wardrobe=str(subj_raw.get("wardrobe", "")),
                ),
                staging=StagingSpec(
                    foreground=str(stg_raw.get("foreground", "")),
                    midground=str(stg_raw.get("midground", "")),
                    background=str(stg_raw.get("background", "")),
                ),
                action_timeline=timeline,
                camera=CameraSpec(
                    shot_size=str(cam_raw.get("shot_size", "medium wide shot")),
                    angle=str(cam_raw.get("angle", "eye-level")),
                    movement=str(cam_raw.get("movement", "slow steady camera motion")),
                    optics=str(
                        cam_raw.get("optics", "35mm lens, shallow depth of field")
                    ),
                ),
                lighting_color=LightingColorSpec(
                    lighting=str(lc_raw.get("lighting", "")),
                    palette=str(lc_raw.get("palette", "")),
                ),
                art_texture=ArtTextureSpec(
                    style=str(art_raw.get("style", "")),
                    details=str(art_raw.get("details", "")),
                ),
            ),
            leverage_terms=terms,
            guardrails=Guardrails(
                max_camera_moves=int(guard_raw.get("max_camera_moves", 1)),
                avoid=[str(x) for x in guard_raw.get("avoid", [])],
            ),
            plain_preview=str(data.get("plain_preview", "")),
            auto_filled_assumptions=[
                str(x) for x in data.get("auto_filled_assumptions", [])
            ],
            clarification_suggestions=[
                str(x) for x in data.get("clarification_suggestions", [])
            ],
        )


@dataclass
class PipelineTurnResult:
    ir: IntentIR
    compiled: CompiledPrompts
    drift_check: DriftCheckResult
    user_input: str
    is_revision: bool = False
    revision_deltas: List[RevisionDelta] = field(default_factory=list)
    retrieved_knowledge_summary: List[str] = field(default_factory=list)
    raw_model_mode: str = "api"

    def to_api_dict(self) -> Dict[str, Any]:
        return {
            "ir": self.ir.to_dict(),
            "compiled": asdict(self.compiled),
            "drift_check": asdict(self.drift_check),
            "user_input": self.user_input,
            "is_revision": self.is_revision,
            "revision_deltas": [asdict(d) for d in self.revision_deltas],
            "retrieved_knowledge_summary": self.retrieved_knowledge_summary,
            "raw_model_mode": self.raw_model_mode,
        }
