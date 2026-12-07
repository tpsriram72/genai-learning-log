# GenAI Learning Log

My daily, hands-on path to becoming a production GenAI engineer (Dec 2026 – Apr 2027): Python, LLM APIs, RAG, agents, evaluation and deployment. Every folder is working code plus my own notes.

## Progress

| Week | Dates | Focus | Highlights |
|---|---|---|---|
| 1 | Dec 2–6 | Python basics, first LLM calls, ML foundations | Claude API calls with input validation and token tracking; batch prompting; first scikit-learn model showing overfitting (100% train vs 94.2% test) |

## Structure

| Folder | What's inside |
|---|---|
| `day01/` | Environment setup, first Claude API call, `stop_reason`, tokens & temperature |
| `day02/` | Strings, interactive Claude app with safe text-block handling, AI vs ML vs DL vs GenAI |
| `day03/` | Lists & loops, batch prompts with token totals, types of machine learning |
| `day04/` | if/elif/else, input validation before API calls, train/validation/test, first ML model |
| `week1/` | Week 1 assessment task |

## Tech stack

Python 3.13 · Anthropic Claude API · python-dotenv · scikit-learn · Git & GitHub

## Run it yourself

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install anthropic python-dotenv scikit-learn
copy .env.example .env            # then add your own ANTHROPIC_API_KEY
python day02/ask_claude.py
```

API keys live only in `.env`, which is git-ignored and never committed.
