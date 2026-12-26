# LexiPrism

> **Not just another prompt polisher — an Intent Compiler that compiles rough, plain-language ideas into a controllable Domain IR (`IntentIR`) and engine-specific prompts, backed by plain-language diffs for locked multi-round revisions.**

LexiPrism refracts rough, plain-language ideas into a **model-agnostic Domain IR (`IntentIR`)**, compiles **engine-specific professional prompts (`T2V`, decoupled `Keyframe + I2V`, `T2I`)** alongside **human-readable visual previews and terminology glossaries**, and supports **locked multi-round incremental revisions**.

English | [简体中文](./README.md)

---

## Core Innovations & Contributions

| Dimension | Conventional Prompt Optimizers | LexiPrism |
| :--- | :--- | :--- |
| **1. Architecture** | Rewrite raw text directly into a single monolithic prompt tightly coupled to one model. | **Compiler Architecture (`IntentIR` + `Target-Model Compiler`)**: Decouples structured domain intent (`IntentIR`) from engine dialects, including automatic **Dual-Stage Animation Splitting** (static `Keyframe` at `t=0s` + delta-only `I2V Motion` prompt to prevent character drift). |
| **2. Interaction** | Single-turn black-box English output; tweaking one detail often rewrites and drifts the entire style. | **Reversible Dual-View + Locked Incremental Revision**: Outputs both AI-ready prompts and plain-language previews/glossaries; follow-up edits patch only targeted slots, lock untouched dimensions, show explicit **Diffs**, and support instant rollback. |
| **3. Semantic Translation** | Prone to stuffing legacy low-signal tags (`8k`, `masterpiece`, `epic`) ignored by modern video models. | **Physically Grounded Compilation + Buzzword Sanitizer**: Translates abstract moods into photographable visual physics (framing scale, negative space, secondary motion, sakuga impact frames, architectural tailoring) while stripping legacy tag bloat. |
| **4. Guardrails** | No motion budget or conflict validation, causing distorted limbs or conflicting camera moves in 5s clips. | **Motion Budget & Drift Guard**: Protects core intent via `intent_lock` and validates camera conflicts, single-shot motion budgets, and subject consistency anchors before output. |
| **5. Delivery** | Scattered chat snippets or heavy closed SaaS platforms. | **Zero-Dependency Triple Interface**: Ships the same core engine and 6 pluggable domain packs as a **Local Web Studio**, **Interactive CLI/SDK** (any OpenAI-compatible API or local Ollama), and portable **Agent Skill (`SKILL.md`)**. |

---

## Showcase

Both 5s 480p sample videos below were generated with **Kling 4.5 Preview** after **a single round of LexiPrism prompt compilation** from a rough one-line description:

| Sample | Raw Input | Generation Spec | Video |
| :--- | :--- | :--- | :--- |
| **Demo 1 · 2D Ink-Wash Cliff Clash** | *"Water Margin character, 2D ink-wash style, cool VFX fight"* | Kling 4.5 Preview · 5s · 480p (1 round) | [`assets/showcase/demo1.mp4`](./assets/showcase/demo1.mp4) |
| **Demo 2 · Snowy Temple Ink-Wash Spear Sweep** | *"Water Margin character, 2D ink-wash style, cool VFX fight"* | Kling 4.5 Preview · 5s · 480p (1 round) | [`assets/showcase/demo2.mp4`](./assets/showcase/demo2.mp4) |

<video src="https://github.com/C1ove-ai/LexiPrism/raw/main/assets/showcase/demo1.mp4" controls width="100%"></video>

<video src="https://github.com/C1ove-ai/LexiPrism/raw/main/assets/showcase/demo2.mp4" controls width="100%"></video>

---

## Key Capabilities

- **Compiler Architecture (`IntentIR` + Target-Model Compilers)**: Separates domain semantics from model-specific prompt syntax. Automatically splits animations into a static `Keyframe Prompt` (`t=0s`) and a delta-only `I2V Motion Prompt` to minimize character drift.
- **Locked Multi-Round Incremental Revision**: Patches only requested dimensions, locks untouched anchors and styling, displays structured diffs, and supports `/undo` version rollback.
- **Dual-View Output**: Pairs AI-ready prompts with plain-language previews, `Jargon ↔ Plain Explanation` cards, and explicit assumption notes.
- **Physically Grounded Translation & Sanitization**: Maps abstract moods into concrete optical, architectural, or engineering specifications while stripping legacy low-signal tags (`8k`, `masterpiece`, `best quality`).
- **Pluggable Domain Packs**: Ships with 6 built-in vertical lexicons (`aigc`, `ecommerce_photo`, `ui_design`, `architecture`, `music_audio`, `coding`) under `domains/`.
- **Zero-Dependency Triple Interface**: Built purely on Python 3.10+ stdlib as a **Local Web Studio**, **Interactive CLI**, and portable **Agent Skill**.

---

## Quickstart

Requires **Python 3.10+** with zero external dependencies.

### 1. Local Web Studio
```bash
python web_app.py
```
Opens `http://127.0.0.1:8765` with Light/Dark themes, an offline demo engine, an interactive domain lexicon drawer, and hot-configurable OpenAI-compatible API settings.

### 2. Interactive CLI
```bash
python cli.py --demo
# Or copy .env.example to .env and configure LLM_API_KEY:
python cli.py
```

### 3. Agent Skill
Copy [`skills/lexiprism/`](./skills/lexiprism/) into your agent's skills directory.

---

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

[MIT](./LICENSE)
