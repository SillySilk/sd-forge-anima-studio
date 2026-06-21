"""Expression matrix loaded from hand-editable wildcard files in emotions/.

Each emotions/<category>.txt holds one emotion per line, pipe-delimited:
    key | name | emoji | tags | prose | weight
`tags` is a comma-separated Booru list. Lines starting with '#' are comments;
a '#polarity: positive|neutral|negative' directive sets the UI rollup for the
whole file. Booru tags keep LITERAL parens; the formatter escapes them at
compile time. Stdlib only."""
from __future__ import annotations

from pathlib import Path

_EMOTIONS_DIR = Path(__file__).parent / "emotions"
_FILE_ORDER = ["positive", "horror", "sorrow", "hostility", "anxiety", "cognitive"]
_FIELDS = ("key", "name", "emoji", "tags", "prose", "weight")


def _parse_file(path: Path) -> tuple[str, list[dict]]:
    polarity = "neutral"
    entries: list[dict] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            body = line[1:].strip()
            if body.lower().startswith("polarity:"):
                polarity = body.split(":", 1)[1].strip().lower()
                if polarity not in ("positive", "neutral", "negative"):
                    raise ValueError(
                        f"{path.name}: invalid polarity {polarity!r} "
                        f"(expected positive/neutral/negative)"
                    )
            continue
        cols = [c.strip() for c in line.split("|")]
        if len(cols) != len(_FIELDS):
            raise ValueError(
                f"{path.name}: expected {len(_FIELDS)} fields, got {len(cols)}: {line!r}"
            )
        key, name, emoji, tags, prose, weight = cols
        entries.append({
            "key": key,
            "name": name,
            "emoji": emoji,
            "tags": [t.strip() for t in tags.split(",") if t.strip()],
            "prose": prose,
            "weight": float(weight),
        })
    return polarity, entries


def load_matrix(emotions_dir: Path = _EMOTIONS_DIR) -> dict:
    matrix: dict = {}
    for stem in _FILE_ORDER:
        polarity, entries = _parse_file(emotions_dir / f"{stem}.txt")
        for e in entries:
            matrix[e["key"]] = {
                "name": e["name"],
                "emoji": e["emoji"],
                "category": stem,
                "polarity": polarity,
                "tags": e["tags"],
                "prose": e["prose"],
                "weight": e["weight"],
            }
    return matrix


EMOTION_MATRIX = load_matrix()
