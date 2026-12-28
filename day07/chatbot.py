import os
import anthropic
from dotenv import load_dotenv

load_dotenv()
turns = 0
total_input = 0
total_output = 0
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 500
MAX_CHARS = 500
MAX_HISTORY = 9
SYSTEM_PROMPT = "You are a helpful assistant for an invoice processing team. Answer clearly in under 4 sentences."
client = anthropic.Anthropic()
messages = []

def ask_claude(messages):
    request = client.messages.create(
        model= MODEL,
        max_tokens= MAX_TOKENS,
        system= SYSTEM_PROMPT,
        messages= messages
    )
    return request

while True:
    user_input = input("You: ").strip()
    if user_input == "":
            continue
    if user_input.lower() == "quit":
        print(f"Goodbye! Turns: {turns} | Total tokens: {total_input} in, {total_output} out")
        break
    if len(user_input) > MAX_CHARS:
        print(f"Warning: your question character length: {len(user_input)} which reaches the limit of {MAX_CHARS}")
        continue


    
    messages.append({"role": "user", "content": user_input})
    response = ask_claude(messages[-MAX_HISTORY:])
    ai_response = "\n".join(block.text for block in response.content if block.type == "text")
    if response.stop_reason == "max_tokens":
        print("⚠️ Reply was cut off (hit MAX_TOKENS).")
    print(ai_response)
    turns += 1
    total_input += response.usage.input_tokens
    total_output += response.usage.output_tokens
    print(f"[Tokens this turn: {response.usage.input_tokens} in, {response.usage.output_tokens} out]")
    messages.append({"role": "assistant", "content": ai_response})

