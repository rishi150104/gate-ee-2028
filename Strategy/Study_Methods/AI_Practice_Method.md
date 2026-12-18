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
Log file: `Strategy/Study_Methods/Mistake_Log.md` (create it at the first mistake). One row per mistake:

| Date | Topic | Pattern (guide §) | Question | Cause | Fix (one line) | Revisit on |
|---|---|---|---|---|---|---|
| 2026-12-11 | Limits | §4 hidden 1^∞ | EE 2017 Q.12 | Formula | Use e^{lim (f−1)·g}, not lim f^g | 12-12, 12-14, 12-18, 01-01 |

**Cause** is one of: **Concept** (didn't understand it), **Formula** (wrong or forgotten formula), **Calculation** (arithmetic or algebra slip), **Misread** (misread the question).

### 6. Revisit on a schedule
- Patterns you got wrong come back at **1, 3, 7 and 21 days**, each time with a **fresh twist**, not the same question.
- Revisit reminders go in the repo (`Strategy/Plans/Exam_Reminders.ics` or alongside it), not loose on the PC.
- A wrong answer on a revisit restarts that pattern's schedule from day 1.

### 7. Know when you're done
- **A pattern is done** when you solve three new twists on it correctly and within time.
- **A topic is done** when every pattern is done **and** you score **85% or more** on a 20-question mixed timed test (questions from all patterns, shuffled, pattern names hidden).
  The 85% bar is a suggested target, not an official one.
- Record the result in the topic's row of the topic log in `Topic_Guide_Workflow.md`.

---

## More strategies (added 2026-12-10)

These add to the loop above. Each one fixes a specific weak spot.
Start with **#5**, **#1** and **#7** (once a few topics are done).

| # | Strategy | When to use it | Fixes |
|---|---|---|---|
| 1 | Attempt questions before the lecture | Before each lecture | Passive watching |
| 2 | Full solution first, then fade it | First contact with a brand-new pattern | Frustration when "try first" is too hard |
| 3 | Explain it back | After solving any pattern | "I understood the solution" illusion |
| 4 | Contrast pairs | Once a topic has 2+ patterns | Recognition (skill 1) |
| 5 | Work out where each wrong option comes from | Every PYQ | Falling for trap options |
| 6 | Write the question yourself | After a pattern is done | Shallow understanding |
| 7 | Full mock exams + lost-mark analysis | Once several topics are done | Knowing it but not scoring it |
| 8 | Derive formulas instead of memorising them | Formula-heavy subjects | Forgotten formulas in the exam |

Evidence: 1-4 are well supported by learning research (mixed practice and explain-back rated moderate in Dunlosky et al., 2013). 5-8 are exam-specific practice that makes sense rather than findings from studies.

### 1. Attempt questions before the lecture
- Before watching a lecture, try **5 PYQs on its topic cold, 10 minutes total**. Getting most wrong is expected.
- Attempting first and failing makes the lecture stick better ("pretesting"): you watch it looking for answers.
- Don't check answers before the lecture. After it, re-solve the same 5; any still wrong go in the mistake log.
- Fits in front of the lecture workflow in `AGENTS.md`.

### 2. Full solution first, then fade it
Use this instead of "try first" (loop step 2) when a pattern is completely new to you.
1. The AI shows a full worked solution to one PYQ. Read it and explain each step (#3).
2. Next question, same pattern: the AI blanks the **last** step; you fill it in.
3. Next: the last two steps blanked. Continue until you do the whole solution.
4. Then switch to the normal loop (step 2 onwards).

### 3. Explain it back
- After solving, explain **why** each step works, not just what you did.
- The AI plays an examiner who keeps asking "why?" until you can't answer.
- Where you get stuck is a gap: log it as **Concept** in the mistake log.

### 4. Contrast pairs
- The AI gives two questions that look almost identical but need different methods.
  Example: two Laplace final-value questions where only one has a pole on the jω-axis, so the final value theorem fails for it.
- Before solving, say which method each needs and **what single detail decides it**.
- Build pairs from patterns the guide's §0 diagnose table lists next to each other: they are the ones you'll confuse.

### 5. Work out where each wrong option comes from
For every PYQ, after solving:
1. For each wrong option, work out which mistake produces it: sign slip, line vs phase, forgotten √3, rms vs peak, final value theorem misapplied, degrees vs radians.
2. The AI proposes the mistake; **Python confirms** that the mistake really gives that option. If no mistake gives it, say "filler".
3. Add the mistake to the topic's **common wrong answers** list (the guide's fallback ladder, item 7).

GATE often builds wrong options from common errors. Once you know a topic's usual wrong answers, you spot them in the exam.

### 6. Write the question yourself
- Once a pattern is done, write your own GATE question on it: 4 options, each wrong option from a specific mistake (#5).
- The AI critiques it: is it solvable as written, are the traps realistic, is it too easy, is the answer verified by code?
- Keep good ones: they go into the topic's mixed practice.

### 7. Full mock exams, then analyse every lost mark
- **Conditions:** full 3-hour paper, GATE virtual calculator only, no breaks, no notes.
- **Three passes:** (1) questions you can solve quickly, (2) medium ones, (3) the rest, with time left for MSQ/NAT guesses (no negative marking there).
- **After the mock:** the AI sorts every lost mark into one cause:

| Cause | What it means | Fix |
|---|---|---|
| Didn't know | Pattern not learned | Back to the loop for that topic |
| Too slow | Knew it, ran out of time or skipped | Timed drills on that pattern; learn the fast route |
| Careless | Knew it, slipped | Add a check step (guide's "check it"); log as Calculation/Misread |
| Bad guess | Guessed an MCQ without eliminating | Guess only after eliminating at least one option |

- Log every lost mark in `Mistake_Log.md`. Track the four counts across mocks; "too slow" and "careless" are usually the cheapest marks to win back.

### 8. Derive formulas instead of memorising them
- For each subject, keep a short list of **root results** (for example a machine's equivalent circuit, KVL/KCL, the transfer-function definition).
- The AI names a formula; you derive it from a root result in **under 60 seconds**.
- Formulas you can't derive in time go on a short "must memorise" list for that subject.
- Payoff: less to memorise, and a forgotten formula can be rebuilt in the exam.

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

**Pre-lecture attempt (#1):**
> My next lecture is on <topic>. Pick 5 GATE PYQs on it, easiest first. Don't give answers or hints. After the lecture I'll send my attempts.

**Faded solution (#2):**
> Pattern: <name>. Show a full worked solution to one PYQ. Then give a new question on the same pattern with the last step blanked. Each next question blanks one more step, until I write the whole solution.

**Explain-back examiner (#3):**
> Here is my solution. Act as a strict examiner: for each step, ask me why it is valid. Keep asking "why?" until I either reach a basic definition or get stuck. Tell me where I got stuck.

**Contrast pair (#4):**
> Topic: <topic>. Give me two questions that look almost the same but need different methods. Don't solve them. I'll say which method each needs and the one detail that decides it.

**Wrong-option analysis (#5):**
> Here is a PYQ with its options and the correct answer. For each wrong option, find the specific mistake that produces it, and write Python that shows the mistake gives exactly that value. If no plausible mistake gives it, say "filler".

**Critique my question (#6):**
> Here is a GATE-style question I wrote on <pattern>, with 4 options and the mistake behind each wrong one. Check: is it solvable as written, is my answer right (verify with code), are the traps realistic, and how would you make it harder?

**Mock analysis (#7):**
> Here are my answers to <paper>, the answer key, and the time I spent per question. For every lost mark, classify it as didn't know / too slow / careless / bad guess, and give the totals per cause and per subject.

**Derivation quiz (#8):**
> Subject: <subject>. My root results are: <list>. Name one formula at a time; I'll derive it from a root result in under 60 seconds. Track which ones I couldn't derive.
