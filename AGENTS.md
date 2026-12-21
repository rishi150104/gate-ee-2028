# Agent instructions (Claude Code, Antigravity, any coding agent)

GATE EE 2028 study repo. `Revision/<Subject>/` = end-to-end revision sheets; `Strategy/` = `Plans/`, `Study_Methods/`, `PYQ_Analysis/`, `Subjects/<Subject>/` (topic guides + PYQ sets), `Admissions/` (eligibility, cutoffs, seats), `Placements/`, `Careers/` (incl. `PhD/`); `EE/` = PYQ papers, `ocr_text/` = PYQ text + classification,
`Lectures/<Subject>/<Lecture N>/` = one folder per lecture (videos stay local, never commit them).

**Engineering Maths topic guides** ("do the same as limits", "next topic: X"): follow `Strategy/Study_Methods/Topic_Guide_Workflow.md` exactly. Its topic log says what's done and what's next.

**Practising a topic until every question is solvable** ("drill me on X", "practise X"): follow `Strategy/Study_Methods/AI_Practice_Method.md`.

If you were started with a specific task prompt (e.g. by `Lectures/pipeline.py`), just do that task and ignore the workflow below.

## Workflow: "process the new lectures"

Videos are the student's own screen recordings and may contain rewinds (a passage heard twice); the prompts handle this.

A lecture folder is done when it has `transcript.md`, `long_notes.md` and `short_notes.md`. For each lecture folder that is not done, in order:

1. **Transcribe + slide images**: run `python Lectures/pipeline.py --no-ai "<Lecture N>"`.
   It writes `.work/transcript.raw.md` (from the videos, needs the NVIDIA GPU + `~/models/hinglish-ct2`) and `.work/pages/pNN.jpg` (from the PDF).
   If videos or the GPU are not on this machine, the transcript must already exist; the command still extracts the slide images.
2. **Clean transcript** (skip if `transcript.md` exists): follow `Lectures/prompts/clean_transcript.md`, write `transcript.md` in the lecture folder.
   Check: every `[mm:ss]` line and `## Part` heading of `.work/transcript.raw.md` is still there, same order, same timestamps.
3. **Long notes** (skip if `long_notes.md` exists): follow `Lectures/prompts/long_notes.md`, write `.work/long_notes.draft.md`.
4. **Audit**: follow `Lectures/prompts/audit.md`, write `long_notes.md`. It must not be shorter than the draft.
5. **Short notes** (skip if `short_notes.md` exists): follow `Lectures/prompts/short_notes.md`, write `short_notes.md`.
6. **Slides**: run `python Lectures/pipeline.py --no-ai "<Lecture N>"` again; it copies the slide images the notes embed into `slides/`.
7. **Commit and push**: `git add "Lectures/<Subject>/<Lecture N>"`, commit `"<Subject> - <Lecture N>: transcript + notes"`, `git pull --rebase --autostash`, `git push`.

PDF-only lecture (a PDF but no video): skip steps 1-2 except slide extraction, and append `Lectures/prompts/pdf_only.md` to each prompt.

Rules: read every slide image; no Devanagari in any output; keep `[P<part> mm:ss]` / `[slide N]` sources; never commit videos or `.work/`.
Prompt paths inside the prompt files are relative to the lecture folder.
