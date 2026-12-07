import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()
model = os.getenv("CLAUDE_MODEL","claude-haiku-5-5")

questions = [
    "How do I reset my password?",
    "   ",
    "hi",
    "What is the refund policy for damaged items?",
    "Can I change my delivery address after ordering?",
]

total_input_tokens = total_output_tokens = Answered = skipped = 0

for index, question in enumerate(questions, 1):
    if question.strip() == "":
        print(f"{index}. Skipped: empty")
        skipped += 1
    elif len(question.strip()) < 5:
        print(f"{index}. Skipped: too short")
        skipped += 1
    else:
        message = client.messages.create(
            model=model,
            max_tokens=1000,
            messages=[{"role":"user","content":question+" Answer in 1 sentence."}]
        )
        for block in message.content:
            if block.type == "text":
                print(f"{index} | {question} | {block.text}")
        total_input_tokens += message.usage.input_tokens
        total_output_tokens += message.usage.output_tokens
        Answered += 1

print(f"Answered: {Answered} | Skipped: {skipped} | Tokens: {total_input_tokens} in, {total_output_tokens} out")