"""Send-to-prompt bridge. merge_prompt is pure (tested); build_send_row uses gradio."""
from __future__ import annotations


def merge_prompt(existing: str, addition: str, mode: str) -> str:
    if mode == "replace" or not existing.strip():
        return addition.strip()
    base = existing.strip().rstrip(",").rstrip()
    return f"{base}, {addition.strip()}"


def build_send_row(get_compiled):
    """Add a mode radio + Send-to-txt2img/img2img buttons. Imports gradio lazily
    so this module's pure helper stays importable without gradio."""
    import gradio as gr

    mode = gr.Radio(["append", "replace"], value="append", label="Send mode")
    with gr.Row():
        to_t2i = gr.Button("Send to txt2img", variant="primary")
        to_i2i = gr.Button("Send to img2img", variant="primary")
    to_t2i.click(fn=None, inputs=[get_compiled, mode], outputs=[],
                 _js="(text, mode) => { animaSendToTxt2img(text, mode); return []; }")
    to_i2i.click(fn=None, inputs=[get_compiled, mode], outputs=[],
                 _js="(text, mode) => { animaSendToImg2img(text, mode); return []; }")
    return mode
