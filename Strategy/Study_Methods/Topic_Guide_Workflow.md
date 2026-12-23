# Topic guide workflow: how every Engineering Maths topic gets done

**Read this first in any new session.** Sessions do not remember earlier work. This file is the memory.
When the student says "do the same as we did for limits" or "next topic: X", follow this file from Step 0. Don't improvise a new process.

Reference implementation (done on 2026-12-09): **Limits**
- `Strategy/Subjects/Engineering_Maths/EC_Limits_Questions.md`: the PYQ file
- `Strategy/Subjects/Engineering_Maths/GATE_Limits_Complete_Guide.md`: the guide

When a rule below is unclear, open those two files and copy what they do.

---

## What the student wants (the goal, in their words)

> "For a topic I have a detailed guide on how to solve each and every GATE problem on it. Not just the method, but what to do when we are not getting the answer. This guide should be very, very detailed and made very carefully."

So, for each topic:
1. **Every GATE question on the topic is found** across EE, EC, IN, ME, CE, CH and CS, 2007–2026, and collected in one place.
2. **One guide teaches how to solve every type.** It covers:
   - how to recognise the type
   - the obvious method
   - **where the obvious method stalls, and what to do then**
   - the traps GATE sets in the options
   - a way to check the answer in the exam
3. **Every answer is verified** with sympy or numerically. A wrong answer in the guide is worse than no guide.
4. **Everything is committed and pushed**, so it survives this session.
5. **It is a solving guide, not a manipulation guide.** (The student's correction, 2026-12-22 and 2026-12-23.) Every guide teaches five skills with equal care: the concept and when each rule is allowed; recognising the type; choosing the method; rewriting the question; carrying it through and checking. So every guide needs a "when is it allowed" table, a "which method" table, at least one full solution with all the steps, a list of usual slips, and a check for each answer type. Never call the moves "the heart" of a guide.
6. **Explain everything in detail.** (The student, 2026-12-23: "make everything detailed". This replaces the older "keep it tight" rule.) For every question type give: why the method works; worked examples from easy to GATE level with every step shown; a check; one common wrong solution and why it is wrong. A one-line method in a table is only a summary, never the explanation.
7. **Every practice set has full solutions** in a last part called `# Full solutions`: type, method and why, numbered steps, answer, check, common mistake. Also check that the given data fit together (a "New" question once gave two values that could not both be true).

---

## Topic log (update this table at the end of every topic)

| # | Topic | Questions file | Guide | Status | Notes |
|---|---|---|---|---|---|
| 1 | Limits | `../Subjects/Engineering_Maths/Limits_Questions.md` (all 6 branches, 53 questions; the older `EC_Limits_Questions.md` is included in it) | `../Subjects/Engineering_Maths/GATE_Limits_Complete_Guide.md`; from-scratch guide `../Subjects/Engineering_Maths/Limits_Continuity_Differentiability_From_Zero.md`; 100 questions `../Subjects/Engineering_Maths/GATE_Practice_Problems_for_Limits.md` | Done 2026-12-09; questions, practice and from-scratch guide added 2026-12-22 | Three wrong ME rows (2014, 2015, 2017) in the older guide's index corrected 2026-12-22. 2026-12-23: §15 of the solving guide added (complex z, final value theorem, sequences and Riemann sums from scratch, 11 practice questions with full solutions). |
| 2 | Continuity, differentiability, mean value theorems | `../Subjects/Engineering_Maths/Continuity_Questions.md` (all 6 branches) | Chapters 7-9 of `../Subjects/Engineering_Maths/Limits_Continuity_Differentiability_From_Zero.md`; practice `../Subjects/Engineering_Maths/GATE_Practice_Problems_for_Continuity.md` and `../Subjects/Engineering_Maths/GATE_Practice_Problems_for_Differentiability.md` (100 each); Chapter 13 of the from-scratch guide (Taylor series, partial derivatives, two variables) with 25 questions and two mixed tests in `../Subjects/Engineering_Maths/GATE_Practice_Extra_Tools_and_Mixed_Tests.md` | Done 2026-12-22, except CS | EE 2010 Q.26 (sin t/t) accepted answer is "maximum". CS papers aren't in the repo |
| 3 | Maxima and minima (with increasing/decreasing, inflection, two variables) | `../Subjects/Engineering_Maths/Maxima_Minima_Questions.md` (all 6 branches, answer key at the end) | `../Subjects/Engineering_Maths/GATE_Maxima_Minima_Complete_Guide.md` (solving guide; 25 practice questions inside) | Done 2026-12-22, except CS | 100 questions: `../Subjects/Engineering_Maths/GATE_Practice_Problems_for_Maxima_Minima.md` |
| 4 | Integration, single variable (techniques, definite and improper integrals, area, length, volume, mean/RMS, integrals inside EE subjects) | `../Subjects/Engineering_Maths/Integration_Questions.md` (EE, EC, IN, CE, CH: 195 questions, answers in Part 11 of the guide; out-of-scope list at the end) | `../Subjects/Engineering_Maths/GATE_Integration_Complete_Guide.md` (25 practice questions inside) | Done 2026-12-23, except ME and CS | 100 questions: `../Subjects/Engineering_Maths/GATE_Practice_Problems_for_Integration.md`. **ME papers not searched yet.** Only EC and IN had a completed second pass for missed questions. Not included: double and triple integrals, line/surface integrals and vector theorems (do them as the next topic) |

Planned order (from `../Plans/GATE_EE_2028_Plan.md`, Nov 8–14 block): limits → continuity → differentiation → integration → partial fractions. Then follow the plan's later weeks: differential equations, matrices, Laplace, and so on.

---

## Repo map (what's where)

| Path | What it is |
|---|---|
| `EE/EE<year>.pdf` | GATE EE papers, 2007–2026 |
| `EC/`, `IN/`, `ME/`, `CE/`, `CH/` | Other branches' papers. CE has two sets in some years: `CE2026_1.pdf`, `CE2026_2.pdf` |
| `ocr_text/EE<year>.txt` | EE paper text (already OCR'd) |
| `ocr_text/EC/EC<year>.txt` | EC paper text (OCR'd on 2026-12-09) |
| `ocr_text/scripts/ocr.py` | OCR script: `python ocr_text/scripts/ocr.py <pdf folder> <output folder>`. It needs `pymupdf` and `rapidocr_onnxruntime`, and skips files already done. **These libraries are not installed system-wide.** Make a venv in the scratchpad first: `uv venv --python 3.11 <dir>` then `uv pip install --python <dir>/Scripts/python.exe pymupdf rapidocr_onnxruntime sympy mpmath`. Scanned papers are slow (minutes each), so run the branches in parallel, one process per branch |
| `Strategy/PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv` | EE questions classified by subject/topic. Maths topics: Calculus, Linear Algebra, Probability & Statistics, Differential Equations, Complex Variables, Vector Calculus, Numerical Methods |
| CS papers | **Not in the repo.** Use the Examside GATE CS past-paper lists on the web |

Each `.txt` file marks pages with `=== PAGE n ===`. Use that marker to find the page in the PDF.

---

## Step 0: Agree the scope before doing anything

1. **Name the topic and its edges.** Write down which sub-topics are in and which are out. Example for continuity: is differentiability in? Are Rolle's theorem and the mean value theorems in?
   **Ask the student** if this isn't settled in the topic log above. Record the answer in the log.
2. **Check for overlap.** Grep the existing guides for the topic: `grep -ril "<topic>" Strategy/`.
   If an older guide already has a section on it, plan to move that material into the new guide and leave a one-line pointer behind (Step 6).
3. **Build the keyword list** you'll search with. Include:
   - synonyms
   - the typical GATE wording
   - words that OCR mangles

   Example for continuity: `continu`, `discontinu`, `differentiab`, `removable`, `jump`, `left hand`, `right hand`, `LHL`, `RHL`, `f(0)`, `at x =`, `piecewise`, `\|x\|`, `mod`, `greatest integer`, `[x]`, `floor`, `Rolle`, `mean value`.

   Write the list into the questions file header so the next session can reuse or extend it.

---

## Step 1: Collect every PYQ (the questions file)

**Output:** `Strategy/Subjects/Engineering_Maths/<Topic>_Questions.md`. One file per topic, covering all branches, with one section per branch.
(Limits used `../Subjects/Engineering_Maths/EC_Limits_Questions.md` with EC only. From continuity onwards, all branches go in one file.)

### 1a. Branches with OCR text (EE, EC)
1. Search every `.txt` file case-insensitively with every keyword:
   - EE: `ocr_text/*.txt`
   - EC: `ocr_text/EC/*.txt`
2. For EE, also filter `../PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv`: Subject = Engineering Mathematics, Topic = the relevant one (for example Calculus). Then check by eye which rows belong to this topic.
   The CSV's topic classification is coarse, so the grep and the CSV will each catch things the other misses. Use both.
3. For each hit, read the surrounding lines: the full question and all four options. Don't trust a single grep line.
4. **Check every question against the PDF page.** OCR garbles math (exponents, fractions, |x|, limits, integrals).
   Render the page with pymupdf and look at it:
   `python -c "import pymupdf,sys; d=pymupdf.open(sys.argv[1]); d[int(sys.argv[2])-1].get_pixmap(dpi=150).save(sys.argv[3])" <pdf> <page> <out.png>`
   Save the image to the scratchpad, not the repo, and read it.
5. Questions from a **different subject** that use the topic go in their own section. For limits, these were the t → ∞ questions from Signals and Control.
   GATE hides maths in core subjects. Always look for these.

### 1b. Branches with PDFs only (IN, ME, CE, CH)
- **Prefer the local PDFs.** Run OCR once per branch:
  `python ocr_text/scripts/ocr.py IN ocr_text/IN` (and the same for ME, CE, CH).
  Then repeat 1a for that branch.
- Commit the new OCR text with the questions file, as was done for EC.
- If OCR isn't possible on this machine, fall back to Examside (1c).

### 1c. CS, and any gaps: Examside
- Use the web-fetch agent on the Examside GATE past-paper pages for the branch's Engineering Mathematics chapter.
- **Never use Claude in Chrome without asking the student first.**
- If a question is only partly visible, write it as best you can and mark it **"(reconstructed)"**.

### Format of the questions file (copy this)
```
# <Topic>: GATE PYQs, all branches (2007-2026)

Every question on <topic> found in the GATE papers, with options as printed. Answers are NOT included (they're in the guide).
Sources: <which folders / sites>. Keywords searched: <list>.
Count: EE n, EC n, IN n, ME n, CE n, CH n, CS n.

## EE
### A. <sub-type, e.g. pure calculus>
### EE 2017, Q.12 (1 mark)
<question in LaTeX $...$>
- (A) ...
- (B) ...
### B. <topic used inside a core subject>
...
## EC
...
```
- Write `(1 mark)`, `(2 marks)`, `(1 mark, numerical)`, `(MSQ)` as printed.
- Describe figures in one line, the way the limits file did for EC 2024.
- **No answers in this file.** It is the student's practice sheet.

**Commit:** `<Topic>: PYQs from all branches` (plus `<BRANCH> papers: OCR text` if new OCR was added).

---

## Step 2: Classify the questions into types

Before writing the guide, sort every collected question into **question types**. A type is the shape of the question, not the textbook chapter.
Example from limits: "difference of two standard pieces", "hidden 1^∞", "L'Hospital loops".

For each type, note:
- how many PYQs it has
- which branches it comes from
- which question is the hardest

Types with many PYQs get the most space in the guide. A type with **zero** PYQs still goes in if it is a standard GATE pattern in another branch, or a natural variant of one. GATE recycles patterns across branches.

Also list the types the textbooks (NCERT 11–12, Grewal) cover that GATE hasn't asked yet. Put them in briefly, marked "not yet asked".

---

## Step 3: Write the guide

**Output:** `Strategy/Subjects/Engineering_Maths/GATE_<Topic>_Complete_Guide.md`

### Required structure (same skeleton as the limits guide)

| § | Section | What goes in it |
|---|---|---|
| Header | Title + 4 lines | What the guide covers; how many answers were verified, and how; sources; what "(reconstructed)" means |
| 0 | **Diagnose first: what you see → what to do** | Table: *You see* \| *The obvious method fails because* \| *What to do* \| *§*. Every row points to a section. **The most important table in the guide.** |
| 1 | Core toolkit | Definitions, standard results, identities, formulas. Reference only, no examples |
| 2…N | **One section per question type** | See "Pattern card" below |
| N+1 | **When you're stuck: the fallback ladder** | See below. **Required** |
| N+2 | Topic inside EE core subjects | Where this topic appears in Signals, Control, Machines and other core subjects, with solved PYQs |
| N+3 | Exam tactics and trap checklist | Calculator checks, sign traps, NAT values to memorise |
| N+4 | **PYQ index** | Table: *Paper* \| *Question* \| *Trick* \| *Answer*. **Every** question from the questions file appears here. No exceptions |
| N+5 | Mixed practice | 15–25 questions, **with an answer key right below**. The limits guide forgot the key; don't repeat that |

### Pattern card: what every question-type section must contain
1. **Recognise it.** What the question looks like on paper: the exact GATE wording or the shape of the expression.
2. **The obvious method.** Numbered steps, worked on a real example.
3. **Where it stalls, and the symptom.** For example: L'Hospital loops back to the start; the expression gets bigger; you get 0/0 again; the answer doesn't match any option; the two sides disagree.
4. **The fix.** The rewrite or alternate method, as numbered steps. If there's more than one fix, give them **in the order to try them**.
5. **Worked PYQs.** Full working, final answer in **bold**, paper cited, for example "(EE 2017)" or "(ME 2016, reconstructed)".
6. **The trap.** What the wrong method gives and **which option GATE put there to catch it**. Example: EC 2024, where the naive final value theorem gives 0, and that is option A.
7. **Check it.** A fast way to confirm the answer in the exam: the calculator at x = 0.001, a special value, or the options.

### The fallback ladder (the "what to do when I'm not getting the answer" section)
This section is the core of what the student asked for. Write it specifically for the topic, not generically. It must cover:

1. **Re-read.** List what students misread in this topic: one-sided vs two-sided, "at x = a" vs "on an interval", "continuous" vs "differentiable", open vs closed interval, radians vs degrees.
2. **Plug in first.** Is it even the hard case? Many GATE questions aren't.
3. **Switch method.** A table: *if method A stalls like this → try method B → then method C*. Cover every pair that makes sense for the topic.
4. **Use the options.**
   - Back-substitute the options.
   - Eliminate with special values (x = 0, 1, −1, a large x).
   - Check the extremes.
   - Check dimensions or signs.
5. **Numerical check with the GATE virtual calculator.** Say exactly what to type for this topic, and when the calculator lies (radian mode, slow convergence, overflow).
6. **Know when to stop.** Spend about 3 minutes on a 1-mark question and about 5 on a 2-mark one, then mark it for review and move on.
   - **MCQ:** a wrong answer loses 1/3 of the marks. A blind guess among 4 options has zero expected value, so guess only after eliminating at least one option.
   - **NAT and MSQ:** no negative marking. Always enter your best estimate.
7. **Common wrong answers.** A list of the wrong answers this topic produces, and the mistake behind each one.

### Style rules (match the limits guide)
- Write math in plain Unicode: lim_{x→0}, x², √, ∫, ≤, ⇔. In the questions file, LaTeX `$...$` is fine.
- Put answers in **bold**. Put **Wrong.** in bold next to a tempting wrong step.
- Write short sentences and use tables wherever there's a comparison. Prefer bullets to paragraphs.
- Make every example a real PYQ where possible. Mark made-up examples "(GATE <branch> <year> type)" only when they mirror a real one.
- No Devanagari. English only.

**Commit:** `Add GATE <topic> complete guide: every question type, fallbacks, solved PYQs`

---

## Step 4: Verify every answer (no exceptions)

1. Write a throwaway Python script in the **scratchpad**, not the repo. It should check **every** answer in the guide, the PYQ index, and the practice key:
   - limits, derivatives, integrals: `sympy.limit` / `diff` / `integrate`
   - continuity: left limit, right limit and f(a) separately
   - differentiability: the left and right difference quotients from the definition
   - "does not exist": evaluate both sides, or two paths
   - **numerical cross-check:** `mpmath` at high precision (x = 1e-8, or n = 1e6), for every result
2. **sympy can be wrong.** For limits it was wrong about (n!/nⁿ)^{1/n}. If sympy and the numerical check disagree, work it by hand, then trust the numerical check.
3. Fix every mismatch in the guide. Then write the count into the header: "Every answer was checked with sympy or numerically: about N cases, all pass."
4. For a PYQ, also check that your answer **is one of the printed options**. If it isn't, re-read the question in the PDF: the OCR or your reading is wrong.

---

## Step 5: Completeness checks (before calling it done)

- [ ] Every question in `<Topic>_Questions.md` appears in the guide's PYQ index, with an answer.
- [ ] Every row of the §0 diagnose table points to a section that exists.
- [ ] Every type section has all 7 parts of the pattern card.
- [ ] The fallback ladder is written for this topic, with a method-switch table.
- [ ] The core-subjects section exists. If the topic really doesn't appear in core subjects, the section says so.
- [ ] All five skills are taught, not only rewriting (see "What the student wants", item 5).
- [ ] The mixed practice has an answer key **with methods**.
- [ ] The header has the verification count.
- [ ] No overlap is left in older guides (Step 6).
- [ ] The topic log table at the top of this file is updated.

---

## Step 6: Remove overlap from older guides
If an older guide has a section on this topic (for example limits §9 on continuity):
1. Move any content that isn't already in the new guide into it.
2. Replace the old section with: `See GATE_<Topic>_Complete_Guide.md.`

**Commit:** `Move <topic> material from <old guide> into the <topic> guide`

---

## Step 7: Commit and push after every step
- Commit after Steps 1, 3, 4 (if it changed anything) and 6, and after updating the topic log.
- Run `git pull --rebase --autostash` then `git push` after each commit, so nothing is lost if the session dies.
- Never commit scratchpad files, verification scripts, rendered page images, or videos.
- End every commit message with the attribution line the session's system prompt gives, if it gives one.
