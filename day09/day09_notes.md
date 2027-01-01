# Day 9 Notes: Files, Neural Networks, Project 1 v3
**Dates:** Dec 29-30, 2026 (plan Day 9; 20 days behind)  |  **Status:** Completed

---

## 1. Warm-up lessons
- A function that PRINTS but has no `return` gives back `None`: `result = double(5)` -> prints 10, then `print(result)` -> None.
- Exact output: `Hello, Pavan!` (exclamation mark!); slices print as lists `[3, 4, 5, 6] [5, 6]`.

## 2. Files
Why: program data lives in memory (RAM) and is GONE when it ends. Files store data permanently.

```python
with open("notes.txt", "w", encoding="utf-8") as file:   # ALWAYS use with
    file.write("Day 9: learning files\n")                # write() adds NO newline: add \n
# file is closed automatically here, even if an error happened

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()          # whole file as one string
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:              # line by line (good for big files)
        print(line.strip())
with open("notes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()       # list of lines -> lines[-6:] = last 6
```

### Modes
| Mode | Meaning | File exists | File missing |
|---|---|---|---|
| `"r"` | read (default) | reads | FileNotFoundError |
| `"w"` | write | ERASES first | creates |
| `"a"` | append | adds at the very END | creates |
| `"x"` | exclusive create | error (protects files) | creates |
| `"b"` add-on | binary (bytes) | `"rb"`: read a PDF/image to send to an API (no encoding!) | |
| `"+"` add-on | read and write | rarely used | |
- `"w"` = start fresh; `"a"` = keep adding (LOGS use "a").
- My bug: `"a"` for a fresh file -> lines duplicated on every run; no `\n` -> everything on ONE line.
- `"a"` adds at the very end: if the last line has no `\n`, new text joins that line.

### Encoding
`encoding="utf-8"` for the rupee sign and Telugu/Hindi on Windows. **READ with the SAME encoding you WROTE with**, or you get wrong characters / UnicodeDecodeError.

### Parsing lines
```python
invoice_no, vendor, amount = [part.strip() for part in line.split("|")]   # strip every part
```
Unpacking crashes (ValueError) on a line with a different number of parts, e.g. a blank line -> check `if line.strip():` first.

### Other tools learned
```python
import os
os.path.exists("chat_log.txt")                       # True/False before reading

from datetime import datetime
datetime.now().strftime("%Y-%m-%d %H:%M")            # '2026-12-30 10:32'
```

---

## 3. Neural networks (intuition): delivery-time example
Model: `predicted time = distance x w`. One real delivery: 10 km took 30 min.

| w | Prediction | Actual | Loss | Direction |
|---|---|---|---|---|
| 1 | 10 (too LOW) | 30 | 20 | UP |
| 2 | 20 (too low) | 30 | 10 | up |
| 3 | 30 | 30 | 0 | done |
| 5 | 50 (too HIGH) | 30 | 20 | DOWN |

- **Weight** = a knob the model LEARNS (nobody types it in)
- **Loss** = HOW WRONG (size of the error); training tries to make it as small as possible
- **Gradient** = WHICH WAY to turn the knob (prediction too high -> down; too low -> up)
- **SAME LOSS (20) CAN NEED OPPOSITE DIRECTIONS (w=1 vs w=5)**: the loss alone does NOT give the direction!
- **Learning rate** = HOW BIG each step is, a FIXED setting I choose (hyperparameter). Too big -> overshoots and bounces; too small -> takes forever.
- Fog analogy: loss = how high up the mountain; gradient = the slope under your feet; learning rate = stride length.

**Layers:** input layer (features) -> hidden layers (combine into complex patterns, e.g. new vendor + large amount + no PO) -> output layer. "Deep" = many hidden layers.
**Training loop:** forward pass (predict) -> loss (vs ground truth) -> backward pass / backpropagation (which weights caused the error) -> update (small step downhill) -> repeat.
Claude = billions of weights, learned by this loop during pre-training (next-token prediction, self-supervised).

---

## 4. Project 1 v3 (day09/chatbot_v3.py)
New functions: `get_timestamp()`, `start_session_log()`, `save_turn(user_text, reply)`, `show_previous_chat()`.
```python
def show_previous_chat():
    if not os.path.exists(LOG_FILE):
        print("No Previous Conversation")
        return                                   # early return
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    print("--- Last conversation ---")
    for line in lines[-6:]:
        print(line.strip())
```
### Design lessons
- **Names must match behaviour:** `start_session_log()` that only RETURNED a time was misleading -> split into `get_timestamp()` + `start_session_log()`.
- **One function, one job:** `save_turn` should not decide about headers (it needed an unused `turns` parameter). Remove unused parameters.
- Header written on the first VALID turn (my choice: no empty sessions logged) vs before the loop (logs every start). Both valid; know WHY.
- Ambiguous input ("whats name") -> the model guessed it meant ITS name. Clear input -> clear answers.
- **Limitation:** a text log is for HUMANS. Multi-line replies break "last 6 lines", and the log can't be loaded back into `messages` -> the bot SHOWS the old chat but doesn't KNOW it. JSON fixes this (Day 10).

---

## 5. Interview answer to remember
**Q: Explain gradient descent to a non-technical manager. What is the learning rate, and what goes wrong if it's set badly?**
> "A model learns by making a prediction, checking how wrong it was, and adjusting itself to be less wrong. Gradient descent is the method for that adjustment. Imagine walking down a mountain in thick fog to reach the valley: you can't see the bottom, but you can feel which way the ground slopes, so you take a small step downhill and repeat. Here, the mountain's height is the model's error, and each step adjusts its internal settings to reduce that error. The learning rate is how big each step is. Too big, and you overshoot the valley and bounce around without settling. Too small, and training takes far too long, so we tune it to find a size that makes steady progress."
Score: 3/10. Fix: analogy first, no jargon for managers, answer BOTH parts, learning rate is a fixed setting (not based on the loss).

## 6. Weak areas
1. **Loss vs gradient: loss = size, gradient = direction** (retest tomorrow)
2. print vs return -> None
3. File modes (`"w"` vs `"a"`), `\n`, encoding on read
4. Function naming and one job per function; remove unused parameters
5. Interviews: answer every part; analogies for non-technical audiences

## Next: Day 10
json module: dumps, loads | Tokenization (BPE) and embeddings intro | P1: store history as JSON (real memory across restarts) | Claude course M1: Structured data
