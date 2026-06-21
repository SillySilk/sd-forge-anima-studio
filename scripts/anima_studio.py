import gradio as gr
from modules import script_callbacks

from lib_anima.tools import emotion, facial, anatomy, stage


def on_ui_tabs():
    with gr.Blocks(analytics_enabled=False) as anima_block:
        gr.Markdown("## Anima Studio — prompt builders for the Anima checkpoint")
        with gr.Tabs():
            with gr.Tab("Emotion"):
                emotion.build_ui()
            with gr.Tab("Facial"):
                facial.build_ui()
            with gr.Tab("Anatomy"):
                anatomy.build_ui()
            with gr.Tab("Stage"):
                stage.build_ui()
    return [(anima_block, "Anima", "anima_studio_tab")]


script_callbacks.on_ui_tabs(on_ui_tabs)
