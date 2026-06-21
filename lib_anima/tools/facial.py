from __future__ import annotations

from lib_anima.formatter import PromptParts, compile_prompt

SYNTAX_CHOICES = [
    ("Pure Hybrid Natural Language", "hybrid"),
    ("Structured Pseudo-JSON", "pseudo_json"),
    ("Escaped Booru Tags Only", "tags"),
    ("Pure Natural Language", "prose"),
]
FACE_SHAPES = ["oval", "diamond", "round", "square", "heart"]
EYE_SHAPES = ["almond", "feline", "doe", "downturned", "monolid"]
COSMETICS = ["eyeliner", "mascara", "blush", "contour", "gloss", "matte"]


def _cheek_prose(c):
    return ("highly prominent, sharp cheekbones" if c > 70
            else "soft, indistinct cheeks" if c < 30 else "naturally defined cheekbones")


def _jaw_prose(j):
    return ("a sharp, highly structured jawline" if j > 70
            else "a soft, rounded jawline" if j < 30 else "a balanced jawline")


def compile_facial(face_shape, eye_shape, cheekbone, jawline, hair_color, eye_color,
                   skin_tone, brow_color, cosmetics, syntax, base_prefix, strict_escape) -> str:
    bc = {"match": hair_color, "darker": f"dark {hair_color}", "black": "deep black",
          "bleached": "bleached invisible"}.get(brow_color, hair_color)
    tags = ["1girl", "solo", "close-up portrait", f"{hair_color} hair",
            f"{eye_color} eyes", f"{skin_tone} skin"]
    cos_tag = {"eyeliner": ["winged eyeliner", "makeup"], "mascara": ["mascara", "long eyelashes"],
               "blush": ["blush"], "gloss": ["lip gloss"], "matte": ["lipstick"],
               "contour": ["contoured face"]}
    for c in cosmetics:
        tags += cos_tag.get(c, [])
    if eye_shape == "feline":
        tags.append("tsurime")
    if eye_shape == "downturned":
        tags.append("tareme")

    cheek_p, jaw_p = _cheek_prose(int(cheekbone)), _jaw_prose(int(jawline))
    prose = (f"A detailed anatomical portrait mapping the cranial and facial structure. "
             f"The subject possesses a {face_shape}-shaped face, defined by {cheek_p} and {jaw_p}. "
             f"Her ocular geometry features {eye_shape}-shaped eyes with {eye_color} irises, "
             f"framed by {bc} eyebrows. The pigmentation reveals {skin_tone} skin and {hair_color} hair. ")
    cos_prose = {"eyeliner": "sharp winged eyeliner stretching from the outer canthus",
                 "mascara": "heavy volumetric mascara accentuating thick lashes",
                 "blush": "diffused blush applied across the zygomatic arches",
                 "contour": "structural contouring emphasizing bone depth and facial hollows",
                 "gloss": "a high-gloss, reflective lip texture",
                 "matte": "a flat, opaque matte lip texture"}
    applied = [cos_prose[c] for c in cosmetics if c in cos_prose]
    if applied:
        prose += f"Topological cosmetic application includes {', '.join(applied)}."

    structured = {"Subject": ", ".join(tags),
                  "CranialStructure": f"{face_shape} face, {cheek_p}, {jaw_p}",
                  "OcularGeometry": f"{eye_shape} eyes, {bc} brows",
                  "CosmeticTopography": ", ".join(applied) if applied else "none"}
    parts = PromptParts(tags=tags, prose=prose, structured=structured, base_prefix=base_prefix)
    return compile_prompt(parts, syntax=syntax, strict_escape=strict_escape)


def build_ui():
    import gradio as gr
    from lib_anima.send_bridge import build_send_row

    syntax_map = dict(SYNTAX_CHOICES)
    with gr.Row():
        with gr.Column():
            face = gr.Dropdown(FACE_SHAPES, value="oval", label="Face shape")
            eye = gr.Dropdown(EYE_SHAPES, value="almond", label="Eye shape")
            cheek = gr.Slider(0, 100, value=40, label="Cheekbone prominence")
            jaw = gr.Slider(0, 100, value=45, label="Jawline definition")
            hair = gr.Textbox("black", label="Hair color")
            eyec = gr.Textbox("blue", label="Eye color")
            skin = gr.Textbox("fair", label="Skin tone")
            brow = gr.Dropdown(["match", "darker", "black", "bleached"], value="match", label="Brow color")
            cosmetics = gr.CheckboxGroup(COSMETICS, label="Cosmetics")
            syntax = gr.Dropdown([c[0] for c in SYNTAX_CHOICES], value=SYNTAX_CHOICES[0][0], label="Syntax")
            prefix = gr.Textbox("masterpiece, best quality", label="Base prefix")
            strict = gr.Checkbox(value=True, label="Strict Booru escaping")
        with gr.Column():
            out = gr.Textbox(label="Compiled prompt", lines=8, interactive=False)
            compiled = gr.Textbox(visible=False)
            build_send_row(compiled)

    inputs = [face, eye, cheek, jaw, hair, eyec, skin, brow, cosmetics, syntax, prefix, strict]

    def _run(fa, ey, ch, ja, ha, ec, sk, br, cos, syn, pf, st):
        text = compile_facial(fa, ey, ch, ja, ha, ec, sk, br, cos, syntax_map[syn], pf, st)
        return text, text

    for ctrl in inputs:
        ctrl.change(_run, inputs, [out, compiled])
    return compiled
