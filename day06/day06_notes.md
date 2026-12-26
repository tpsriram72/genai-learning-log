# Day 6 Notes: Dictionaries, Ground Truth, Chat Memory
**Date:** Sat, Dec 26, 2026 (plan Day 6; 19 days behind)  |  **Status:** Completed

---

## 0. Revision (Dec 25): things to remember
- **Overfitting** = memorised (train high, test low). **Underfitting** = too simple (both low). *Over* = learned too much; *under* = too little.
- **Too BIG** -> context window -> chunk + send relevant chunks. **Too OLD** -> knowledge cutoff -> fresh data (RAG/search).
- Validation set = for CHOOSING settings; test set = ONE honest final score.
- Python says `None`, not `null`.
- Always answer: **what it means + what I'd do**.

---

## 1. Dictionaries (key -> value)
```python
employee = {"name": "pavan", "role": "GenAI Engineer", "years": 6, "remote": True}

employee["name"]                         # read (KeyError if missing)
employee["years"] = 7                    # change
employee["skills"] = ["Uipath", "Python", "RAG"]   # add (value can be a list)
"remote" in employee                     # True: does the KEY exist?
len(employee)                            # number of keys
employee.get("manager")                  # None, no crash
employee.get("manager", "No manager assigned")     # custom default
```
**When to use which:**
- `d["key"]` when the key MUST exist (a crash signals a real problem)
- `d.get("key", default)` when it MIGHT be missing (common with LLM JSON output)
- Pick a default of the RIGHT TYPE: `len(employee.get("skills", []))`, NOT `len(employee.get("skills"))` (-> `len(None)` TypeError)

**f-string quotes:** use single quotes for keys inside: `f"{employee['name']}"`. Double quotes inside double quotes only work in Python 3.12+.

### Looping
```python
for key, value in employee.items():      # key + value pairs
    print(f"{key}: {value}")

invoices = [{"vendor": "Acme", "amount": 12500}, {"vendor": "Zen Ltd", "amount": 45000}]
for inv in invoices:                     # list = rows, each dict = one row
    print(inv["vendor"], inv.get("po_number", "Missing PO"))
    inv["paid"] = False                  # modify each dict in the loop

total = sum(inv["amount"] for inv in invoices)     # shortcut
```
A list of dictionaries = JSON from LLMs, API responses, eval test cases, CSV rows.

---

## 2. Datasets, annotation, ground truth
| Term | Meaning | Example |
|---|---|---|
| Dataset | collection of examples to learn from / test on | 500 tender documents |
| Annotation (labelling) | humans marking the correct answer on each example | boxing the PAN number field for a Document AI extractor |
| Ground truth | the VERIFIED correct answer, the answer key (exists BEFORE training) | the real PAN number, checked by a person |
| Prediction | the model's output AFTER training | compared against ground truth = accuracy |

Flow: raw data -> annotation -> ground truth -> train/test -> predictions compared with ground truth.

**Why quality matters ("garbage in, garbage out"):**
- Inconsistent labels (invoice date vs due date) -> model learns confusion -> more mistakes on new data.
- Wrong ground truth in the TEST set -> the accuracy score LIES (correct answers marked wrong, wrong ones marked right). Like a teacher with a wrong answer key.

**Protecting quality:** clear labelling guidelines with examples; two people label the same sample and measure agreement (low agreement = unclear guidelines -> rewrite rules, expert resolves disagreements, retrain annotators, re-check); review a sample before training.

**GenAI link:** golden sets (verified correct answers for evaluating prompts/RAG) ARE ground truth, built by annotation.

---

## 3. System prompts and the 400 error
```
400 - messages.0: use the top-level 'system' parameter for the initial system prompt
```
- `messages` list accepts ONLY `"user"` and `"assistant"` roles in Anthropic's API.
- System prompt = separate `system=` parameter (OpenAI puts it inside messages; providers differ -> Week 4 multi-provider wrapper).
```python
message = client.messages.create(
    model=MODEL,
    max_tokens=200,
    system="You are a helpful assistant.",
    messages=[{"role": "user", "content": "hello"}],
)
```
**HTTP status codes:** 400 = my request is wrong; 401 = bad key; 404 = wrong model name; 429 = rate limit.

---

## 4. Chat memory (day06/chat_memory.py)
**LLM APIs are STATELESS.** Separate calls -> "I don't know your name."
**Memory = resend the whole conversation every call** as a list of dicts:
```python
messages = [{"role": "user", "content": "My name is Pavan and I work on tender automation."}]

response = chat(messages)
reply_text = "".join(b.text for b in response.content if b.type == "text")   # safe: no NameError
if response.stop_reason == "max_tokens":
    print("Warning: reply was cut off")      # don't save broken replies into history!
messages.append({"role": "assistant", "content": reply_text})
messages.append({"role": "user", "content": "What is my name and what do I work on?"})
response = chat(messages)                      # -> "Your name is Pavan..."
```
**Lesson from my run:** `max_tokens=100` cut a reply mid-sentence, I appended it, and Claude noticed "my previous reply was cut off". Truncated replies POLLUTE the history -> check `stop_reason` first.

**Tokens grow every turn** (whole history resent): cost rises; long chats hit the context window. Fixes: keep last N messages, summarize older turns, prompt caching.

---

## 5. Interview answer to remember
**Q: What is ground truth, and why does annotation quality matter?**
> "Ground truth is the verified correct answer for each example: the answer key a model learns from and is scored against. Annotation quality matters because the model can only be as good as its labels. If half the annotators mark the due date as the invoice date, the model learns that confusion, and if the test set has wrong labels, the accuracy score itself becomes unreliable. We agreed on labelling rules with examples before starting, and I'd add a check where two people label the same sample and we measure agreement. In my tender work, the same idea applies to building a golden set of PoA validations, where experts mark the correct verdict for each check."
(Only claim the parts that are true for me.)

Score: 7/10, best so far.

## 6. Weak areas
1. Precise answers: name the error (KeyError), say HOW quality drops, say the parameter (`system=`)
2. Code habits: default model typo (`claude-haiku-5-6` -> `5-5`), VS Code still using day01 venv, single quotes in f-strings, match the requested format (`12,500`)
3. Concepts blur after breaks: overfitting vs underfitting; context window vs knowledge cutoff

## Next: Day 7
for/while loops, range | Multi-turn chat loop with history (P1 starts) | Claude course M1: Multi-turn conversations
