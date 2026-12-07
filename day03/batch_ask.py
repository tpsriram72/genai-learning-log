import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()
model = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")

questions = ["What is supervised learning?", "What is unsupervised learning?", "Difference between supervised and unsupervised learning?"]

def llm(question):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=[{"role":"user","content":f"{question} Answer in 2 sentences."}]
    )
    return message

total_input = 0
total_output = 0

for num, question in enumerate(questions,1):
    response = llm(question)
    print(f"\n{num}. {question}")
    for block in response.content:
        if block.type == "text":
            print(block.text)
    total_input += response.usage.input_tokens
    total_output += response.usage.output_tokens

print(f"\nTotal: {total_input} input tokens, {total_output} output tokens across {len(questions)} calls")