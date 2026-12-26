# LexiPrism

> **Not just another prompt polisher — a Domain-Aware Intent Compiler that compiles rough, plain-language ideas into a controllable Domain IR (`IntentIR`) and engine-specific prompts, backed by plain-language diffs for locked multi-round revisions.**

LexiPrism refracts rough, plain-language ideas into a **model-agnostic Domain IR (`IntentIR`)**, compiles **engine-specific professional prompts (`T2V`, decoupled `Keyframe + I2V`, `T2I`)** alongside **human-readable visual previews and terminology glossaries**, and supports **locked multi-round incremental revisions**.

English | [简体中文](./README_ZH.md)

---

## Core Innovations & Contributions

| Dimension | Conventional Prompt Optimizers | LexiPrism |
| :--- | :--- | :--- |
| **1. Architecture** | Rewrite raw text directly into a single monolithic prompt tightly coupled to one model. | **Compiler Architecture (`IntentIR` + `Target-Model Compiler`)**: Decouples structured domain intent (`IntentIR`) from engine dialects, including automatic **Dual-Stage Animation Splitting** (static `Keyframe` at `t=0s` + delta-only `I2V Motion` prompt to prevent character drift). |
| **2. Interaction** | Single-turn black-box output; tweaking one detail often rewrites and drifts the entire style. | **Reversible Dual-View + Locked Incremental Revision**: Outputs both AI-ready prompts and plain-language previews/glossaries; follow-up edits patch only targeted slots, lock untouched dimensions, show explicit **Diffs**, and support instant rollback. |
| **3. Semantic Translation** | Prone to stuffing legacy low-signal tags (`8k`, `masterpiece`, `epic`) ignored by modern video models. | **Physically Grounded Compilation + Buzzword Sanitizer**: Translates abstract moods into photographable visual physics (framing scale, negative space, secondary motion, sakuga impact frames, architectural tailoring) while stripping legacy tag bloat. |
| **4. Guardrails** | No motion budget or conflict validation, causing distorted limbs or conflicting camera moves in 5s clips. | **Motion Budget & Drift Guard**: Protects core intent via `intent_lock` and validates camera conflicts, single-shot motion budgets, and subject consistency anchors before output. |
| **5. Delivery** | Scattered chat snippets or heavy closed SaaS platforms. | **Zero-Dependency Triple Interface**: Ships the same core engine and 6 pluggable domain packs as a **Local Web Studio**, **Interactive CLI/SDK** (any OpenAI-compatible API or local Ollama), and portable **Agent Skill (`SKILL.md`)**. |

### Compilation Pipeline

```mermaid
flowchart LR
    A["Plain-Language Idea"] --> B["01 Intent Diagnosis & Modality Router"]
    B --> C["02 Domain Lexicon Recall<br/>domains/*/lexicon.json"]
    C --> D["03 Domain IR Refraction<br/>IntentIR"]
    D --> E["04 Target-Model Compiler<br/>T2V / Keyframe+I2V / T2I"]
    E --> F["05 Motion Budget & Drift Guard"]
    F --> G["AI-Ready Prompts + Plain Explanation"]
    G -- "Locked Incremental Revision + Diff" --> D
```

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

## Quickstart

Built purely on **Python 3.10+ standard library** with zero external dependencies.

### 1. Local Web Studio (Recommended)
```bash
python web_app.py
```
Opens `http://127.0.0.1:8765`:
- Defaults to **Editorial Light** theme & **English UI**, with instant one-click **Light / Dark** and **EN / 中文** toggles;
- Runs out-of-the-box in **Offline Demo Mode** with no API key required;
- Click **⚙** in the top bar to hot-configure any OpenAI-compatible API (DeepSeek, OpenAI, Qwen, local Ollama, etc.) in memory without restarting.

### 2. Interactive CLI
```bash
# Offline demo mode
python cli.py --demo

# Real LLM API (copy .env.example to .env and set LLM_API_KEY)
python cli.py
```
Interactive commands: `/mode t2v | dual | t2i | all`, `/undo`, `/ir`, `/history`, `/export`, `ok` / `/done`.

### 3. Portable Agent Skill
Copy [`skills/lexiprism/`](./skills/lexiprism/) into your agent's skills directory.

---

## Built-in Domain Packs

Extend LexiPrism to any specialized domain by adding `domains/<domain_id>/lexicon.json`:

| Domain Pack | Path | Coverage |
| :--- | :--- | :--- |
| **AIGC Video, Animation & Visual Design** | [`domains/aigc/lexicon.json`](./domains/aigc/lexicon.json) | Mood-to-physics mappings, 14 style recipes, haute couture & character styling, camera/sakuga VFX vocabulary, anti-patterns |
| **Commercial & E-Commerce Photography** | [`domains/ecommerce_photo/lexicon.json`](./domains/ecommerce_photo/lexicon.json) | Strip softbox rim light, water caustics, 1/4000s splash freeze, macro condensation, travertine pedestals |
| **UI / UX & Design Systems** | [`domains/ui_design/lexicon.json`](./domains/ui_design/lexicon.json) | Layered surfaces, Bento grid & 8pt rhythm, spring micro-interactions, typography hierarchy |
| **Architecture & Interior Rendering** | [`domains/architecture/lexicon.json`](./domains/architecture/lexicon.json) | Wabi-sabi microcement, indirect cove lighting, parametric facades, 24mm tilt-shift two-point perspective |
| **AI Music & Audio (Suno / Udio)** | [`domains/music_audio/lexicon.json`](./domains/music_audio/lexicon.json) | Cinematic orchestration, Lo-Fi boom-bap Rhodes chords, late-night noir jazz, dark synthwave |
| **Software Engineering & Architecture** | [`domains/coding/lexicon.json`](./domains/coding/lexicon.json) | Adaptive throttling, token buckets, virtualized UI, hexagonal architecture, idempotency keys, singleflight |

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) to contribute a new domain pack.

---

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

[MIT](./LICENSE)
