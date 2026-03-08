import gradio as gr
import autopep8
import ast

# Function to check Python syntax
def check_syntax(code):
    try:
        ast.parse(code) # Code-il syntax error irukkannu check pannum
        return "✅ No Syntax Error"
    except SyntaxError as e:
        return f"❌ Syntax Error at line {e.lineno}: {e.msg}"

# Function to fix formatting errors
def fix_code(code):
    fixed_code = autopep8.fix_code(code) # autopep8 library-ai payanpaduththi code-ai format pannum
    return fixed_code

# Simple explanation generator
def explain_code(code):
    # Code-il ulla keywords-ai vaithu vilakkam tharum
    if "def" in code:
        return "This code defines a Python function."
    elif "for" in code:
        return "This code uses a for loop."
    elif "while" in code:
        return "This code uses a while loop."
    elif "if" in code:
        return "This code contains a conditional statement."
    elif "class" in code:
        return "This code defines a Python class."
    else:
        return "Python code detected."

# Main chatbot logic
def chatbot(user_input):
    # Python keywords irukkannu check pannum
    if any(keyword in user_input for keyword in ["def", "import", "class", "for", "while", "if"]):

        syntax_result = check_syntax(user_input)
        fixed_code = fix_code(user_input)
        explanation = explain_code(user_input)

        # Result formatting
        result = f"""
{syntax_result}

🔧 Fixed Code:
{fixed_code}

💡 Explanation:
{explanation}
"""
        return result

    else:
        return "👋 Hello! Paste Python code and I will detect errors and fix it."

# Gradio UI Setup
with gr.Blocks() as demo:

    gr.Markdown("# 🩺 Syntax Surgeon – AI Python Code Fixer")
    gr.Markdown("Paste Python code below and the system will detect syntax errors, fix formatting, and explain the code.")

    input_box = gr.Textbox(
        label="Paste Python Code",
        lines=10,
        placeholder="Example:\ndef greet(name)\n print('Hello',name)"
    )

    output_box = gr.Textbox(label="Result", lines=12)

    with gr.Row():
        fix_button = gr.Button("Fix Code")
        clear_button = gr.Button("Clear")

    # Button actions
    fix_button.click(chatbot, inputs=input_box, outputs=output_box)
    clear_button.click(lambda: "", None, output_box)

# Launch the app
if __name__ == "__main__":
    demo.launch()