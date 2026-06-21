from __future__ import annotations

from lib_anima.data.anatomy import ANATOMY_TAXONOMY, POSTURE_DYNAMICS
from lib_anima.formatter import PromptParts, compile_prompt

SYNTAX_CHOICES = [
    ("Hierarchical Sequence", "hybrid"),
    ("Structured Pseudo-JSON", "pseudo_json"),
    ("Pure Escaped Booru Tags", "tags"),
    ("Pure Natural Language", "prose"),
]


def compile_anatomy(archetype_key: str, posture_key: str, syntax: str,
                    base_prefix: str, strict_escape: bool) -> str:
    arch = ANATOMY_TAXONOMY[archetype_key]
    posture = POSTURE_DYNAMICS.get(posture_key, POSTURE_DYNAMICS["none"])

    tags = ["1girl", "solo"] + list(arch["tags"]) + list(posture["tags"])
    prose = arch["prose"]
    if posture["prose"]:
        prose = f"{prose} {posture['prose']}"

    structured = {
        "Subject": ", ".join(["1girl", "solo"] + list(arch["tags"])),
        "Archetype": arch["name"],
        "Posture": ", ".join(posture["tags"]) if posture["tags"] else "neutral",
    }
    parts = PromptParts(tags=tags, prose=prose, structured=structured, base_prefix=base_prefix)
    return compile_prompt(parts, syntax=syntax, strict_escape=strict_escape)


def build_ui():
    import gradio as gr
    from lib_anima.send_bridge import build_send_row

    arch_keys = list(ANATOMY_TAXONOMY.keys())
    arch_labels = [ANATOMY_TAXONOMY[k]["name"] for k in arch_keys]
    arch_label_to_key = dict(zip(arch_labels, arch_keys))
    posture_keys = list(POSTURE_DYNAMICS.keys())
    syntax_map = dict(SYNTAX_CHOICES)

    with gr.Row():
        with gr.Column():
            arch = gr.Dropdown(arch_labels, value=arch_labels[0], label="Anatomical archetype")
            posture = gr.Dropdown(posture_keys, value="none", label="Posture dynamics")
            syntax = gr.Dropdown([c[0] for c in SYNTAX_CHOICES], value=SYNTAX_CHOICES[0][0], label="Syntax")
            prefix = gr.Textbox("masterpiece, best quality", label="Base prefix")
            strict = gr.Checkbox(value=True, label="Strict Booru escaping")
        with gr.Column():
            out = gr.Textbox(label="Compiled prompt", lines=8, interactive=False)
            compiled = gr.Textbox(visible=False)
            build_send_row(compiled)

    inputs = [arch, posture, syntax, prefix, strict]

    def _run(arch_label, posture_v, syntax_label, pf, st):
        text = compile_anatomy(arch_label_to_key[arch_label], posture_v,
                               syntax_map[syntax_label], pf, st)
        return text, text

    for ctrl in inputs:
        ctrl.change(_run, inputs, [out, compiled])
    return compiled
