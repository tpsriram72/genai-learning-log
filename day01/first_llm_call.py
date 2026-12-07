"""Day 1: your first LLM call from Python (Anthropic Claude)."""
import os

import anthropic
from dotenv import load_dotenv

load_dotenv()  # copies ANTHROPIC_API_KEY and CLAUDE_MODEL from .env into the environment

MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")  # Haiku: fastest, cheapest model

client = anthropic.Anthropic()  # finds ANTHROPIC_API_KEY in the environment by itself

prompt = "What is the capital of France? Reply with one word."

for i in range(3):
    message = client.messages.create(
    model=MODEL,
    max_tokens=200,
    messages=[{"role": "user", "content": prompt}],
    )
    print(i + 1, message.content[0].text)


print(message.content[0].text)
print("Input tokens:", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)
print("Stop reason:", message.stop_reason)
