"""Pure prompt-formatting engine for Anima Studio. Stdlib only — no gradio/Forge imports."""
from __future__ import annotations

import json
from dataclasses import dataclass, field


def escape_booru(tag: str, strict: bool = True) -> str:
    r"""Escape literal parens as \( \). strict=False returns the raw (unescaped) tag.
    Idempotent: already-escaped parens are not doubled."""
    raw = tag.replace("\\(", "(").replace("\\)", ")")
    if not strict:
        return raw
    return raw.replace("(", "\\(").replace(")", "\\)")


def apply_weight(token: str, value: float) -> str:
    return f"({token}:{value:.2f})"


@dataclass
class PromptParts:
    tags: list[str] = field(default_factory=list)
    prose: str = ""
    lighting: str = ""
    weighted: dict[str, float] = field(default_factory=dict)
    structured: dict[str, str] = field(default_factory=dict)
    base_prefix: str = "masterpiece, best quality"
    # Single emphasis weight applied to the whole expression block (Anima/SD
    # attention weighting). 1.0 = neutral (emitted without parentheses); below
    # 1.0 de-emphasises down to a faint "dusting", above 1.0 exaggerates.
    group_weight: float = 1.0


def _render_tags(parts: PromptParts, strict_escape: bool) -> str:
    rendered = []
    for tag in parts.tags:
        esc = escape_booru(tag, strict=strict_escape)
        if tag in parts.weighted:
            esc = apply_weight(esc, parts.weighted[tag])
        rendered.append(esc)
    return ", ".join(rendered)


def _join_nonempty(segments: list[str], sep: str) -> str:
    return sep.join(s for s in segments if s)


def compile_prompt(parts: PromptParts, syntax: str = "hybrid", strict_escape: bool = True) -> str:
    tag_str = _render_tags(parts, strict_escape)
    prose_block = _join_nonempty([parts.prose, parts.lighting], " ")
    prefix = parts.base_prefix.strip()

    gw = parts.group_weight
    weighted = gw is not None and abs(gw - 1.0) > 1e-9
    tag_block = f"({tag_str}:{gw:.2f})" if (weighted and tag_str) else tag_str

    if syntax == "tags":
        return _join_nonempty([prefix, tag_block], ", ")
    if syntax == "prose":
        pblock = f"({prose_block}:{gw:.2f})" if (weighted and prose_block) else prose_block
        return _join_nonempty([prefix + "," if prefix else "", pblock], " ").strip()
    if syntax == "hybrid":
        head = _join_nonempty([prefix, tag_block], ", ")
        return _join_nonempty([head + "." if head else "", prose_block], " ").strip()
    if syntax == "interleaved":
        w = gw if weighted else 1.10
        block = f"({tag_str}:{w:.2f})" if tag_str else ""
        lit = f"({parts.lighting}:{w:.2f})" if parts.lighting else ""
        return _join_nonempty([block, parts.prose, lit], ", ")
    if syntax == "pseudo_json":
        obj = {"Meta": prefix, "Subject": tag_str}
        obj.update(parts.structured)
        if weighted:
            obj["Weight"] = f"{gw:.2f}"
        obj["Prose"] = prose_block
        return json.dumps(obj, indent=2)
    raise ValueError(f"unknown syntax: {syntax}")
