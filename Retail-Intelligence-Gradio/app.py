
import gradio as gr

from apps.gradio_app import build_app, CSS


if __name__ == "__main__":
    demo = build_app()

    demo.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False,
        theme=gr.themes.Soft(),
        css=CSS,
        footer_links=[]
    )
