import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
model = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")


message = client.messages.create(
    model=model,
    max_tokens=10,
    messages=[
        {"role":"user", "content":"My name is Pavan and I work on tender automation."}
    ]
)

for block in message.content:
    if block.type == "text":
        print(block.text)

message = client.messages.create(
    model=model,
    max_tokens=100,
    messages=[
        {"role":"user", "content":"What is my name and what do I work on?"}
    ]
)

for block in message.content:
    if block.type == "text":
        print(block.text)


## PART B
message_input = [{"role": "user", "content": "My name is Pavan and I work on tender automation."}]

def chat(message_input):
    message = client.messages.create(
        model=model,
        max_tokens=100,
        messages= message_input
        )
    return message

response = chat(message_input)

for block in response.content:
    if block.type == "text":
        reply_text = block.text

message_input.append({"role": "assistant", "content": reply_text})
message_input.append({"role": "user", "content": "What is my name and what do I work on?"})

response = chat(message_input)

for block in response.content:
    if block.type == "text":
        reply_text = block.text

print(reply_text)
print(len(message_input))