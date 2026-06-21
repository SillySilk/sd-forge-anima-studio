from __future__ import annotations

from lib_anima.data.emotion import EMOTION_MATRIX
from lib_anima.formatter import PromptParts, compile_prompt
from lib_anima.recommend import recommend

# Expression-weight slider bounds (Anima attention weighting).
WEIGHT_MIN = 0.25
WEIGHT_MAX = 1.5
WEIGHT_DEFAULT = 1.0

# Friendly syntax labels -> formatter canonical keys.
SYNTAX_CHOICES = [
    ("Booru-Heavy Hybrid", "hybrid"),
    ("Natural Language Prose Only", "prose"),
    ("Escaped Booru Tags Only", "tags"),
    ("Interleaved High-Attention Block", "interleaved"),
]


def compile_emotion(emotion_key: str, weight: float, syntax: str,
                    base_prefix: str, strict_escape: bool) -> str:
    emo = EMOTION_MATRIX[emotion_key]
    parts = PromptParts(
        tags=list(emo["tags"]),
        prose=emo["prose"],
        group_weight=float(weight),
        base_prefix=base_prefix,
    )
    return compile_prompt(parts, syntax=syntax, strict_escape=strict_escape)


def build_ui():
    import gradio as gr
    from lib_anima.send_bridge import build_send_row

    _POL_ORDER = {"positive": 0, "neutral": 1, "negative": 2}
    _POL_GLYPH = {"positive": "＋", "neutral": "•", "negative": "－"}

    keys = sorted(
        EMOTION_MATRIX.keys(),
        key=lambda k: _POL_ORDER.get(EMOTION_MATRIX[k]["polarity"], 1),
    )  # stable: preserves within-polarity file order
    labels = [
        f'{_POL_GLYPH.get(EMOTION_MATRIX[k]["polarity"], "•")} '
        f'{EMOTION_MATRIX[k]["emoji"]} {EMOTION_MATRIX[k]["name"]}'
        for k in keys
    ]
    label_to_key = dict(zip(labels, keys))
    syntax_map = dict(SYNTAX_CHOICES)

    with gr.Row():
        with gr.Column(scale=1):
            picker = gr.Dropdown(labels, value=labels[0], label="Expression")
            weight = gr.Slider(
                WEIGHT_MIN, WEIGHT_MAX, value=WEIGHT_DEFAULT, step=0.05,
                label="Expression Weight (1.0 = neutral · 0.25 = faint dusting · 1.5 = exaggerated)",
            )
            syntax = gr.Dropdown([c[0] for c in SYNTAX_CHOICES],
                                 value=SYNTAX_CHOICES[0][0], label="Syntax Architecture")
            base_prefix = gr.Textbox(value="masterpiece, best quality, aesthetic", label="Base Prefix")
            strict = gr.Checkbox(value=True, label="Strict Booru escaping")
            gr.JSON(label="Anima preset (suggested gen params)", value=recommend())
        with gr.Column(scale=1):
            out = gr.Textbox(label="Compiled prompt", lines=6, interactive=False)
            compiled = gr.Textbox(visible=False)
            build_send_row(compiled)

    def _run(picker_label, weight_v, syntax_label, prefix, strict_v):
        key = label_to_key[picker_label]
        text = compile_emotion(key, float(weight_v), syntax_map[syntax_label], prefix, strict_v)
        return text, text

    inputs = [picker, weight, syntax, base_prefix, strict]
    for ctrl in inputs:
        ctrl.change(_run, inputs, [out, compiled])
    return compiled
