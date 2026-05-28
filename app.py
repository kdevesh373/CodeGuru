import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"

headers = {
    'Content-Type':'application/json'
}

def generate_response(prompt):
    data={
        "model": "qwen2.5-coder:1.5b",
        "prompt": prompt,
        "stream": True,
        "options": {"num_predict": 256 }
    }

    with requests.post(url, headers=headers, data=json.dumps(data), stream=True) as r:
        output = ""
        for line in r.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode("utf-8"))
                    if "response" in data:
                        output += data["response"]
                        yield output  
                except Exception as e:
                    print("Error:", e, line)

with gr.Blocks(theme=gr.themes.Soft(primary_hue="pink", secondary_hue="purple")) as demo:
    gr.Markdown(
        """
        <h1 style='text-align: center; color: maroon;'>💻 CodeGuru </h1>
        <p style='text-align: center;'>Ask me anything about coding, and I’ll respond in real-time! 🚀</p>
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            input_box = gr.Textbox(
                lines=4,
                placeholder="Type your question here...",
                label="Your Prompt",
                elem_classes="input-text"
            )
            submit_btn = gr.Button("⚡ Generate Response", variant="primary")

        with gr.Column(scale=2):
            output_box = gr.Textbox(
                lines=15,
                label="Response",
                show_copy_button=True,
                elem_classes="output-text"
            )

    submit_btn.click(fn=generate_response, inputs=input_box, outputs=output_box)

demo.launch(pwa=True, share=True)