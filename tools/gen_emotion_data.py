"""Regenerate the inline EMOTION_MATRIX in the HTML prototype from the wildcard
files. Run after editing lib_anima/data/emotions/*.txt:

    python sd-forge-anima-studio/tools/gen_emotion_data.py

Stdlib only."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]   # sd-forge-anima-studio/
REPO = ROOT.parent                           # repo root
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from lib_anima.data.emotion import load_matrix  # noqa: E402

HTML = REPO / "anima_emotion_translator_prompt_builder.html"
BEGIN = "        // <emotion-data>"
END = "        // </emotion-data>"


def render_js(matrix: dict) -> str:
    out = ["        const EMOTION_MATRIX = {"]
    for key, v in matrix.items():
        out.append(
            "            {k}: {{ name: {name}, category: {cat}, polarity: {pol}, "
            "emoji: {emoji}, tags: {tags}, prose: {prose}, weight: {weight} }},".format(
                k=json.dumps(key),
                name=json.dumps(v["name"], ensure_ascii=False),
                cat=json.dumps(v["category"], ensure_ascii=False),
                pol=json.dumps(v["polarity"], ensure_ascii=False),
                emoji=json.dumps(v["emoji"], ensure_ascii=False),
                tags=json.dumps(v["tags"], ensure_ascii=False),
                prose=json.dumps(v["prose"], ensure_ascii=False),
                weight=v["weight"],
            )
        )
    out.append("        };")
    return "\n".join(out)


def main() -> None:
    matrix = load_matrix()
    lines = HTML.read_text(encoding="utf-8").splitlines()
    try:
        i, j = lines.index(BEGIN), lines.index(END)
    except ValueError as exc:
        raise SystemExit("marker comments not found in HTML") from exc
    new = lines[: i + 1] + render_js(matrix).splitlines() + lines[j:]
    HTML.write_text("\n".join(new) + "\n", encoding="utf-8")
    print(f"stamped {len(matrix)} emotions into {HTML.name}")


if __name__ == "__main__":
    main()
