# Day 8 Notes: Functions, Computer Vision, Project 1 v2
**Date:** Tue, Dec 29, 2026 (plan Day 8; 20 days behind)  |  **Status:** Completed

---

## 1. Warm-up lessons
- When a `while` loop ends, its condition has JUST become False. `while n < 3: n += 1` ends with n = **3**.
- A slice prints as a LIST with brackets: `['u2', 'a2', 'u3']`.

## 2. Functions
```python
def calculate_gst(amount, rate=0.18):          # parameters (rate has a DEFAULT)
    """Return the GST for an amount. Rate defaults to 18%."""   # docstring
    return amount * rate                        # return value

calculate_gst(10000)            # 1800.0  (default used)
calculate_gst(10000, 0.05)      # 500.0
calculate_gst(10000, rate=0.12) # keyword argument (clearest)
```
| Term | Meaning |
|---|---|
| Parameter | variable name in the definition (`amount`, `rate`) |
| Argument | actual value passed in (`10000`) |
| Return value | what comes back |

- **return vs print:** `print` SHOWS on screen; `return` GIVES a value back. No `return` -> `None`.
- Defaults come AFTER required parameters.
- `os.getenv("KEY", "default")` is a function with a default!
- **Return several values** + unpack: `is_valid, message = validate_input(text)`
- **Early return:** `return` exits immediately -> no `elif` needed.
- **Scope:** variables inside a function are LOCAL (gone after it ends). Get values out with `return`.
- Functions calling functions: `invoice_total()` calls `calculate_gst()`.

### My bugs
- `invoice_total(amount, rate)` called `calculate_gst(amount, rate=0.18)`, so the 5% rate was IGNORED (both gave 11,800). Pass parameters THROUGH. Check output against expectations (10,500 expected).
- Hardcoded `600` / `500` in an f-string; my test used exactly 600, so the bug was HIDDEN. Test with DIFFERENT values (750). An f-string with no `{}` is a clue.

### Formatting
- `f"₹{amount:,.0f}"` -> ₹11,800 (no decimals). Python groups internationally (1,234,567); Indian lakh grouping is 12,34,567.

---

## 3. `main()` and `if __name__ == "__main__":`
- `main` is a NORMAL function by convention: the program's main flow. Defining it does NOT run it.
- Python reads top to bottom: imports and constants run; `def` only REMEMBERS functions; the guard decides whether to call `main()`.
- `__name__` == `"__main__"` when the file is RUN directly; == `"chatbot_v2"` when IMPORTED.
- Why: tests can `from chatbot_v2 import validate_input` WITHOUT starting the chat loop. (Cookbook: read one recipe without cooking the whole meal.)
- Code at the top level OUTSIDE the guard still runs on import, so the top level holds only imports, constants, client and function definitions.

---

## 4. Computer vision basics
An image = a grid of pixel numbers (1000x1000 colour = 3 million numbers). Deep learning: early layers find edges, middle layers shapes/letters, later layers objects.

| Task | Question | Output | Document example |
|---|---|---|---|
| Classification | what is this image? | ONE label | invoice / PoA / affidavit |
| Object detection | what + WHERE? | labels + BOUNDING BOXES | signature, notary stamp, photo |
| Segmentation | which exact pixels? | pixel outline | handwriting vs printed form |
| OCR | what text? | characters + positions | scanned tender -> text |

**OCR** = detection (where is text) + recognition (which characters). Struggles with: poor scans, handwriting, stamps over text, TABLES (loses cells), multiple columns (reading order), mixed languages.

### OCR vs document understanding
| | OCR | Document understanding |
|---|---|---|
| Output | raw text + positions | STRUCTURED meaning: fields, tables, sections, relationships |
| Knows "12-03-2026" is the invoice date? | no | yes |
| Layout | partly | yes (main job) |
| Examples | Tesseract, basic OCR | Document AI Layout Parser / custom extractors; multimodal LLMs |
OCR READS the page; document understanding UNDERSTANDS it.
My pipeline: Document AI (OCR + layout) -> page-wise chunking (BigQuery UDF) -> Gemini reasoning.
Multimodal LLMs (Claude/Gemini) read images/PDFs directly (Week 6, Project 3).

---

## 5. Input validation design
| Check | Now / later |
|---|---|
| Empty, too short, too long, no letters (`any(ch.isalpha() for ch in text)`) | now |
| Sensitive data (card numbers, Aadhaar) | later (regex) |
| Prompt injection | later (security, Week 14) |
| Spam/repetition | later |
`quit` is a COMMAND, not validation; it stays in `main()`.
User-facing messages: short, polite, clear ("Please type a question.").
**Open design question:** MIN_CHARS = 3 rejects "ok"/"no"/"yes", normal chat replies. Is that right? (Answer later.)

---

## 6. Project 1 v2 (day08/chatbot_v2.py)
Structure: `validate_input` -> `(is_valid, message)` | `ask_claude(history)` -> full response | `extract_text(response)` -> string | `main()` (chat loop; state is LOCAL inside main) | `if __name__ == "__main__": main()`.
Scoped system prompt: role, scope, rules, ask when unsure, never invent IRNs/amounts, decline off-topic. **Tested:** declined "PM of India" and "cricket bat".

### Bugs I fixed
| Bug | Effect | Fix |
|---|---|---|
| `messages[-10:]` (hardcoded, EVEN) | after 6 user messages the window starts with ASSISTANT -> 400 crash | `messages[-MAX_HISTORY:]` (odd 9) |
| `messages[MAX_HISTORY:]` (missing minus) | `[9:]` on a 1-item list = `[]` -> 400 on the FIRST message | `-MAX_HISTORY` |
| `if is_valid == False:` | works but not Pythonic | `if not is_valid:` |
| mixed 3/4/5/7-space indentation | hard to read | VS Code Format Document (Black) |
`nums[-3:]` = the LAST 3; `nums[3:]` = everything FROM index 3. After any fix, RUN again.

**Forgetting, two symptoms:** Day 7 the window still held Claude's "Thanks, Pavan" -> it wrongly apologised; Day 8 both mentions were trimmed -> honest "I don't know". Same mechanism, different symptom.

---

## 7. Interview answer to remember
**Q: How is OCR different from document understanding?**
> "OCR converts an image into text: it finds blocks of text and reads the characters, but it doesn't know what they mean, and it often loses layout such as table cells or reading order. Document understanding goes further: it returns structured meaning, like named fields, tables and sections, and the relationships between them. For example, a tender page contains several amounts: the estimated cost, EMD and bid security. OCR returns all of them as plain text, but document understanding can tell which number is the bid amount from its label and position. In my tender pipeline we use both layers: Document AI's layout parser handles OCR and structure, we chunk the output page-wise for citations, and then Gemini reasons over it, for example to decide whether a PoA is properly notarized."
Score: 6/10. Fix: precise outputs (fields, tables), mention layout, use my real system.

## 8. Weak areas
1. Hardcoded values (600/500, -10); test with different values
2. Pass parameters through (`rate`)
3. Slicing sign (`[-9:]` vs `[9:]`); run after every fix
4. Indentation consistency (use a formatter)
5. Interview: precise wording + real system examples

## Next: Day 9
Files: open, read, write, `with` | Neural networks: layers, loss, gradient descent (intuition) | P1: save/load chat history to a file
