# Day 3 Notes: Lists, Loops, Types of ML, Batch Prompts
**Date:** Fri, Dec 4, 2026  |  **Status:** Completed

---

## 1. Lists
```python
prompts = ["What is AI?", "What is ML?", "What is RAG?"]
prompts[0]          # first      prompts[-1]   # last
prompts[0:2]        # first two  len(prompts)  # count
prompts.append("x") # add at end
prompts.remove("What is ML?")   # remove by value
prompts[0] = "Define AI"        # change an item
"What is RAG?" in prompts       # True/False
sum([12500, 8000])              # built-in total
```
**Lists are MUTABLE** (methods change the list itself); strings are immutable.
- Correct: `prompts.append("new")`
- BUG: `prompts = prompts.append("new")` -> `append` returns `None`, so the whole list is lost.

**Order matters:** I printed the "last invoice" before appending, so it showed INV-003, not INV-004.

## 2. for loops
```python
for amount in amounts:            # use meaningful names, not i/j
    total += amount               # same as total = total + amount
print(total)                      # NOT indented = runs once, after the loop

for i in range(3): ...            # 0, 1, 2
```

### enumerate vs zip
| | `enumerate` | `zip` |
|---|---|---|
| Works on | ONE list | TWO+ lists |
| Gives | position number + item | matching items side by side |
| Analogy | numbering pages of one book | reading two books side by side |

```python
for num, invoice in enumerate(invoices, 1):    # MUST unpack into 2 variables
    print(f"{num}. {invoice}")

for invoice, amount in zip(invoices, amounts):
    print(f"{invoice}: Rs {amount:,}")          # :, adds thousand separators

for num, (invoice, amount) in enumerate(zip(invoices, amounts), 1): ...
```
- **My enumerate bug:** `for question in enumerate(questions)` made `question` a pair `(1, "What is...")`, so "1" was sent to Claude. Fix: `for num, question in enumerate(questions, 1)`.
- **zip gotcha:** different lengths -> stops at the shorter list SILENTLY. Use `zip(a, b, strict=True)` to raise an error.

---

## 3. Four types of machine learning
**Ask: "Where does the correct answer come from?"**

| Answer comes from | Type | Fruit story | Real examples | Clue words |
|---|---|---|---|---|
| Humans labelled it | **Supervised** | "This is an apple" | spam filter, loan default, X-ray diagnosis, Document AI extractor | labelled, predict, known outcome |
| No answer at all | **Unsupervised** | child sorts fruit into piles alone | customer segments, unusual transactions | no labels, find groups, clustering |
| Reward score per try | **Reinforcement** | sweet fruit = treat | game AI, robots, self-driving sim, RLHF | reward, penalty, trial and error |
| Hidden inside the data | **Self-supervised** | guess the covered word | LLM pre-training (predict next token) | predict missing/next word, raw text |

- Supervised outputs: **classification** (category) or **regression** (number).
- Unsupervised tasks: **clustering**, anomaly detection; a human then interprets the groups.
- **Why LLMs need no human labels for pre-training:** the next word in the text IS the label (self-supervised).
- **How Claude was built:** self-supervised pre-training -> supervised fine-tuning (human example answers) -> reinforcement learning from human feedback (RLHF).

---

## 4. Batch prompts (day03/batch_ask.py)
```python
def ask_claude(question):
    return client.messages.create(
        model=MODEL, max_tokens=1000,
        messages=[{"role": "user", "content": f"{question} Answer in 2 sentences."}],  # template once
    )

total_input = total_output = 0
for num, question in enumerate(questions, 1):
    response = ask_claude(question)
    print(f"\n{num}. {question}")
    for block in response.content:
        if block.type == "text":
            print(block.text)
    total_input += response.usage.input_tokens      # once per CALL (not per block!)
    total_output += response.usage.output_tokens
print(f"\nTotal: {total_input} in, {total_output} out across {len(questions)} calls")
```
**Lessons:**
- Token counting inside `if block.type == "text"` = silent bug (counts per text block). Tokens are billed **once per API call**.
- Don't repeat prompt text in every list item: put it in ONE place (start of **prompt templates**).
- Moving text into the template didn't change tokens (91) because the same text was sent.
- Batch loops are the core of **batch jobs and evals**.

---

## 5. Interview answer to remember
**Q: Telecom churn: where do supervised, unsupervised and GenAI fit?**
> "I'd use all three, each for a different job. Supervised learning is the core: I'd train a model on past customers labelled left or stayed, using bill, usage, complaints and contract age, so it PREDICTS which current customers are likely to leave next month. Unsupervised learning would cluster the customers who left, to reveal groups like 'high bills plus network drops in rural areas', so each group gets a targeted fix. GenAI handles the text: it summarizes and tags complaints and call notes by reason, which also feeds the supervised model, and drafts personalised retention offers for high-risk customers. The supervised model stays the core engine, because churn runs on structured data where classic ML is cheaper, faster and more explainable."

**Pattern:** give each tool a clear JOB, show how they CONNECT, say which is the CORE and why. Answer every part.

Score: 5/10 (up from 4). Fix: know what job each tool does, not just its definition.

---

## 6. Weak areas
1. Learning types: needed a second explanation (fixed; retest Sunday)
2. Interview: supervised = PREDICT the future (not separate known data); GenAI's job = text
3. Inside vs outside a loop / if (token counting bug)
4. Unpacking `enumerate` into two variables

## Next: Day 4 (Sat Dec 5)
if/else, comparisons, booleans | Training, validation, test and inference; overfitting | Validate empty/too-long input before calling the API
