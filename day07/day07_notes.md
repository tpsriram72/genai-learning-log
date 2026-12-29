# Day 7 Notes: while loops, Multi-turn Chat, Project 1 v1
**Dates:** Dec 26-28, 2026 (plan Day 7; 20 days behind)  |  **Status:** Completed

---

## 1. Warm-up lessons
- `range(3)` -> 0, 1, 2 (runs n times, stops BEFORE n). Off-by-one error!
- `print(a, b)` separates with a SPACE, so `print("Echo: ", text)` gives TWO spaces.

## 2. for vs while
| Loop | Use when | Example |
|---|---|---|
| `for` | you know WHAT you loop over | each of 100 invoices |
| `while` | repeat UNTIL a condition changes (unknown count) | chat until "quit"; retry an API call |

```python
count = 1
while count <= 3:        # check condition -> run body -> change something -> repeat
    print("Attempt", count)
    count += 1           # FORGET THIS = infinite loop (stop with Ctrl+C)
```

### break vs continue
- `break` = leave the loop completely
- `continue` = skip the rest of THIS round, go back to the top (only useful if code follows it)

### `while True` + `break` = chat loops and menus
```python
while True:
    text = input("You: ").strip()
    if text.lower() == "quit":      # .lower() -> QUIT / Quit / quit all work
        print("Goodbye")
        break
    if not text:
        continue
    print("Echo:", text)
```
`==` is an EXACT match: "ok quit" is NOT treated as quit (correct).

### Retry with a limit (= API retry pattern)
```python
MAX_ATTEMPTS = 3
attempts = 0                          # start at 0 ...
while attempts < MAX_ATTEMPTS:        # ... use <  (0,1,2 = 3 attempts)
    q = input("Ask: ").strip()
    if not q:
        print("Empty input, try again.")
        attempts += 1
    elif len(q) < 5:
        print("Too short, try again.")
        attempts += 1
    else:
        print(f"Accepted: {q}")
        break
if attempts == MAX_ATTEMPTS:          # loop ended by running out, not by break
    print("Too many attempts. Exiting.")
```
| Start | Condition | Final check |
|---|---|---|
| `attempts = 0` (recommended) | `< MAX` | `== MAX` |
| `attempts = 1` | `<= MAX` | `> MAX` |

**Lesson:** when you change ONE part (the start value), update EVERYTHING that depends on it. My `start=1` + `== MAX` version: 3 failures printed nothing; success on the 3rd try printed "Too many attempts". Run the tests to catch this!

---

## 3. How multi-turn chat works
```
user types -> append {"role":"user"} -> send WHOLE history (API is STATELESS)
-> model replies -> append {"role":"assistant"} -> repeat
```
**Anthropic `messages` rules:**
1. Only `user` / `assistant` roles (system prompt = `system=` parameter, sent with EVERY call)
2. FIRST message must be `user`
3. Roles must ALTERNATE (else `400` error)
4. Model answers the LAST user message using everything before it

### History grows forever -> 3 strategies
| Strategy | How | Trade-off |
|---|---|---|
| Sliding window | send only last N messages (`messages[-9:]`) | simple, caps cost; FORGETS early facts and can reason wrongly about them |
| Summarization | LLM summarizes old turns into one message | keeps context; extra LLM call, may lose details |
| Key facts | store name/IDs separately, add to every call | most reliable; more code |
Production: system prompt + summary of older turns + key facts + last few turns verbatim.

**Odd MAX_HISTORY (9):** trim right after appending the user message -> list length is odd -> last 9 always start with `user`.

---

## 4. Project 1 v1: terminal chatbot (day07/chatbot.py)
Features: system prompt, memory, sliding window (keeps full history locally, SENDS last 9), input validation, quit summary, stop_reason warning, per-turn + total token tracking.

```python
def ask_claude(history):
    response = client.messages.create(model=MODEL, max_tokens=MAX_TOKENS,
                                      system=SYSTEM_PROMPT, messages=history)
    return response          # return the WHOLE response (not just .content): need usage + stop_reason
```
**Bugs I fixed:** `max_tokens=MAX_HISTORY` (9!) instead of MAX_TOKENS; function with no `return` -> None; returned only `.content` (lost usage/stop_reason); `stop_reason` check AFTER the loop -> NameError when quitting first (variable exists only if the code that creates it ran).

### My test results
| Turn | Input tokens |
|---|---|
| 1 | 55 |
| 2 | 113 |
| 3 | 232 |
| 4 | 350 |
| 5 | 468 |
| 6 | 499 (window started trimming; would be ~590 without it) |

**"What's my name?" failure:** my name was in message 0 (trimmed). The window still contained Claude saying "Thanks, Pavan", so Claude saw itself using a name I never gave, and wrongly apologised: "you didn't tell me... I shouldn't have assumed." Sliding windows don't just forget; they cause WRONG REASONING about the missing history. Fix: pin key facts / summarize (Day 8).

---

## 5. Interview answer to remember
**Q: Long conversations are expensive and the bot forgets early details. How do you handle history?**
> "The API is stateless, so the whole history is resent each turn and cost grows with every message. In my own chatbot, input tokens grew from 55 to 468 in five turns. I added a sliding window that sends only the last 9 messages, which capped input at about 500 tokens. But when I asked 'What's my name?', the name had been trimmed, and the bot not only forgot it but wrongly apologised for assuming it. So in production I'd combine the last few turns verbatim, a running summary of older turns, which costs an extra LLM call but keeps context, and key facts like the name or invoice ID stored separately and added to every call. I'd also track tokens per turn to confirm cost stays flat."
Score: 6/10. Fix: use MY measurements + the failure I saw + name trade-offs.

## 5b. NLP basics (plan's Day 7 concept)
**NLP** = computers working with human language (reading, understanding, producing).

| Task | What it does | Invoice/tender example |
|---|---|---|
| Text classification | puts text into a category | complaint / query / payment confirmation |
| Sentiment analysis | classifies tone | is this vendor feedback angry? |
| **NER (named entity recognition)** | finds and labels specific things | vendor, date, amount, GSTIN, PAN, CIN |
| Summarization | shortens, keeping key points | 40-page tender -> 1-page eligibility summary |
| Question answering | answers from a given text | "What is the bid security amount?" |
| Translation | between languages | Telugu notice -> English |

**My daily work = NER / entity extraction** (CIN, PoA dates, bidder names). Use that term in interviews.

### Three generations (same task: find the invoice date)
| Generation | How | Strength | Weakness |
|---|---|---|---|
| Rule-based (regex) | find "Invoice Date:" + text after | fast, free, predictable | breaks on new formats |
| Classic ML / DL (trained NER) | trained on labelled docs | handles variety | needs labelled data; one task only |
| LLM | prompt "extract the invoice date as YYYY-MM-DD" | many tasks, no training, context | cost, latency, can hallucinate |

**Real systems mix all three** (my tender pipeline): rules for PAN/GSTIN format checks; Document AI (deep learning) for OCR/layout; LLM for judging whether a PoA authorises the signatory.

**Rule of thumb:** fixed exact pattern -> rules | high-volume single task with labels -> classic ML | varied formats, reasoning, many tasks -> LLM.
Always give the WHY: e.g. GSTIN 15-char check = regex: free, instant, 100% predictable; an LLM is slower, costs money, may still err.

## 6. Weak areas
1. Off-by-one (`range(n)`, `<` vs `<=`)
2. Update everything that depends on a change; RUN the tests
3. Recall of today's own bugs (NameError cause, why history must start with user)
4. Use my own numbers in interview answers

## Next: Day 8
try/except (exceptions), API errors 4xx/5xx/429 | Streaming | Project 1: error handling + streaming
