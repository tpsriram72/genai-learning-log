# Part A
attempts = 0
MAX_ATTEMPTS = 3
while attempts < MAX_ATTEMPTS:
    user_question = input("please ask a question:").strip()
    if user_question == "":
        print("Empty input, try again.")
        attempts += 1
    elif len(user_question) < 5:
        print("Too short, try again.")
        attempts += 1
    else:
        print(f"Accepted: {user_question}")
        break

if attempts == MAX_ATTEMPTS:          
    print("Too many attempts. Exiting.")

# Part B
while True:
    text = input("You: ").strip()
    if text.lower() == "quit":
        print("Goodbye")
        break
    if text == "":
        continue
    print("Echo:",text)