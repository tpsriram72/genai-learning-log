# Week 1 Review (Dec 2-7, 2026)

## Report card
| Area | Score | Main issue |
|---|---|---|
| Python test | 4/10 | index positions, `if/if/else` vs `elif`, f-string formatting |
| GenAI/ML quiz | 8/10 | answer BOTH halves of a question; give the WHY |
| Coding task | 8/10 | use constants; clean input once; naming |
| Mock interview | 4/10 | name the real stack; no overclaiming; think in layers |
| **Overall** | **6/10** | solid first week |

## Python test answers
**Q1** `text.strip().split("|")` -> `["Invoice: INV-77 ", " Total: 4500"]`
`parts[1]` is the SECOND part -> `.split(":")[1].strip()` -> `"4500"`. Exact output: `2 4500` (print separates with a space).

**Q2** Bug 1: `questions = questions.append(...)` -> None. Bug 2: `enumerate(None)` crashes (TypeError); and `for q in enumerate(...)` doesn't unpack. Fix: `for num, q in enumerate(questions, 1):`

**Q3**
```python
for model, tr, te in zip(models, train, test):   # don't reuse list names as loop variables
    gap = tr - te
    if gap > 5:
        status = "Overfitting"
    elif gap <= 2:                                  # elif, not a second if!
        status = "Good fit"
    else:
        status = "Check"
    print(f"{model} | gap {gap:.1f} | {status}")    # formatting INSIDE the braces
```
`100.0 - 94.2` = `5.799999999999997` (floats are approximate) -> `:.1f` shows 5.8. Use `decimal` for money.

## Quiz corrections
- Rule vs ML: ML learns rules FROM DATA; a limit set by managers = rule.
- Overfitting fix + WHY: simpler model -> less capacity to memorise -> learns general patterns.
- Context window too big -> API error or content cut off -> chunking + send only relevant parts (RAG).

## Coding task lessons
```python
MIN_CHARS = 5                   # constants at the top
clean = question.strip()        # clean ONCE, reuse, and send the CLEANED text
answered = 0                    # lowercase variables (Capitalized = classes, CAPS = constants)
```
Generic answers ("I don't have access to the company's refund policy") = the problem RAG solves.

## Interview: Tell me about yourself (experienced style)
Structure: **Present (role, domain) -> Proof (project, stack, decisions, number) -> Past (one line) -> Future (why this role)**.
> "I'm a GenAI engineer with 4.5 years in automation and AI. For the last 3 years I've been building document intelligence and LLM solutions on Google Cloud. My main project is an AI tender bid-evaluation system that checks bidder documents against tender eligibility rules. The pipeline parses documents with Document AI, chunks them page-wise in BigQuery for exact citations, retrieves relevant chunks with vector search, and uses Gemini with JSON-schema structured output to validate each requirement, such as power-of-attorney checks, affidavits and similar-works eligibility, with page-level sources for every decision. It cut first-pass evaluation from [X days] to about 30 minutes per tender, with reviewers verifying only the flagged items. I started in UiPath RPA, moved into cloud and Document AI, and then into LLM solutions as the technology matured. Now I want to go deeper into production RAG and agentic systems, which is why this role interests me."

TODO: find the manual review time before the system; be clear which modules I personally built.

## Interview: How do you stop hallucinated compliance verdicts? (honest version)
> "Hallucinated compliance verdicts were a real problem for us. Our main defences were in the prompt and output design: few-shot examples built from a real tender, step-by-step reasoning before each verdict, temperature 0, and a strict JSON schema where every decision has to include its source chunk and page number, so reviewers can verify it quickly. That reduced the problem, but prompting alone doesn't guarantee correctness. The next layers I'd add are a code check that every cited chunk actually exists in the retrieved context, a 'not found' rule instead of guessing, and a golden test set of past tenders to measure accuracy after every prompt change."

**Layers pattern:** prompt -> grounding/citations -> code checks -> measurement (golden set/evals) -> human review.
**Rule:** claim only what I built; for the rest say "the next step I'd add is...". Build the missing layers in my own projects (P3, P5, P7) to make them real.

## Git & GitHub
| Command | Meaning |
|---|---|
| `git config --global user.name/user.email` | identity (once per computer; same email as GitHub) |
| `git init` | make the folder a repo |
| `git status` | what Git sees (check BEFORE adding) |
| `git add . --dry-run` | preview what would be added (check no .env!) |
| `git add .` / `git add file` | stage changes |
| `git commit -m "Specific message"` | save a snapshot |
| `git branch -M main` | rename branch to main |
| `git remote add origin <url>` | link to GitHub |
| `git push -u origin main` (then just `git push`) | upload |
| `git config --global credential.helper manager` | fixes "Password authentication is not supported" (browser sign-in) |

- `.gitignore` hides `.env`, `.venv/`, `__pycache__/`. `.env.example` = template with NO real key.
- Tokens (GitHub PAT) are secrets like API keys: never in chat, code or files.
- Repo: https://github.com/tpsriram72/genai-learning-log

## Week 2 adjustments
1. Daily 5-min "predict the output" drill (indexes, elif, formatting)
2. Every interview answer: layers pattern + real numbers
3. End every session with: `git add` -> `git commit` -> `git push`
4. Week 2 starts Tue Dec 8 (1-day shift covered by buffer days)
