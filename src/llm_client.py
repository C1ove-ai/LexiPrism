"""Zero-dependency OpenAI-compatible HTTP client and offline demo engine."""

from __future__ import annotations

import copy
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

from .knowledge import DomainKnowledgeBase


def load_dotenv(env_path: Path | None = None) -> None:
    """Minimal .env loader using Python standard library only."""
    target = env_path or (Path(__file__).resolve().parent.parent / ".env")
    if not target.exists():
        return
    for raw_line in target.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def extract_json_object(text: str) -> Dict[str, Any]:
    """Extracts a JSON object from raw LLM output or fenced markdown."""
    cleaned = text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", cleaned, re.DOTALL)
    if fence_match:
        cleaned = fence_match.group(1)
    else:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start : end + 1]
    return json.loads(cleaned)


class BaseLLMClient:
    mode_name: str = "base"
    model: str = "demo"

    def chat_json(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.4,
        task_hint: str = "",
        context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        raise NotImplementedError


class OpenAICompatibleClient(BaseLLMClient):
    """Calls any OpenAI-compatible chat completions endpoint via stdlib urllib."""

    mode_name: str = "api"

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        timeout_sec: int = 90,
    ) -> None:
        load_dotenv()
        self.api_key = (
            api_key
            or os.environ.get("LLM_API_KEY")
            or os.environ.get("OPENAI_API_KEY", "")
        )
        self.base_url = (
            base_url
            or os.environ.get("LLM_BASE_URL")
            or os.environ.get("OPENAI_BASE_URL")
            or "https://api.openai.com/v1"
        ).rstrip("/")
        self.model = model or os.environ.get("LLM_MODEL") or "gpt-4o-mini"
        self.timeout_sec = timeout_sec

        if not self.api_key:
            raise ValueError(
                "未检测到 API Key。请在 .env、环境变量或网页设置中配置 LLM_API_KEY（或使用 --demo 离线模式）。"
            )

    def chat_json(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.4,
        task_hint: str = "",
        context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        endpoint = f"{self.base_url}/chat/completions"
        payload: Dict[str, Any] = {
            "model": self.model,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
                raw_body = resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"LLM API 请求失败 (HTTP {exc.code}): {err_body}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"LLM API 网络连接失败: {exc.reason}") from exc

        parsed = json.loads(raw_body)
        content = parsed["choices"][0]["message"]["content"]
        return extract_json_object(content)


class DemoMockClient(BaseLLMClient):
    """Offline lexicon-driven demo client for zero-key evaluation and unit tests."""

    mode_name: str = "demo"
    model: str = "offline-lexicon-engine"

    def __init__(self, kb: DomainKnowledgeBase) -> None:
        self.kb = kb

    def chat_json(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.4,
        task_hint: str = "",
        context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        ctx = context or {}
        if task_hint == "initial_compile":
            return self._mock_initial(
                ctx.get("user_input", user_prompt),
                task_type=ctx.get("task_type", "video"),
            )
        if task_hint == "revision":
            return self._mock_revision(
                ctx["current_ir"], ctx.get("feedback", user_prompt)
            )
        if task_hint == "compile":
            return self._mock_compile(ctx["ir"])
        raise ValueError(f"Unsupported demo task_hint: {task_hint}")

    def _mock_initial(self, user_input: str, task_type: str = "video") -> Dict[str, Any]:
        retrieved = self.kb.retrieve(user_input)
        text = user_input.strip()

        if "白泽" in text:
            return self._build_baize_ir(text)

        if any(k in text for k in ["水浒", "林冲", "武松", "鲁智深"]) or (
            "水墨" in text and any(k in text for k in ["打斗", "特效", "战斗", "劈"])
        ):
            return self._build_shuihu_ink_ir(text)

        dur_match = re.search(r"(\d+)\s*秒", text)
        duration = 0 if task_type == "image" else (int(dur_match.group(1)) if dur_match else 5)
        if task_type != "image":
            duration = max(3, min(duration, 15))

        styles = retrieved.get("styles", [])
        if styles:
            style_obj = styles[0]
            medium = style_obj["id"]
            style_en = style_obj["english_spec"]
            style_zh = style_obj["name"]
            auto_style_note = None
        else:
            medium = f"{self.kb.domain_id}_standard"
            style_en = (
                "high-craft cinematic visual presentation with precise domain-native "
                "composition and crisp structural clarity"
            )
            style_zh = f"{self.kb.domain_id.upper()} 领域专业标准表现"
            auto_style_note = f"原需求未指定具体风格，已先按「{style_zh}」补全，随时可提出调整。"

        emotions = retrieved.get("emotions", [])
        if emotions:
            emo = emotions[0]
            lighting_en = ", ".join(emo["english_terms"][:2])
            palette_en = ", ".join(emo["english_terms"][2:]) or emo["english_terms"][-1]
            emo_explain = emo["plain_explanation"]
            emo_concept = emo["concept"]
        else:
            lighting_en = "soft overcast diffused daylight with delicate volumetric Tyndall light rays"
            palette_en = "balanced filmic natural palette with clear subject focal contrast"
            emo_explain = "用柔和自然光加微弱丁达尔光束拉出画面氛围，不生硬、不过曝。"
            emo_concept = "Volumetric Soft Lighting（体积柔光氛围）"

        wardrobes = retrieved.get("wardrobes", [])
        wardrobe_en = wardrobes[0]["english_spec"] if wardrobes else ""

        cameras = [
            c
            for c in retrieved.get("cameras", [])
            if c.get("id") not in ("secondary_motion", "foreground_framing")
        ]
        if not cameras:
            cameras = [
                c
                for c in self.kb.data.get("camera_and_motion_lexicon", [])
                if c.get("id") not in ("secondary_motion", "foreground_framing")
            ]
        if cameras:
            cam = cameras[0]
            cam_movement = cam["english_phrase"]
            cam_term = cam["term"]
            cam_explain = cam["plain_explanation"]
        else:
            cam_movement = "structured domain-native execution flow"
            cam_term = f"{self.kb.domain_id.upper()} Precision Spec（领域结构化规格）"
            cam_explain = "按该领域最佳实践组织结构化约束与边界条件，减少歧义。"

        is_bamboo_girl = ("竹林" in text or "伞" in text) and ("女孩" in text or "少女" in text)
        if is_bamboo_girl:
            subj_desc = (
                "a young East Asian girl in a flowing pale-white traditional cross-collar dress "
                "and sheer celadon outer robe, carrying a cream oiled-paper umbrella"
            )
            anchors = [
                "long black hair tied with a thin red ribbon",
                "oiled-paper umbrella with subtle ink bamboo motif",
            ]
            fg = "softly blurred foreground bamboo branches and drifting leaves framing the lens edges"
            mg = "a damp mossy stone path where the girl walks calmly"
            bg = "a vast misty bamboo forest fading into soft atmospheric depth"
            beat1 = "the girl walks steadily forward along the stone path, tilting her umbrella slightly"
            beat2 = (
                "a sudden crosswind sweeps from right to left: bamboo stalks sway, loose leaves "
                "swirl diagonally across the frame, and her long hair and sheer sleeves billow "
                "organically as she raises one hand to steady the umbrella handle"
            )
            preview = (
                f"画面采用{style_zh}质感，镜头以缓慢横移跟拍的方式陪着打油纸伞的少女走在烟雾缭绕的竹林小径上。"
                f"前景有虚化的竹叶拉出电影纵深感，整体光影偏清冷通透；约 2 秒后一阵侧风吹来，落叶斜着掠过镜头，"
                f"少女的长发和薄纱衣袖同步自然飘起，轻轻抬手扶稳伞柄。"
            )
        else:
            subj_desc = f"primary subject faithfully depicting user concept: {text}"
            anchors = [
                "consistent distinctive silhouette and focal accent",
                "clear foreground-to-background structural separation",
            ]
            fg = "subtle out-of-focus foreground framing elements adding depth"
            mg = "well-composed midground stage anchoring the primary subject"
            bg = "atmospheric layered background with clean depth perspective"
            beat1 = "the scene establishes smoothly with clear focal hierarchy"
            beat2 = (
                "the key beat unfolds with organic secondary motion in fabric, "
                "lighting reflections, and environmental particles"
            )
            preview = (
                f"方案以「{style_zh}」呈现你的想法（{text}）：核心采用「{emo_concept}」与「{cam_term}」，"
                f"将抽象描述拆解为可执行的结构化专业参数与防崩坏约束。"
            )

        split_t = max(1, (duration or 5) // 2)
        leverage_terms = [
            {
                "term": cam_term,
                "plain_explain": cam_explain,
                "impact": "high",
                "dimension": "camera",
            },
            {
                "term": emo_concept,
                "plain_explain": emo_explain,
                "impact": "high",
                "dimension": "lighting_color",
            },
            {
                "term": "Layered Secondary Motion（分层次级物理运动）",
                "plain_explain": "不只是主体自己在动，头发、衣袖和周围粒子会顺着风向带惯性同步飘动，消除僵硬感。",
                "impact": "high",
                "dimension": "action_timeline",
            },
            {
                "term": "Foreground Bokeh Framing（前景虚化框景）",
                "plain_explain": "在镜头边缘放置轻微虚化的前景元素，将画面拉开前中后三层纵深。",
                "impact": "medium",
                "dimension": "staging",
            },
        ]
        if wardrobes:
            leverage_terms.insert(
                1,
                {
                    "term": wardrobes[0]["term"],
                    "plain_explain": wardrobes[0]["plain_explanation"],
                    "impact": "high",
                    "dimension": "wardrobe",
                },
            )

        assumptions = [
            (
                "构图默认采用 3:4 竖幅比例（适合主体展示与封面张力）。"
                if task_type == "image"
                else f"镜头时长默认 {duration} 秒、16:9 电影宽银幕画幅（可随时调整为 9:16 或 8 秒）。"
            ),
            f"镜头语言默认选用「{cam_term}」以平衡构图张力与稳定性。",
        ]
        if auto_style_note:
            assumptions.insert(0, auto_style_note)

        timeline = (
            [{"t": "0s", "motion": beat1}]
            if task_type == "image"
            else [
                {"t": f"0-{split_t}s", "motion": beat1},
                {"t": f"{split_t}-{duration}s", "motion": beat2},
            ]
        )

        return {
            "meta": {
                "medium": medium,
                "task_type": task_type,
                "duration_sec": duration,
                "aspect_ratio": "3:4" if task_type == "image" else "16:9",
                "pacing": "still_editorial" if task_type == "image" else "slow_to_dynamic",
            },
            "intent_lock": [text],
            "visual_spec": {
                "subject": {
                    "description": subj_desc,
                    "consistency_anchors": anchors,
                    "wardrobe": wardrobe_en,
                },
                "staging": {
                    "foreground": fg,
                    "midground": mg,
                    "background": bg,
                },
                "action_timeline": timeline,
                "camera": {
                    "shot_size": "wide to medium-wide shot",
                    "angle": "eye-level",
                    "movement": cam_movement,
                    "optics": "35mm equivalent cinematic lens, shallow depth of field",
                },
                "lighting_color": {
                    "lighting": lighting_en,
                    "palette": palette_en,
                },
                "art_texture": {
                    "style": style_en,
                    "details": "delicate tactile surface texture, subtle organic film grain, coherent atmosphere",
                },
            },
            "leverage_terms": leverage_terms,
            "guardrails": {
                "max_camera_moves": 1,
                "avoid": [
                    "abrupt jump cuts",
                    "anatomical distortion or extra limbs",
                    "conflicting camera directions",
                ],
            },
            "plain_preview": preview,
            "auto_filled_assumptions": assumptions,
            "clarification_suggestions": [
                "调整氛围：不要那么孤单，改成夕阳温暖治愈的感觉",
                "调整镜头：不要横移，改成缓慢推近看人物表情",
                "切换风格：换成 3D 皮克斯动画风格 / 衣服参考巴黎时装秀高定",
            ],
        }

    @staticmethod
    def _build_baize_ir(text: str) -> Dict[str, Any]:
        is_couture = any(k in text for k in ["巴黎", "时装秀", "高定", "名牌", "顶奢"])
        wardrobe_en = (
            "avant-garde Paris Haute Couture ensemble featuring architectural sharp-shouldered tailoring, "
            "an asymmetrical floor-sweeping crisp ivory silk duchesse cape-coat with a sculptural plush white fur "
            "stole collar echoing Bai Ze's snowy mane, structured obsidian corset bodice, sleek tailored high-slit "
            "trousers, black silk opera gloves, surrealist sculpted gold eye-motif couture brooches and chains, "
            "and architectural sculptural black leather couture boots"
            if is_couture
            else "oversized deconstructed white techwear trench jacket with a dramatic fluffy white fur collar "
            "echoing Bai Ze's snowy mane, asymmetrical matte-black strappy innerwear, metallic buckles, flowing "
            "dark ribbons, and chunky futuristic platform boots"
        )
        wardrobe_term = (
            "Paris Haute Couture Architectural Tailoring（巴黎高定建筑感立体剪裁）"
            if is_couture
            else "Avant-Garde Deconstructed Techwear（前卫解构机能潮牌穿搭）"
        )
        wardrobe_explain = (
            "用巴黎高定雕塑感宽肩披风、公爵缎、歌剧长手套与超现实鎏金眼睛胸针，将白泽神性与顶奢秀场美学融合。"
            if is_couture
            else "把“现代时尚前卫”落地为不对称白外套、呼应白泽白鬃的白毛领、黑绑带与厚底靴，避免平庸街头穿搭。"
        )
        return {
            "meta": {
                "medium": "japanese_manga_color_cover",
                "task_type": "image",
                "duration_sec": 0,
                "aspect_ratio": "3:4",
                "pacing": "still_editorial",
            },
            "intent_lock": [text],
            "visual_spec": {
                "subject": {
                    "description": "a charismatic young woman personifying the mythical Chinese beast Bai Ze lunging dynamically toward the lens, one gloved hand reaching boldly into the immediate foreground while her sleek silhouette recedes powerfully upward",
                    "consistency_anchors": [
                        "flowing silver-white windswept hair",
                        "sculpted pale ivory curved ram-like horns adorned with sleek gold cuffs",
                        "piercing amber-gold eyes with a subtle third-eye mark on her forehead",
                        "luminous white beast tail sweeping across the frame",
                    ],
                    "wardrobe": wardrobe_en,
                },
                "staging": {
                    "foreground": "oversized gloved hand reaching aggressively toward the lens with swirling translucent ancient beast-codex scrolls",
                    "midground": "dynamic diagonal silhouette of Bai Ze in dramatic foreshortening",
                    "background": "high-contrast graphic negative space with glowing vermilion-gold sigils spiraling into depth",
                },
                "action_timeline": [
                    {
                        "t": "0s",
                        "motion": "explosive frozen key-pose lunging toward the lens as silver hair, white beast tail, and ancient scrolls whip dynamically across the frame",
                    }
                ],
                "camera": {
                    "shot_size": "full-body dynamic perspective shot",
                    "angle": "extreme low-angle worm's-eye view with sharp Dutch tilt",
                    "movement": "extreme low-angle worm's-eye view with dramatic foreshortening and a sharp Dutch tilt diagonal composition",
                    "optics": "ultra-wide 18mm dramatic foreshortening perspective",
                },
                "lighting_color": {
                    "lighting": "razor-sharp backlit rim lighting with deep graphic black ink shadows",
                    "palette": "high-contrast minimalist palette of crisp white, deep ink black, and electric vermilion-gold accents",
                },
                "art_texture": {
                    "style": "high-impact modern Japanese manga color cover illustration",
                    "details": "bold expressive G-pen ink linework with varying line weights, subtle halftone screentone textures, high-fashion editorial energy",
                },
            },
            "leverage_terms": [
                {
                    "term": "Extreme Low-Angle Foreshortening & Dutch Tilt（极限低机位夸张透视与荷兰角斜切）",
                    "plain_explain": "极低仰拍加斜切构图，让伸向镜头的手夸张放大、远处躯干急剧收缩，制造强烈的破框压迫感。",
                    "impact": "high",
                    "dimension": "camera",
                },
                {
                    "term": "Bold G-Pen Ink Linework & Halftone Screentone（硬朗 G 笔墨线与网点肌理）",
                    "plain_explain": "锁定地道日系潮流漫画彩页质感（粗细顿挫蘸水笔线 + 利落黑影 + 网点），避免油腻厚涂风。",
                    "impact": "high",
                    "dimension": "style",
                },
                {
                    "term": wardrobe_term,
                    "plain_explain": wardrobe_explain,
                    "impact": "high",
                    "dimension": "wardrobe",
                },
                {
                    "term": "High-Contrast Graphic Palette + Rim Lighting（高反差平面撞色与锐利轮廓逆光）",
                    "plain_explain": "以纯白与墨黑做极简强反差，点亮朱红赤金神眼与符文，配硬朗轮廓逆光拉满视觉张力。",
                    "impact": "high",
                    "dimension": "lighting_color",
                },
            ],
            "guardrails": {
                "max_camera_moves": 1,
                "avoid": ["stiff standing pose", "muddy 3D render texture", "extra fingers"],
            },
            "plain_preview": (
                "画面呈现日系潮流漫画彩色封面质感：极低仰角加斜切对角线构图，白泽化身的银发少女俯冲伸手向镜头逼近。"
                "形象紧扣古籍白泽核心特征（雪白毛发意象、弯曲瑞兽双角、额心第三眼印记、白兽长尾与环绕《白泽图》符卷），"
                "搭配前卫高定剪裁与黑白赤金高反差撞色。"
            ),
            "auto_filled_assumptions": [
                "原典白泽的“多目通万物”意象已优雅收敛为额心金色竖瞳印记与悬浮《白泽图》古卷。",
                "默认采用 3:4 竖构图以最大化纵向透视张力，配色选用黑白极简底色配朱红赤金撞色。",
            ],
            "clarification_suggestions": [
                "升级顶级穿搭：衣服的设计可以参考巴黎时装秀和名牌设计",
                "切换黑白漫画：改成纯黑白日漫，不要彩色",
                "补充现代场景：背景加上赛博霓虹雨夜街头",
            ],
        }

    @staticmethod
    def _build_shuihu_ink_ir(text: str) -> Dict[str, Any]:
        dur_match = re.search(r"(\d+)\s*秒", text)
        duration = max(3, min(int(dur_match.group(1)), 15)) if dur_match else 5
        split_t = max(1, duration // 2)
        return {
            "meta": {
                "medium": "chinese_ink_sakuga",
                "task_type": "video",
                "duration_sec": duration,
                "aspect_ratio": "16:9",
                "pacing": "explosive_sakuga",
            },
            "intent_lock": [text],
            "visual_spec": {
                "subject": {
                    "description": "Lin Chong, a fierce Song Dynasty warrior from Water Margin gripping his long iron serpent spear adorned with a vivid crimson tassel",
                    "consistency_anchors": [
                        "fierce weathered warrior gaze beneath furrowed brows",
                        "long iron serpent spear with bright crimson tassel",
                        "billowing vivid crimson scarf contrasting monochrome ink",
                    ],
                    "wardrobe": "tattered dark indigo Song-Dynasty battle robe, weathered lamellar shoulder armor, bound cloth wrist bracers, and a billowing red scarf",
                },
                "staging": {
                    "foreground": "wind-driven snowdrifts and flying black ink droplets framing the lens",
                    "midground": "courtyard outside a snow-swept ruined mountain temple",
                    "background": "stark swirling ink-wash storm clouds and raw Xuan-paper negative space",
                },
                "action_timeline": [
                    {
                        "t": f"0-{split_t}s",
                        "motion": "Lin Chong plants his boot firmly and coils tightly as snow and dark ink mist spiral intensely toward his spearhead",
                    },
                    {
                        "t": f"{split_t}-{duration}s",
                        "motion": "he unleashes an explosive horizontal spear sweep, carving a ferocious liquid-ink shockwave arc trailing blazing vermilion-gold sparks, kinetic ink smear frames, and brief stark black-and-white impact frames as his robe and crimson scarf whip violently backward",
                    },
                ],
                "camera": {
                    "shot_size": "dramatic low-angle medium-wide shot",
                    "angle": "low-angle heroic perspective",
                    "movement": "snappy forward push-in with kinetic ink smear frames and brief slow-motion speed-ramping at the peak of the slash",
                    "optics": "28mm dynamic action cinema framing, crisp motion clarity",
                },
                "lighting_color": {
                    "lighting": "razor-sharp high-contrast ink shadows with glowing crimson-gold rim highlights on blade and scarf",
                    "palette": "monochrome ink black and stark paper white pierced by blazing vermilion-gold ember accents",
                },
                "art_texture": {
                    "style": "high-energy 2D Chinese ink-wash action animation combining expressive dry-brush feibai calligraphy strokes and fluid sakuga combat animation",
                    "details": "raw Xuan-paper grain, wet-on-wet ink splatter physics, fierce hand-drawn brushwork",
                },
            },
            "leverage_terms": [
                {
                    "term": "Dry-Brush Feibai Strokes & Xuan-Paper Grain（枯笔飞白与宣纸肌理）",
                    "plain_explain": "呈现真实毛笔高速扫过宣纸的干裂飞白与晕染层次，避免生硬的黑白滤镜感。",
                    "impact": "high",
                    "dimension": "style",
                },
                {
                    "term": "Sakuga Impact Frames & Ink Smear（冲击帧与泼墨动势涂抹帧）",
                    "plain_explain": "高速劈斩拉出墨迹残影，爆发瞬间闪过黑白高反差冲击帧，强化 2D 动作打击感。",
                    "impact": "high",
                    "dimension": "camera",
                },
                {
                    "term": "Liquid-Ink Shockwave & Vermilion-Gold Sparks（流体泼墨冲击波 + 朱砂火星拖尾）",
                    "plain_explain": "将抽象的“炫酷特效”具象为翻滚黑墨浪花与赤金火星拖尾，兼顾水墨格调与爆发张力。",
                    "impact": "high",
                    "dimension": "lighting_color",
                },
                {
                    "term": "Speed-Ramping Slow Motion（变速升格慢动作）",
                    "plain_explain": "蓄势极快、斩击爆开瞬间放慢半拍，突出泼墨炸裂与红围巾翻飞的视觉冲击。",
                    "impact": "high",
                    "dimension": "action_timeline",
                },
            ],
            "guardrails": {
                "max_camera_moves": 1,
                "avoid": ["dual-character tangled limb clipping", "cheap rainbow neon glow", "abrupt scene cut"],
            },
            "plain_preview": (
                f"一段 {duration} 秒国风 2D 水墨高燃动作镜头：风雪夜山神庙外，林冲紧握丈八蛇矛低身蓄势，"
                "镜头贴地疾推，漫天雪片与墨雾向枪尖聚拢；刹那间一枪横扫破空，劈出翻涌的流体泼墨冲击波与赤金火星，"
                "配合黑白冲击帧与变速慢动作定格，衣袍与红围巾剧烈翻飞。"
            ),
            "auto_filled_assumptions": [
                "原需求未指定具体人物，默认选取风雪水墨张力突出的「豹子头林冲（丈八蛇矛）」，可随时切换武松/鲁智深。",
                "为控制 5 秒动态预算、规避双人缠斗穿模，采用单人蓄势破空劈斩的高稳态动作结构。",
            ],
            "clarification_suggestions": [
                "切换人物：换成武松双戒刀 / 换成鲁智深禅杖重砸",
                "调整特效色：不要红金火星，改成青色雷电水墨特效 / 纯黑白不要彩色",
                "调整镜头：改成 8 秒、9:16 竖屏",
            ],
        }

    def _mock_revision(
        self, current_ir: Dict[str, Any], feedback: str
    ) -> Dict[str, Any]:
        updated = copy.deepcopy(current_ir)
        deltas: List[Dict[str, str]] = []
        fb = feedback.strip()
        vs = updated["visual_spec"]
        terms: List[Dict[str, Any]] = updated.get("leverage_terms", [])

        def upsert_term(dim: str, term: str, explain: str) -> None:
            for item in terms:
                if item.get("dimension") == dim:
                    item["term"] = term
                    item["plain_explain"] = explain
                    return
            terms.append(
                {
                    "term": term,
                    "plain_explain": explain,
                    "impact": "high",
                    "dimension": dim,
                }
            )

        positive_fb = re.sub(r"(不要|别太|去掉|取消|不要那么|不要太)[^，。,；;]*", "", fb)
        retrieved = self.kb.retrieve(positive_fb or fb)

        if retrieved.get("wardrobes"):
            wd = retrieved["wardrobes"][0]
            old_wd = vs["subject"].get("wardrobe") or "默认服饰设定"
            vs["subject"]["wardrobe"] = wd["english_spec"]
            upsert_term("wardrobe", wd["term"], wd["plain_explanation"])
            deltas.append(
                {
                    "dimension": "wardrobe（服装剪裁与配饰）",
                    "before": old_wd[:75] + ("..." if len(old_wd) > 75 else ""),
                    "after": f"{wd['term']} -> {wd['english_spec'][:75]}...",
                    "reason": wd["plain_explanation"],
                }
            )

        if retrieved.get("emotions"):
            emo = retrieved["emotions"][0]
            old_lc = f"{vs['lighting_color']['lighting']} | {vs['lighting_color']['palette']}"
            vs["lighting_color"]["lighting"] = ", ".join(emo["english_terms"][:2])
            vs["lighting_color"]["palette"] = ", ".join(emo["english_terms"][2:]) or emo["english_terms"][-1]
            upsert_term("lighting_color", emo["concept"], emo["plain_explanation"])
            deltas.append(
                {
                    "dimension": "lighting_color（光影与色调）",
                    "before": old_lc[:75] + ("..." if len(old_lc) > 75 else ""),
                    "after": f"{emo['concept']} -> {vs['lighting_color']['lighting']}",
                    "reason": emo["plain_explanation"],
                }
            )

        if "纯黑白" in fb or "不要彩色" in fb:
            old_pal = vs["lighting_color"]["palette"]
            vs["lighting_color"]["palette"] = (
                "strictly pure monochrome sumi-ink black and crisp paper white, zero color accents"
            )
            upsert_term(
                "lighting_color",
                "Pure Monochrome Ink Contrast（极简纯黑白反差）",
                "移除所有彩色点缀，仅靠浓墨、留白与网点/墨韵营造纯粹视觉张力。",
            )
            deltas.append(
                {
                    "dimension": "lighting_color.palette（色彩方案）",
                    "before": old_pal[:75],
                    "after": "Pure Monochrome Black & White（极简纯黑白）",
                    "reason": "去除彩色撞色，回归极致纯粹的黑白原画/水墨格调。",
                }
            )

        cam_triggers = ["推近", "拉近", "特写", "看脸", "表情", "环绕", "拉远", "俯瞰", "希区柯克", "横移", "对焦", "仰拍", "透视"]
        cam_candidates = [
            c
            for c in retrieved.get("cameras", [])
            if c.get("id") not in ("secondary_motion", "foreground_framing")
        ]
        if any(k in fb for k in cam_triggers) and cam_candidates:
            cam = cam_candidates[0]
            old_cam = f"{vs['camera']['shot_size']} / {vs['camera']['movement']}"
            vs["camera"]["movement"] = cam["english_phrase"]
            if any(k in fb for k in ["推近", "特写", "看脸", "表情"]):
                vs["camera"]["shot_size"] = "medium shot pushing gradually into close-up"
                vs["camera"]["optics"] = "85mm portrait lens, creamy shallow depth of field"
            elif any(k in fb for k in ["拉远", "俯瞰", "全景"]):
                vs["camera"]["shot_size"] = "wide establishing shot expanding into aerial panorama"
                vs["camera"]["optics"] = "24mm wide-angle cinema lens, deep atmospheric clarity"
            upsert_term("camera", cam["term"], cam["plain_explanation"])
            deltas.append(
                {
                    "dimension": "camera（景别与运镜）",
                    "before": old_cam[:75],
                    "after": f"{cam['term']} ({vs['camera']['shot_size']})",
                    "reason": cam["plain_explanation"],
                }
            )

        if retrieved.get("styles"):
            st = retrieved["styles"][0]
            old_style = vs["art_texture"]["style"]
            updated["meta"]["medium"] = st["id"]
            vs["art_texture"]["style"] = st["english_spec"]
            upsert_term("style", st["name"], st["plain_explanation"])
            deltas.append(
                {
                    "dimension": "art_texture（画风与媒介）",
                    "before": old_style[:75] + ("..." if len(old_style) > 75 else ""),
                    "after": f"{st['name']} -> {st['english_spec'][:70]}...",
                    "reason": st["plain_explanation"],
                }
            )

        if "武松" in fb:
            old_subj = vs["subject"]["description"]
            vs["subject"]["description"] = (
                "Wu Song, the fierce Pilgrim warrior from Water Margin wielding twin gleaming snow-forged precept blades"
            )
            vs["subject"]["consistency_anchors"] = [
                "iron headband securing wild dark hair",
                "twin curved snow-forged precept blades",
                "string of large wooden prayer beads whipping around his neck",
            ]
            deltas.append(
                {
                    "dimension": "subject（水浒人物与兵器）",
                    "before": old_subj[:75],
                    "after": "行者武松（雪花镔铁双戒刀 + 戒箍与念珠）",
                    "reason": "保留原有 2D 水墨动作原画、运镜与特效规格，仅将人物与武器替换为武松双刀。",
                }
            )
        elif "鲁智深" in fb:
            old_subj = vs["subject"]["description"]
            vs["subject"]["description"] = (
                "Lu Zhishen, the towering bearded warrior monk from Water Margin swinging a massive sixty-two-jin iron Zen staff"
            )
            vs["subject"]["consistency_anchors"] = [
                "muscular frame with floral back-and-arm tattoos peeking from robes",
                "massive heavy iron Buddhist Zen staff",
            ]
            deltas.append(
                {
                    "dimension": "subject（水浒人物与兵器）",
                    "before": old_subj[:75],
                    "after": "花和尚鲁智深（六十二斤水磨禅杖）",
                    "reason": "保留原有 2D 水墨动作原画与运镜特效，替换为更具重击压迫感的鲁智深禅杖。",
                }
            )

        dur_match = re.search(r"(\d+)\s*秒", fb)
        if dur_match:
            new_dur = max(3, min(int(dur_match.group(1)), 15))
            old_dur = updated["meta"]["duration_sec"]
            updated["meta"]["duration_sec"] = new_dur
            split_t = max(1, new_dur // 2)
            if len(vs["action_timeline"]) >= 2:
                vs["action_timeline"][0]["t"] = f"0-{split_t}s"
                vs["action_timeline"][1]["t"] = f"{split_t}-{new_dur}s"
            deltas.append(
                {
                    "dimension": "meta.duration_sec（时长与节奏）",
                    "before": f"{old_dur}秒",
                    "after": f"{new_dur}秒（时间轴重排为 0-{split_t}s / {split_t}-{new_dur}s）",
                    "reason": "重新分配起势与高潮动作时长，保证镜头节奏舒展。",
                }
            )

        if "竖屏" in fb or "9:16" in fb:
            old_ar = updated["meta"]["aspect_ratio"]
            updated["meta"]["aspect_ratio"] = "9:16"
            deltas.append(
                {
                    "dimension": "meta.aspect_ratio（画幅比例）",
                    "before": old_ar,
                    "after": "9:16 竖屏构图",
                    "reason": "适配手机短视频全屏构图，强化纵向动态张力。",
                }
            )

        if "雨" in fb or "下雪" in fb or "花瓣" in fb or "雷电" in fb:
            particle = (
                "crackle of cyan-blue ink lightning arcs"
                if "雷电" in fb
                else (
                    "fine slanted rain streaks with wet specular highlights"
                    if "雨" in fb
                    else (
                        "soft drifting snowflakes catching gentle backlight"
                        if "雪" in fb
                        else "delicate floating petals drifting through the air"
                    )
                )
            )
            old_bg = vs["staging"]["background"]
            vs["staging"]["background"] = f"{old_bg}, enriched with {particle}"
            deltas.append(
                {
                    "dimension": "staging（环境特效与粒子）",
                    "before": old_bg[:75],
                    "after": vs["staging"]["background"][:95],
                    "reason": "在保留原有主体与画风不变的前提下，叠加环境动态粒子增强空气流动感。",
                }
            )

        if not deltas:
            old_motion = vs["action_timeline"][-1]["motion"]
            vs["action_timeline"][-1]["motion"] = f"{old_motion}; refined nuance: {fb}"
            deltas.append(
                {
                    "dimension": "action_timeline（细节定向微调）",
                    "before": old_motion[:70],
                    "after": vs["action_timeline"][-1]["motion"][:90],
                    "reason": f"已按要求「{fb}」定向补充细节，未提及维度保持锁定不变。",
                }
            )

        updated["intent_lock"] = list(updated.get("intent_lock", [])) + [f"返修要求: {fb}"]
        change_summary = "；".join(f"{d['dimension']}已更新" for d in deltas)
        updated["plain_preview"] = (
            f"【增量升级完成（{change_summary}）】未提及的核心主体、构图与画风全部锁定不变，"
            f"重点落实了「{fb}」对应的专业参数。"
        )
        return {"updated_ir": updated, "revision_deltas": deltas}

    @staticmethod
    def _mock_compile(ir: Dict[str, Any]) -> Dict[str, str]:
        vs = ir["visual_spec"]
        subj = vs["subject"]
        stg = vs["staging"]
        cam = vs["camera"]
        lc = vs["lighting_color"]
        art = vs["art_texture"]
        timeline = vs.get("action_timeline", [])
        anchors = "; ".join(subj.get("consistency_anchors", []))
        wardrobe_clause = f" Wearing {subj['wardrobe']}." if subj.get("wardrobe") else ""

        t_narrative = ". ".join(
            f"During {b['t']}, {b['motion']}" for b in timeline if b.get("motion")
        )

        t2v = (
            f"{art['style']}. {cam['shot_size']}, {cam['angle']}, {cam['movement']}, "
            f"captured with {cam['optics']}. The main subject is {subj['description']} "
            f"({anchors}).{wardrobe_clause} Foreground features {stg['foreground']}; "
            f"midground shows {stg['midground']}; background reveals {stg['background']}. "
            f"Lighting and color: {lc['lighting']}, {lc['palette']}. "
            f"{t_narrative}. {art['details']}, maintaining strict subject and aesthetic consistency throughout."
        )

        opening_pose = timeline[0]["motion"] if timeline else "calm opening posture"
        i2v_keyframe = (
            f"{art['style']}. Still opening keyframe, {cam['shot_size']}, {cam['angle']}, {cam['optics']}. "
            f"{subj['description']} ({anchors}).{wardrobe_clause} Frozen in initial moment: {opening_pose}. "
            f"Layered depth with {stg['foreground']} in the foreground, {stg['midground']} in the midground, "
            f"and {stg['background']} in the distance. {lc['lighting']}, {lc['palette']}. {art['details']}."
        )

        motion_beats = ". ".join(
            f"({b['t']}) {b['motion']}" for b in timeline if b.get("motion")
        )
        i2v_motion = (
            f"Camera motion: {cam['movement']}. Temporal progression: {motion_beats}. "
            f"Smooth natural physics and secondary motion while preserving the exact character design, "
            f"wardrobe, lighting, and aesthetic of the opening frame."
        )

        t2i = (
            f"{art['style']}, {art['details']}. {cam['shot_size']}, {cam['angle']}, {cam['optics']}. "
            f"{subj['description']} ({anchors}).{wardrobe_clause} "
            f"Foreground: {stg['foreground']}; midground: {stg['midground']}; background: {stg['background']}. "
            f"{lc['lighting']}, {lc['palette']}."
        )

        return {
            "t2v_prompt": re.sub(r"\s+", " ", t2v).strip(),
            "i2v_keyframe_prompt": re.sub(r"\s+", " ", i2v_keyframe).strip(),
            "i2v_motion_prompt": re.sub(r"\s+", " ", i2v_motion).strip(),
            "t2i_prompt": re.sub(r"\s+", " ", t2i).strip(),
        }
