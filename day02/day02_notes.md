# Day 2 Notes: Strings, AI vs ML vs DL vs GenAI, Interactive Claude App
**Date:** Thu, Dec 3, 2026  |  **Status:** Completed

---

## 0. Project setup change
One venv + one `.env` + one `.gitignore` at the **PLAN 2027 root** (this becomes the GitHub repo on Sunday).
`load_dotenv()` looks for `.env` in the script's folder, then each parent folder, so `day02` scripts find the root `.env`.

**Every new terminal:** `cd` to the project root, then `.venv\Scripts\Activate.ps1`. The venv is created only ONCE.

---

## 1. Strings

### Indexing and slicing
```python
code = "INV-2026"      # positions 0..7
code[0]     # 'I'     first
code[-1]    # '6'     last
code[0:3]   # 'INV'   start included, end EXCLUDED
code[4:]    # '2026'  to the end
code[-4:]   # '2026'  last 4
```

### Most-used methods
| Method | Result |
|---|---|
| `s.strip()` | remove spaces at both ends |
| `s.lower()` / `s.upper()` | change case |
| `s.replace("Rs", "INR")` | replace text |
| `"a,b,c".split(",")` | `['a','b','c']` (string to list) |
| `s.split()` | split on any whitespace |
| `s.split(":", 1)` | split only at the FIRST colon (for values like `Time: 10:30`) |
| `" \| ".join(list)` | list to string |
| `s.startswith("He")` | True/False |
| `"Acme" in s` | True/False |
| `len(s)` | length (spaces count) |

**Strings are immutable:** methods return a NEW string. `text.strip()` alone does nothing; use `text = text.strip()`.

### Lessons from my exercise
- `print(parts)` is not the same as `print(len(parts))`: answer what the task asks.
- After `split("|")`, each part still has spaces, so `.strip()` each part.
- **Hardcoded positions are fragile:** `text[8:21]` breaks silently when the data changes. Prefer splitting by structure:
```python
parts = text.split("|")
vendor = parts[1].split(":")[1].strip()                    # 'Acme Pvt Ltd'
invoice_no = parts[0].strip().split()[1]                   # 'INV-2026-0042'
```
- Use clear names: `parts`, not `splitted`.

---

## 2. AI vs ML vs Deep Learning vs GenAI
Circles inside circles: **AI > ML > Deep Learning > GenAI**

| Term | Meaning | Invoice example |
|---|---|---|
| **AI** | Machines acting intelligently, by ANY method incl. hand-written rules | "Find the word Total, take the number after it" (RPA style) |
| **ML** | LEARNS patterns from labelled data instead of rules | Learns from 5,000 labelled invoices where the total usually is; humans still pick the clues (feature engineering) |
| **Deep learning** | ML with many-layer neural networks; learns the clues itself | Reads invoice images (OCR, Document AI extractors); one fixed task |
| **GenAI** | Deep learning that CREATES new content; many tasks via prompts | Claude extracts JSON + writes a summary from one prompt |

**Shifts:** rules -> learning from data -> learning the features too -> generating content.

### The rule-vs-ML test (I got this wrong 3 times; remember it!)
**"Who decided it: a human, or the model learning from data?"**
- Human wrote the threshold/rule (e.g. "flag transfers above 5 lakh", "reject < 3 years experience") = **RULE-BASED**, NOT ML
- Model worked it out from past examples (spam filter, Netflix recommendations, Document AI extractor trained on labelled docs) = **ML**

Analogy: Cook A follows a recipe card (rule). Cook B tasted 1,000 dishes and learned the right salt (ML).

### Deep learning vs GenAI (interview answer)
> "A deep learning model is trained for one fixed task and can only produce what it was trained to output. A GenAI model is pre-trained on huge general data, so it can extract any field, summarize or write an email from the same invoice just by changing the prompt, without retraining."

Key words: **one task vs many tasks; retraining vs re-prompting.**

### When classic ML beats GenAI
Structured/tabular data at scale (churn, fraud scores, credit risk, forecasting): cheaper, faster, more accurate, easier to explain to regulators.
- Tables of numbers -> **classic ML**
- Text, documents, conversation, content creation -> **GenAI**

---

## 3. Interactive Claude app (day02/ask_claude.py)
```python
prompt = input("Please type a question: ").strip()   # clean BEFORE checking

if prompt == "":
    print("Please type a question.")                  # no wasted API call
else:
    message = client.messages.create(
        model=MODEL, max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    for block in message.content:                     # find text by TYPE, not position
        if block.type == "text":
            print(block.text)
    print(f"Tokens: {message.usage.input_tokens} in, {message.usage.output_tokens} out")
```

### Bugs I hit
| Bug | Cause | Fix |
|---|---|---|
| `NameError` when pressing Enter | `print(message...)` was outside `else`, but `message` only exists if the API call ran | Indent the prints inside `else` |
| Spaces-only input sent to API | Checked `== ""` before stripping | `input(...).strip()` first |
| Printed `TextBlock(...)` object | Printed the block, not `.text` | `block.text` |
| `message.content[1]` | Response had >1 block (e.g. thinking + text); positions can change | Loop and check `block.type == "text"` |
| `<generator object ...>` printed | Missing `[ ]` | `[block.type for block in message.content]` |

**Habit:** always paste/check the OUTPUT, not just the code.

**Knowledge cutoff:** LLMs answer current-events questions from training data, which may be outdated. Fix with fresh data in the prompt (RAG) or a search tool.

---

## 4. Interview answer to remember
**Q: Explain AI, ML, DL and GenAI to a CFO; which one for duplicate invoice payments?**
> "AI is the umbrella term: any system that acts intelligently, even with simple rules. Machine learning is AI that learns patterns from past data instead of following hand-written rules. Deep learning is a powerful type of ML that handles images and text, like reading scanned invoices. Generative AI is deep learning that creates new content, like summaries or extracted data, just from instructions.
> For duplicate payments, I'd start with rules plus classic ML: rules catch exact duplicates, ML catches near-duplicates like the same vendor and amount with a slightly different invoice number. GenAI helps alongside it, reading messy invoices and explaining flagged cases, but it's not the core engine, because it's slower and costlier for millions of payment records."

Structure: define all 4 in order, one business example each, **clear recommendation**, why NOT GenAI.
**Always answer EVERY part of the question.**

---

## 5. Weak areas
1. Rule-based vs ML (fixed with the "who decided it?" test; retest Sunday)
2. Interview answers: answer all parts, use business language (scored 4/10)
3. Paste output, not just code
4. Syntax details: `[ ]` in list comprehensions, indentation inside if/else

## Next: Day 3 (Fri Dec 4)
Lists, indexing, append, intro to loops | Supervised, unsupervised, reinforcement, self-supervised learning | Send 3 prompts from a list in a loop | Claude course M1: Making a request
