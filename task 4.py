import gradio as gr

# Function to count characters
def text_analyzer(text):
    num_chars = len(text)
    num_words = len(text.split())
    num_lines = len(text.splitlines())
    return f"Characters: {num_chars}\nWords: {num_words}\nLines: {num_lines}"

# Gradio interface
iface = gr.Interface(
    fn=text_analyzer,
    inputs=gr.Textbox(lines=5, placeholder="Enter your text here..."),
    outputs="text",
    title="Text Analyzer - Character Count",
    description="Enter text to analyze the number of characters, words, and lines."
)

iface.launch()