# LexiPrism

**A Domain-Aware Intent Compiler for Creators and AI Agents.**

LexiPrism refracts rough, plain-language ideas into a **model-agnostic Domain IR (`IntentIR`)**, compiles **engine-specific professional prompts (`T2V`, decoupled `Keyframe + I2V`, `T2I`)** alongside **human-readable visual previews and terminology glossaries**, and supports **locked multi-round incremental revisions**.

English | [简体中文](./README.md)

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
