# AI practice method: how to be able to solve every GATE question on a topic

Agreed 2026-12-10. Use this for every topic, after its guide exists (see `Topic_Guide_Workflow.md`).
The guide teaches the patterns. This method is how you practise until you can solve any question on them yourself.

---

## The idea

No one can practise every possible question. But GATE questions on a topic repeat a limited set of **patterns**: a few dozen per topic.
If you can solve every pattern, including twists you haven't seen, you can solve every question.

Understanding a pattern is **not** enough. A pattern is mastered only when you can do all four:

| # | Skill | Test |
|---|---|---|
| 1 | **Recognise it** | Read an unseen question and name the pattern within about 20 seconds. GATE disguises patterns; this is where most marks are lost. |
| 2 | **Solve it fast** | Correct answer within about 3 minutes (1-mark) or 5 minutes (2-mark), with no notes and no AI. |
| 3 | **Handle twists** | Solve versions you have never seen: new numbers, a different quantity asked, a trap option. |
| 4 | **Keep it** | Still solve it correctly three weeks later. |

**The trap to avoid:** watching or reading solutions, nodding along, and thinking you know the pattern. You only know it once you can do all four on your own.

---

## The loop (for each topic)

### 1. List every question type
- Source: the topic's guide (`GATE_<Topic>_Complete_Guide.md`) and its questions file. Each type section in the guide is one pattern.
- If the guide doesn't exist yet, build it first with `Topic_Guide_Workflow.md`.
- For each pattern, you need:
  - the clue in the question that tells you which pattern it is
  - the method
  - the fastest exam route
  - the usual traps

### 2. Try first, then let the AI check
For each pattern, start with a real PYQ:
1. Solve it yourself, timed, with no notes.
2. Give your working to the AI. It checks step by step.
3. If you're wrong, it gives **one hint only**, not the solution. Try again.
4. Only after a second failure does it show the solution. Then the pattern goes in the mistake log (step 5).

If the AI solves it for you, you only learn to read solutions.

### 3. Practise twists on each pattern
After the real PYQ, the AI writes three new questions on the same pattern:
- **Twist 1:** different numbers.
- **Twist 2:** a different quantity asked from the same setup.
- **Twist 3:** an MSQ or NAT version with a built-in trap (the wrong method's answer is one of the options).

Same rule: you solve first, timed; the AI checks.

### 4. Check every AI answer with code
AI models make arithmetic mistakes and are sometimes confidently wrong.
- The answer to every AI-written question gets computed in Python (sympy, or numerically with mpmath) **before** you compare yours against it.
- If the AI's answer and the code disagree, trust the code and tell the AI.
- Scripts are throwaway: keep them in the scratchpad, never in the repo.

### 5. Log every mistake
Log file: `Strategy/Mistake_Log.md` (create it at the first mistake). One row per mistake:

| Date | Topic | Pattern (guide §) | Question | Cause | Fix (one line) | Revisit on |
|---|---|---|---|---|---|---|
| 2026-12-11 | Limits | §4 hidden 1^∞ | EE 2017 Q.12 | Formula | Use e^{lim (f−1)·g}, not lim f^g | 12-12, 12-14, 12-18, 01-01 |

**Cause** is one of: **Concept** (didn't understand it), **Formula** (wrong or forgotten formula), **Calculation** (arithmetic or algebra slip), **Misread** (misread the question).

### 6. Revisit on a schedule
- Patterns you got wrong come back at **1, 3, 7 and 21 days**, each time with a **fresh twist**, not the same question.
- Revisit reminders go in the repo (`Strategy/Exam_Reminders.ics` or alongside it), not loose on the PC.
- A wrong answer on a revisit restarts that pattern's schedule from day 1.

### 7. Know when you're done
- **A pattern is done** when you solve three new twists on it correctly and within time.
- **A topic is done** when every pattern is done **and** you score **85% or more** on a 20-question mixed timed test (questions from all patterns, shuffled, pattern names hidden).
  The 85% bar is a suggested target, not an official one.
- Record the result in the topic's row of the topic log in `Topic_Guide_Workflow.md`.

---

## Prompts to paste into the AI

**Check my attempt (step 2):**
> Here is a GATE question and my working. Check each step. If I'm wrong, tell me the first wrong step and give ONE hint. Do not show the solution.

**Make twists (step 3):**
> Pattern: <name, guide §>. Original PYQ: <question>. Write 3 new questions on this pattern: (1) new numbers, (2) a different quantity from the same setup, (3) an MSQ or NAT version where the common wrong method's answer is one of the options. Don't give the answers yet. Then write Python (sympy/mpmath) that computes each answer.

**Recognition drill (skill 1):**
> Give me 10 unseen questions from <topic>, mixed across all patterns, without naming the patterns. I'll name the pattern for each in under 20 seconds; then tell me which I got wrong.

**Mixed timed test (step 7):**
> Make a 20-question mixed test on <topic>: GATE mix of 1-mark and 2-mark, MCQ, MSQ and NAT, patterns hidden. Give the answer key only after I submit, with each answer verified by code.
