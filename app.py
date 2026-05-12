import gradio as gr
import os
from openai import OpenAI
from utils import build_prompt, parse_receipt_text

SYSTEM_PROMPT_DEFAULT = """You are a witty, helpful expense-splitting assistant for roommates and travel groups. Given a description of shared expenses (or a receipt transcript), your job is to:
1. Parse the expenses and identify who paid and who was involved.
2. Calculate each person's fair share.
3. Output a clear breakdown of who owes whom and how much.
4. Suggest a one-tap Venmo settlement message.
Keep it light, practical, and slightly cheeky — no spreadsheets needed."""

def generate_split(user_input, system_prompt, temperature):
    """
    Core generation function. Reads API key from env at call time.
    Returns formatted result or error string.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "⚠️ **API key not set.**\n\n"
            "To use this app, add your OpenAI API key as a Secret in this Space's settings:\n"
            "`OPENAI_API_KEY` — a valid OpenAI API key with access to gpt-4o-mini.\n\n"
            "Once set, refresh and try again."
        )

    if not user_input.strip():
        return "Please describe your shared expenses or paste a receipt transcript."

    try:
        client = OpenAI(api_key=api_key)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=temperature,
            max_tokens=800,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ **Inference error:** {str(e)}"

# ---- Example data based on real-world use cases ----

examples = [
    [
        "I paid $120 for the group dinner at Olive Garden. Alex, Jamie, and Sam were there. Alex paid $30 for drinks earlier. Who owes what?",
        SYSTEM_PROMPT_DEFAULT,
        0.7
    ],
    [
        "Receipt: Trader Joe's - $84.50. Items: milk $4.50, eggs $3.00, bread $2.50, chicken $12.00, pasta $2.00, sauce $3.50, veggies $15.00, snacks $18.00, beer $24.00. Paid by me (Maya). Roommates: Jordan, Taylor, Casey. Jordan wasn't there for the beer — he's vegan and doesn't drink. Split fairly.",
        SYSTEM_PROMPT_DEFAULT,
        0.7
    ],
    [
        "Spring break road trip — 5 people, 7 days. Gas total: $340 (I paid). Airbnb: $1,200 (Sarah paid). Groceries: $420 (paid by Mike and I — Mike $200, me $220). Restaurants: $560 (various, need to tally). Who owes whom?",
        SYSTEM_PROMPT_DEFAULT,
        0.8
    ]
]

# ---- Build the UI ----

with gr.Blocks(title="ReceiptSplit — AI Expense Splitter", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """# 🧾 ReceiptSplit
        **AI-powered expense splitting for roommates and travel groups.**
        Describe your shared costs — or paste a receipt transcript — and get an instant breakdown of who owes whom, plus a Venmo-ready settlement message. No more spreadsheets or awkward "who paid for groceries?" texts.
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            user_input = gr.Textbox(
                label="Describe your expenses / paste receipt",
                placeholder="e.g. I paid $120 for the group dinner. Alex, Jamie, and Sam were there...",
                lines=6,
            )

            with gr.Accordion("⚙️ Advanced settings", open=False):
                system_prompt = gr.Textbox(
                    label="System prompt (edit personality/tone)",
                    value=SYSTEM_PROMPT_DEFAULT,
                    lines=4,
                )
                temperature = gr.Slider(
                    minimum=0.0, maximum=1.5, value=0.7, step=0.05,
                    label="Temperature (creativity)"
                )

            generate_btn = gr.Button("🧮 Split it!", variant="primary", size="lg")

        with gr.Column(scale=1):
            output = gr.Markdown(
                label="Settlement breakdown",
                value="Your expense breakdown will appear here."
            )

    gr.Examples(
        examples=examples,
        inputs=[user_input, system_prompt, temperature],
        outputs=output,
        fn=generate_split,
        cache_examples=False,
        label="📋 Try these examples"
    )

    generate_btn.click(
        fn=generate_split,
        inputs=[user_input, system_prompt, temperature],
        outputs=output,
    )

    # Also trigger on Enter key
    user_input.submit(
        fn=generate_split,
        inputs=[user_input, system_prompt, temperature],
        outputs=output,
    )

if __name__ == "__main__":
    demo.launch()
