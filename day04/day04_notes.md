# Day 4 Notes: if/elif/else, Training/Validation/Test, Overfitting, First ML Model
**Date:** Sat, Dec 5, 2026  |  **Status:** Completed (revise items in section 7)

---

## 1. Comparisons and booleans
```python
amount == 15000    # compare -> True/False      (== is the COMPARISON operator)
amount = 15000     # assign a value to a variable (= is the ASSIGNMENT operator)
amount != 0        # not equal
amount > 10000;  amount <= 5000
a > 0 and a < 100000;   vendor == "" or a <= 0;   not is_approved
10000 <= amount <= 100000      # chained comparison
```
**Falsy values** (count as False in `if`): `""`, `0`, `[]`, `None`
```python
if not prompt:      # catches "" and None
```

## 2. if / elif / else
Python checks top to bottom and **stops at the FIRST True**.
**Put error checks FIRST.** If `elif amount < 10000: auto-approve` came before `amount <= 0`, then -300 (which IS < 10000) would be AUTO-APPROVED.

### Approval rules (day04/approval_rules.py), improved
```python
rejected = 0
for vendor, amount in zip(vendors, amounts, strict=True):
    if not vendor:
        decision = "Rejected: missing vendor"
    elif amount <= 0:
        decision = "Rejected: invalid amount"
    elif amount < 10000:
        decision = "Auto-approve"
    elif amount <= 100000:          # no need for 10000 <= ... (already guaranteed)
        decision = "Manager approval"
    else:
        decision = "Finance director approval"
    print(f"{vendor or '(blank)'} | {amount:,} | {decision}")   # decide first, print ONCE
    if decision.startswith("Rejected"):
        rejected += 1
print(f"Rejected invoices: {rejected} of {len(vendors)}")       # invoices, not vendors
```
Lessons: don't repeat print lines (DRY); remove redundant checks; precise wording.

## 3. Input validation before calling Claude (day04/safe_ask.py)
```python
MIN_CHARS = 5          # constants at the TOP, no magic numbers
MAX_CHARS = 500

question = input("Ask: ").strip()      # ALWAYS strip first
if not question:
    print("Please type a question.")
elif len(question) < MIN_CHARS:
    print("Question too short. Please add more detail.")
elif len(question) > MAX_CHARS:
    print(f"Question too long ({len(question)} characters). Max is {MAX_CHARS}.")   # use the constant!
else:
    ...  # call Claude only for valid input
```
Why: don't waste money/tokens on empty, junk or huge input.

**VS Code gotcha:** the Run button was using `day01\.venv`. Fix: Ctrl+Shift+P -> "Python: Select Interpreter" -> `PLAN 2027\.venv`.

---

## 4. Training, validation, test, inference
Example: 1,000 past invoices labelled genuine/fraud.

| Stage | Data | What happens | Exam analogy |
|---|---|---|---|
| Split (first!) | 700 / 150 / 150, RANDOM | Fair, similar groups | - |
| **Training** | 70% | Model guesses -> compares with label -> adjusts weights, thousands of times | Studying |
| **Validation** | 15% | Score different SETTINGS (hyperparameters, e.g. complexity); pick the best on unseen data | Practice tests |
| **Test** | 15%, locked | Score the chosen model ONCE; the honest number for the business | Final exam |
| **Inference** | Live data | Trained model predicts; weights FIXED, no learning | Doing the job |

- **Validation set:** often carved out of the original training data, but the model NEVER learns from it.
- **Why validation exists:** to choose settings WITHOUT touching the test set. Tuning on the test set makes it "seen" -> inflated score.
- **Inference in my Claude scripts:** the `client.messages.create(...)` line sends my prompt to Anthropic's servers, where the already-trained model generates the answer. Claude does not learn from my calls.
- **Data leakage:** same/duplicate rows in train AND test -> fake high score. Check for duplicates across splits.

## 5. Overfitting vs underfitting
| Training score | Test score | Diagnosis |
|---|---|---|
| 99% | 65% (big gap) | **Overfitting**: memorised noise/coincidences |
| 60% | 58% (both low) | **Underfitting**: too simple |
| 92% | 89% | **Good fit** |

Overfitting = high on TRAINING, much lower on VALIDATION/TEST.

| Fix | Why it works |
|---|---|
| More training data | coincidences cancel out; only real patterns survive |
| Simpler model | less capacity to memorise |
| Stop training earlier | stops before memorising noise |
| Remove useless features | fewer chances for fake patterns |

**Prompt overfitting:** tweaking a prompt until it's perfect on the same 10 examples. Keep a separate test set you never tune on.

---

## 6. My first ML model (day04/first_ml_model.py)
**scikit-learn (sklearn):** free, industry-standard library of ready-made CLASSIC ML models + tools (like `anthropic` gives you Claude).

```python
from sklearn.datasets import load_breast_cancer        # dataset loader
from sklearn.model_selection import train_test_split   # splitting FUNCTION (not a model)
from sklearn.tree import DecisionTreeClassifier        # the (empty) model

X, y = load_breast_cancer(return_X_y=True)   # X = ALL 30 measurement columns (569x30), y = answers (0 malignant, 1 benign)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)   # 398 / 171

for depth in [1, 3, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)  # empty model; max_depth = hyperparameter
    model.fit(X_train, y_train)                 # TRAINING
    train_score = model.score(X_train, y_train) # seen data
    test_score = model.score(X_test, y_test)    # UNSEEN data (honest)
    print(f"Depth {depth}: train {train_score:.1%}, test {test_score:.1%}, gap {train_score - test_score:.1%}")

prediction = model.predict(X_test[:1])          # INFERENCE
```
- `X` (capital) = table of inputs/features; `y` = labels. `X.shape` -> (569, 30).
- `random_state=42`: shuffles the DATA the same way every run (repeatable). 42 is just a convention.
- **Decision tree** = a flowchart of yes/no questions the model LEARNS from data.
- **Depth = LEVELS** of questions: depth 1 = 1 question; depth 3 = up to 7 (1+2+4); None = no limit (until every training row is right).

### The 3 sklearn methods (work on almost every model)
| Method | Stage | Analogy |
|---|---|---|
| `.fit()` | Training | Studying |
| `.score()` | Evaluation (accuracy) | Taking a test |
| `.predict()` | Inference | Doing the real job |

### My results
| Depth | Train | Test | Gap | Diagnosis |
|---|---|---|---|---|
| 1 | 92.5% | 89.5% | 3.0% | Underfitting |
| **3** | **97.0%** | **96.5%** | **0.5%** | **Good fit (best)** |
| None | 100% | 94.2% | 5.8% | Overfitting |

**Insight:** 100% training score but WORSE on new data. More complex is not better; choose by UNSEEN score.
(Demo shortcut: I chose using the test set. Properly: choose with validation, test once at the end.)

---

## 7. Interview answer to remember
**Q: Why a validation set as well as a test set? How do you spot overfitting?**
> "I'd split the data three ways. The model learns from the training set; I use the validation set to choose settings, like model complexity; and I keep the test set untouched until the end for one honest score. If I tuned on the test set, it would no longer be unseen and the score would be inflated. To spot overfitting, I compare training and validation scores. In my own experiment, an unlimited decision tree scored 100% on training but 94% on unseen data, while a depth-3 tree scored 97% and 96.5%. The big gap meant the deep tree memorised the data, so I'd pick depth 3."

Use YOUR OWN numbers. It sounds like experience.

## 8. Weak areas
1. **Precise vocabulary:** "self-supervised" (not self-learning); overfitting = 100% on TRAINING (not validation); shuffle the DATA (not the model); `train_test_split` is a FUNCTION; `=` assignment vs `==` comparison
2. Recall the 3 sklearn methods: fit / score / predict (drill Sunday)
3. Answer in my own words (not copying notes); explain the WHY (e.g. why error checks go first)
4. Habits: always `.strip()` input; use constants instead of hardcoded numbers; paste full output

## Next: Sunday Dec 6
Weekly assessment 1 + Git basics (init, add, commit, push) + push all code to GitHub repo genai-learning-log
