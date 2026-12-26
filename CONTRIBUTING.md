# Contributing to LexiPrism

LexiPrism uses pluggable JSON domain packs under `domains/<domain_id>/lexicon.json`. Contributions for new vertical domains, terminology refinements, and target-model compilers are welcome.

## Adding a Domain Pack

1. Create `domains/<your_domain>/lexicon.json` with the following structure:
   - `domain_id`, `domain_name`, `version`, `description`
   - `emotion_to_visual_physics`: maps plain-language intent or moods into concrete technical/physical specifications
   - `style_recipes`: domain style or paradigm recipes
   - `fashion_and_wardrobe_lexicon`: optional sub-domain styling vocabulary
   - `camera_and_motion_lexicon`: high-leverage operational/cinematography terms
   - `anti_patterns`: known failure modes paired with concrete fixes
2. Every entry should provide:
   - High-leverage domain terminology that meaningfully changes downstream execution
   - A concise `plain_explanation` understandable by non-specialists
3. Run the test suite before opening a pull request:
   ```bash
   python -m unittest discover -s tests -v
   ```
