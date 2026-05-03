import gradio as gr
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_ui(prompt):
    if not prompt:
        return "Please describe the UI component you want to build."

    model = genai.GenerativeModel('gemini-1.5-pro')
    
    full_prompt = f"""
    You are an expert Senior Front-end Developer. Convert the following description into a high-quality React component using Tailwind CSS.
    
    Description: {prompt}
    
    Requirements:
    1. Use functional React components with hooks if needed.
    2. Use Tailwind CSS for all styling.
    3. Ensure the design is modern, clean, and responsive.
    4. Provide only the code block for the component.
    5. Include necessary Lucide-React icons if they fit the design.
    """
    
    response = model.generate_content(full_prompt)
    return response.text

# Custom CSS for a professional "Builder" look
custom_css = """
footer {visibility: hidden}
.gradio-container {
    background-color: #f8fafc;
}
#header h1 {
    color: #0f172a;
    text-align: center;
    font-weight: 800;
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Default(primary_hue="slate")) as demo:
    with gr.Column(elem_id="header"):
        gr.Markdown("# ⚡ SaaS Prompt-to-UI")
        gr.Markdown("Build modern React + Tailwind components just by describing them.")
    
    with gr.Row():
        with gr.Column(scale=1):
            ui_prompt = gr.Textbox(
                label="Describe your UI Component", 
                placeholder="e.g., A modern SaaS landing page hero section with a gradient background and a primary CTA button.", 
                lines=5
            )
            submit_btn = gr.Button("Generate UI Code", variant="primary")
            gr.Markdown("### 💡 Try these:")
            gr.Examples(
                examples=[
                    ["A sleek dark-mode dashboard sidebar with navigation links and user profile at the bottom."],
                    ["A pricing table with three tiers: Basic, Pro, and Enterprise, highlighting the Pro plan."],
                    ["A glassmorphism contact form with a blurred background and neon borders."]
                ],
                inputs=ui_prompt
            )
        
        with gr.Column(scale=1):
            code_output = gr.Markdown(label="Generated React + Tailwind Code")

    submit_btn.click(fn=generate_ui, inputs=ui_prompt, outputs=code_output)

if __name__ == "__main__":
    demo.launch()
