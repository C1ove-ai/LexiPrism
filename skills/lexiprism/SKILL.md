---
name: lexiprism
description: >-
  Compiles plain-language creative or technical ideas into structured Domain IR,
  engine-specific professional prompts, and layman-friendly explanations with
  stateful locked incremental revisions.
---

# LexiPrism Intent Compiler Skill

Execute the 5-stage **LexiPrism Intent Compiler** workflow using the bundled domain lexicon (`./resources/aigc_lexicon.json`).

## Procedure

1. **Intent Diagnosis & Modality Routing (`video` vs `image`)**:
   - Lock core user intent into `intent_lock`.
   - Translate abstract adjectives and moods into concrete photographable or executable specifications.
2. **High-Leverage Terminology Refraction**:
   - Select 4–6 high-leverage domain terms and pair each with a plain-language explanation.
3. **Target-Model Dialect Compilation**:
   - **T2V**: 70–160 words chronological cinema prose, stripping legacy SD tags (`8k`, `masterpiece`, `best quality`).
   - **Dual-Stage Animation (`Keyframe + I2V`)**: Static opening keyframe (`t=0s`) decoupled from delta-only `I2V Motion` prompt (`45–90 words`).
   - **T2I**: Composition tension, character anchors, wardrobe tailoring, linework/texture, and lighting contrast.
4. **Drift Guard & Motion Budget Check**:
   - Verify full `intent_lock` coverage, no conflicting camera directions, and single-shot motion budget compliance.
5. **Dual-View Output & Locked Incremental Revisions**:
   - Present both the **AI-facing professional prompt** and **user-facing plain preview + terminology glossary**.
   - On follow-up revisions, lock untouched dimensions, patch only requested slots, and lead with a concise diff.
