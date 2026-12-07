"""Day 2: ASK LLM."""
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
model = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")
client = Anthropic()

prompt = input("Ask a question: ").strip()

if prompt == "":
    print("Please ask a question")
else:
    message = client.messages.create(
        model=model,
        max_tokens=500,
        messages=[{"role":"user","content": prompt}]
        )
    for block in message.content:
        if block.type == "text":
            print(block.text)
    print(message.usage.input_tokens)
    print(message.usage.output_tokens)