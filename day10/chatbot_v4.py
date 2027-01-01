import os
import anthropic
from dotenv import load_dotenv
from datetime import datetime
import json

load_dotenv()
HISTORY_FILE = "chat_history.json"

LOG_FILE = "chat_log.txt"
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 500
MAX_CHARS = 500
MAX_HISTORY = 9
MIN_CHARS = 3
SYSTEM_PROMPT = """You are an assistant for an invoice processing team in India.
Help with questions about invoices, GST, purchase orders and payment checks.
Rules:
- Answer clearly in under 4 sentences.
- If a question needs document details you don't have, ask the user for them.
- If you are not sure, say so. Never invent invoice numbers, amounts or IRNs.
- Politely decline questions unrelated to invoice processing."""
client = anthropic.Anthropic()

def get_timestamp():
    """Log session start Time"""
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M")


def validate_input(text):
    """Return (is_valid, message) for a user's chat input."""
    text = text.strip()
    if text == "":
        return False, "Please type a question."
    if len(text) > MAX_CHARS:
        return (
            False,
            f"Your message is too long ({len(text)} characters). The limit is {MAX_CHARS}.",
        )
    if len(text) < MIN_CHARS:
        return (
            False,
            f"Warning: your question character length: {len(text)} which is not reaching minimum characters {MIN_CHARS}",
        )
    if not any(ch.isalpha() for ch in text):
        return False, "Please include some words in your question."
    return True, "OK"


def ask_claude(messages):
    """Send the conversation history to Claude and return the full response."""
    claude_response = client.messages.create(
        model=MODEL, max_tokens=MAX_TOKENS, system=SYSTEM_PROMPT, messages=messages
    )
    return claude_response


def extract_text(response):
    """Return all text blocks from a Claude response joined as one string."""
    return "\n".join(block.text for block in response.content if block.type == "text")

def save_turn(user_text, reply):
    """Append one user message and Claude's reply to the log file."""
    with open(file=LOG_FILE, mode="a", encoding="utf-8") as file:
        file.write(f"You: {user_text}\n")
        file.write(f"Bot: {reply}\n")
        
def start_session_log():
    """Write a session header to the log file."""
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"=== Session Started {get_timestamp()} ===\n")
        
def show_previous_chat():
    if not os.path.exists(LOG_FILE):
        print("No Previous Conversation")
        return
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    print("--- Last conversation ---")
    for line in lines[-6:]:
        print(line.strip())

def save_history(messages):
    """Save the full messages list to the JSON history file."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages,file, indent=2, ensure_ascii=False)
        
def load_history():
    """Return the saved messages list, or an empty list if there is no history file."""
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
        
        

def main():
    """Run the Interactive Chat Loop"""
    turns = 0
    total_input = 0
    total_output = 0
    messages = load_history()
    print(f"Loaded {len(messages)} previous messages.")
    show_previous_chat()

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print(
                f"Goodbye! Turns: {turns} | Total tokens: {total_input} in, {total_output} out"
            )
            break
        is_valid, validation_status = validate_input(user_input)
        if not is_valid:
            print(validation_status)
            continue
        messages.append({"role": "user", "content": user_input})
        response = ask_claude(messages[-MAX_HISTORY:])
        if response.stop_reason == "max_tokens":
            print("⚠️ Reply was cut off (hit MAX_TOKENS).")
        reply = extract_text(response)
        print(reply)
        messages.append({"role": "assistant", "content": reply})
        if turns == 0:
            start_session_log()
        save_turn(user_input, reply)
        save_history(messages)
        turns += 1
        total_input += response.usage.input_tokens
        total_output += response.usage.output_tokens



if __name__ == "__main__":
    main()