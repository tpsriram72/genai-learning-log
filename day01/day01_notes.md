# Day 1 Notes: Setup, First LLM Call, Tokens & Temperature
**Date:** Wed, Dec 2, 2026  |  **Status:** Completed

---

## 1. Python setup

| Command | What it does |
|---|---|
| `python --version` | Check Python is installed (mine: 3.13, via Miniconda) |
| `python -m venv .venv` | Create a virtual environment. `-m venv` runs Python's built-in venv module; `.venv` is the folder name |
| `.venv\Scripts\Activate.ps1` | Activate it (prompt shows `(.venv)`) |
| `deactivate` | Switch back to normal Python |
| `pip install anthropic python-dotenv` | Install libraries into the venv |
| `pip list` | See installed libraries |

**Virtual environment (.venv):** a private Python + libraries folder for one project.
- Why: dependency isolation, so Project A's versions don't break Project B.
- Never pushed to GitHub (it's in `.gitignore`); anyone can recreate it from `requirements.txt`.
- **Every new terminal:** `cd` into the project folder, then activate the venv first.
- `ModuleNotFoundError` for an installed library usually means the venv isn't active.

PowerShell fix if activation is blocked:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 2. API key safety
- Key lives in `.env` as `ANTHROPIC_API_KEY=sk-ant-...` (no quotes, no spaces around `=`).
- `.gitignore` = list of files Git must never upload. `.env` is in it so keys never reach GitHub.
- Never put keys in code or chat. Leaked key? Revoke it in the console immediately.
- Keys never get default values; non-secret config (like the model name) can.

---

## 3. My first LLM call (first_llm_call.py)

```python
import os
import anthropic
from dotenv import load_dotenv

load_dotenv()                                          # load .env into environment variables
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")  # 2nd value = default
client = anthropic.Anthropic()                         # finds ANTHROPIC_API_KEY by itself

message = client.messages.create(                      # = clicking Send in Postman
    model=MODEL,
    max_tokens=200,                                    # max OUTPUT tokens
    messages=[{"role": "user", "content": "Explain what a token is in one sentence."}],
)
print(message.content[0].text)                         # content is a list; [0] = first block
print(message.usage.input_tokens, message.usage.output_tokens)
print(message.stop_reason)
```

**Postman vs Python:** API key header = `.env`; body = `model`, `messages`, `max_tokens`; Send = `python file.py`; response JSON = `message` object. An **SDK** is a library that builds the HTTP request for you.

**stop_reason:**
- `end_turn` = model finished naturally
- `max_tokens` = cut off at my limit, so the answer is INCOMPLETE. Raise the limit, ask for shorter output, or check `stop_reason` in code and retry/warn.

---

## 4. Errors I hit and fixed

| Error | Cause | Fix |
|---|---|---|
| `unknown command "iiversion"` | Typo | Read the error message |
| `unexpected keyword argument 'temperature'` | New Anthropic SDK (2.x) removed sampling args; error comes from the SDK, before any request is sent | Removed the line. Lesson: APIs change, check current docs |
| `Could not resolve authentication method` | API key not loaded from `.env` | Check `.env` exists (not `.env.txt`), correct name, file saved |

**Reading a traceback:** start with the LAST line (the actual error); the lines above show the path to it.

---

## 5. Python basics

```python
name = "Taraka Pavan Sriram"    # str
years_experience = 4.5          # float (name says the unit)
projects = 9                    # int
is_job_ready = False            # bool (capital F/T)
skills = ["Python", "Cloud"]    # list
skills.append("Document AI")    # add an item
len(skills)                     # count items -> 3
print(f"I am {name} with {len(skills)} skills.")   # f-string
```

- `"5"` is a string, `5` is an int. `"5" + 5` gives `TypeError`; use `int("5") + 5`.
- `true` (lowercase) gives `NameError`.
- Don't name files after built-in modules (`profile.py` clashes; I used `my_profile.py`).
- **Logic bug:** code runs with no error but output is wrong (I printed experience instead of target role). Always check the output.
- After a `for` loop ends, the variable keeps its LAST value.

---

## 6. GenAI concepts

**Token:** unit of text an LLM reads/writes (~3/4 of an English word). My 9-word prompt = 21 input tokens.
- Cost: pay per input and output token (output usually costs ~4-5x more per token).
- Speed: more output tokens = slower.
- Telugu/Hindi often use more tokens than English for the same meaning.

**Context window:** max tokens per call (input + output), like desk space. Too big? Chunk it, then:
- **RAG:** send only the relevant chunks, or
- **Map-reduce:** process each chunk, then combine results.

**Temperature:** randomness of picking the next token.
- 0 = always the highest-probability token (**greedy decoding**). Use for extraction/classification.
- High = more variety. Use for brainstorming.
- Temperature 0 is NOT 100% deterministic (GPU floating point, batching, near-ties).
- Temperature 0 gives consistency, not correctness: ground answers in real data (RAG) and validate.

**My experiment:** creative prompt gave 3 different names (Synthetica / Synthora / Synthara); factual prompt gave Paris x3.
Variety depends on how CERTAIN the model is, so clear, specific prompts make the right answer high-probability.

---

## 7. Cost question method
Always multiply it out first. 1,000 invoices x 3,000 input = 3M input tokens/day vs 500K output, so input is the bigger bill.
Reduce input: send only relevant pages, prompt caching for repeated instructions, smaller model (Haiku), batch API. Then trim output (compact JSON).

---

## 8. Interview answer to remember
**Q: Invoice extraction returns different JSON for the same document on re-runs. What do you check?**

> "First I'd confirm temperature is 0 and the model version is pinned, though temperature 0 alone doesn't guarantee identical output. The usual root cause is an ambiguous prompt, so I'd add a strict JSON schema, explicit rules for edge cases like missing dates, and a few examples. I'd also check that the OCR input is identical across runs. Finally, I'd validate each output against a Pydantic schema, retry or flag failures, and measure consistency by re-running a test set before and after the fix."

Structure: **settings -> prompt -> input -> validation -> measurement.**

---

## 9. Weak areas to revisit
1. Structured debugging answers in interviews (scored 3/10)
2. Complete answers: say what it means AND what I'd do about it
3. Check output for logic bugs, not just whether it ran

## Next: Day 2 (Thu Dec 3)
Strings (slicing, methods) | AI vs ML vs DL vs GenAI | prompt from `input()` sent to Claude
