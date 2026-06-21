# Anima Studio — Forge Neo extension

Adds a single **"Anima"** tab to Forge Neo with four native-Gradio prompt builders for the
Anima checkpoint. Each tool turns UI selections into a prompt string and can push it straight
into the txt2img / img2img prompt boxes.

## Tools

- **Emotion** — facial-expression prompts from an expression matrix (intensity-scaled weighting).
- **Facial** — cranial/cosmetic morphology (face/eye shape, cheekbone/jaw, cosmetics).
- **Anatomy** — female body archetypes + posture dynamics.
- **Stage** — spatial composition: environment, scale, lighting, and a prop list placed by
  depth (front/mid/back) and position (left/center/right).

## How it honors Anima's text encoder

This extension's prompt engine (`lib_anima/formatter.py`) mirrors how Anima's
`backend/text_processing/anima_engine.py` parses prompts:

- **Comma-space invariant** — segments are always joined with `", "`, never compressed. Anima's
  Qwen tokenizer parses adjacent tokens individually only when commas are followed by a space.
- **Booru parens escaped** `\(` `\)` by default (strict mode toggle). Unescaped `()` mean
  attention weighting.
- **Emphasis weighting** `(token:1.30)` is emitted where useful; it is valid for Anima via the
  T5 weight channel.

## Output formats (per tool)

`hybrid` (tags + prose block), `prose`, `tags`, `pseudo_json`, and (Emotion only) `interleaved`.

## Generation recommendations

Each tool shows suggested params seeded from the Anima preset — **ER SDE / Beta / 32 steps /
CFG 4.0**. These are display-only and are never auto-applied to the sampler.

## Install / deploy

From the source project root, run `deploy-to-forge.bat` (mirrors this folder into
`forge-neo/extensions/`), then fully restart Forge (`webui.settings.bat`) — Reload UI does not
load a newly added extension. An "Anima" tab appears in the top tab bar.

## Tests

Pure-function modules (`formatter`, `recommend`, `data/*`, `send_bridge.merge_prompt`, each
tool's `compile_*`) are covered by `pytest` in the source project (`python -m pytest`). The
Gradio UI and the JS send-bridge are verified manually in a running Forge.

See the source project's `FORGE-NEO-CUSTOM.md` for the target build's specifics.
