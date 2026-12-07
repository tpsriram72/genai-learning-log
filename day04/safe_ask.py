import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()
model = os.getenv("CLAUDE_MODEL","claude-haiku-5-5")

question = input("Please ask a question:").strip()

MIN_CHARS = 5
MAX_CHARS = 500

if not question:
    print("Please type a question.")
elif len(question) < MIN_CHARS:
    print("Question too short. Please add more detail.")
elif len(question) > MAX_CHARS:
    print(f"Question too long {len(question)} characters. Max is 500.")
else:
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=[{"role":"user","content":question}]
    )

    for block in message.content:
        if block.type == "text":
            print(block.text)
    print(f"Output Tokens: {message.usage.output_tokens}, Input Tokens: {message.usage.input_tokens}")