from __future__ import annotations

from lib_anima.data.stage import PRESETS, PROP_LIBRARY
from lib_anima.formatter import PromptParts, compile_prompt

SYNTAX_CHOICES = [
    ("Spatial Prose + Escaped Tags", "hybrid"),
    ("Structured Pseudo-JSON", "pseudo_json"),
]
_PLANES = [("back", "background plane"), ("mid", "midground area"), ("front", "immediate foreground")]


def _describe_group(props_in_plane, plane_name):
    if not props_in_plane:
        return ""
    items = []
    for p in props_in_plane:
        lib = PROP_LIBRARY[p["prop"]]
        items.append(f"occupying the {p['x']} coordinate is {lib['desc']} (`{lib['tag']}`)")
    if len(items) == 1:
        body = items[0]
    elif len(items) == 2:
        body = " and ".join(items)
    else:
        body = ", ".join(items[:-1]) + ", and " + items[-1]
    return f"In the {plane_name}, {body}. "


def compile_stage(environment: str, scale: str, lighting: str, no_humans: bool,
                  props: list[dict], syntax: str, base_prefix: str, strict_escape: bool) -> str:
    env_tag = "indoors" if environment == "indoor" else "outdoors"
    tags = [env_tag]
    if no_humans:
        tags += ["scenery", "no humans"]
    seen = set(tags)
    for p in props:
        t = PROP_LIBRARY[p["prop"]]["tag"]
        if t not in seen:
            tags.append(t)
            seen.add(t)

    prose = (f"The spatial composition reveals a {scale} {environment} environment, "
             f"defined strictly by its structural volume. Lighting is established as {lighting}. ")
    if props:
        prose += "The stage is populated with the following structural arrangements: "
        for z, plane_name in _PLANES:
            prose += _describe_group([p for p in props if p["z"] == z], plane_name)
    else:
        prose += "The volume is entirely empty, devoid of internal architecture or objects."

    structured = {
        "Subject": ", ".join(tags),
        "Environment": environment,
        "VolumeScale": scale,
        "Illumination": lighting,
    }
    parts = PromptParts(tags=tags, prose=prose, structured=structured, base_prefix=base_prefix)
    return compile_prompt(parts, syntax=syntax, strict_escape=strict_escape)


def build_ui():
    import gradio as gr
    from lib_anima.send_bridge import build_send_row

    syntax_map = dict(SYNTAX_CHOICES)
    prop_keys = list(PROP_LIBRARY.keys())

    def _preset_choices(env):
        return [(PRESETS[env][k]["name"], k) for k in PRESETS[env]]

    with gr.Row():
        with gr.Column():
            environment = gr.Radio(["indoor", "outdoor"], value="indoor", label="Environment")
            preset = gr.Dropdown([c[0] for c in _preset_choices("indoor")],
                                 label="Load preset (optional)")
            scale = gr.Textbox("balanced", label="Volume scale")
            lighting = gr.Textbox("soft ambient", label="Lighting")
            no_humans = gr.Checkbox(value=True, label="Scenery only (no humans)")
            props_df = gr.Dataframe(
                headers=["prop", "z", "x"],
                datatype=["str", "str", "str"],
                value=[["sofa", "mid", "center"]],
                label="Props (prop key; z=front/mid/back; x=left/center/right)",
                col_count=(3, "fixed"),
            )
            syntax = gr.Dropdown([c[0] for c in SYNTAX_CHOICES], value=SYNTAX_CHOICES[0][0], label="Syntax")
            prefix = gr.Textbox("masterpiece, best quality, highres", label="Base prefix")
            strict = gr.Checkbox(value=True, label="Strict Booru escaping")
        with gr.Column():
            out = gr.Textbox(label="Compiled prompt", lines=10, interactive=False)
            compiled = gr.Textbox(visible=False)
            build_send_row(compiled)

    def _rows_to_props(rows):
        props = []
        # gr.Dataframe gives a list of rows or a DataFrame-like; normalize to lists.
        try:
            iterable = rows.values.tolist()  # pandas DataFrame
        except AttributeError:
            iterable = rows or []
        for row in iterable:
            if not row or not row[0]:
                continue
            key = str(row[0]).strip()
            if key not in PROP_LIBRARY:
                continue
            z = str(row[1]).strip() if len(row) > 1 and row[1] else "mid"
            x = str(row[2]).strip() if len(row) > 2 and row[2] else "center"
            props.append({"prop": key, "z": z, "x": x})
        return props

    def _run(env, sc, lt, nh, rows, syntax_label, pf, st):
        props = _rows_to_props(rows)
        text = compile_stage(env, sc, lt, nh, props, syntax_map[syntax_label], pf, st)
        return text, text

    def _on_env_change(env):
        choices = [c[0] for c in _preset_choices(env)]
        return gr.update(choices=choices, value=None)

    environment.change(_on_env_change, [environment], [preset])

    inputs = [environment, scale, lighting, no_humans, props_df, syntax, prefix, strict]
    for ctrl in inputs:
        ctrl.change(_run, inputs, [out, compiled])
    return compiled
