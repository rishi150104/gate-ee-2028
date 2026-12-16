"""Lecture pipeline: video -> Hinglish transcript -> long notes -> short notes -> git push.

Per lecture folder  Lectures/<Subject>/<Lecture N>/  (videos + notes PDF):
  transcript.md   Hinglish (Roman script), ## Part N, [mm:ss]; misheard terms fixed by AI using the slides
  long_notes.md   exhaustive, 16 fixed categories, every item sourced (Claude, then a coverage audit)
  short_notes.md  revision sheet derived from long_notes.md
  slides/         only the slide images the notes embed (diagrams, waveforms, circuits)
  .work/          gitignored cache: part-K.md, transcript.raw.md, pdf page images, drafts

Every step is skipped when its output exists, so just rerun after any interruption.
To redo a step, delete its output file (e.g. long_notes.md).

A folder with a PDF but no video is "pdf only": no transcription/cleaning, notes come from the
PDF pages alone (prompts/pdf_only.md is appended to each prompt).

Usage:  python pipeline.py                 # every lecture, fully automatic (claude -p)
        python pipeline.py "Lecture 12"    # a subject, a lecture name, or "Subject/Lecture N" (whole names)
        python pipeline.py --no-ai ...     # only transcribe + slide images; then an agent
                                           # (Claude Code / Antigravity) follows AGENTS.md
        python pipeline.py --test
Transcription: Oriserve/Whisper-Hindi2Hinglish-Prime as CTranslate2 (~/models/hinglish-ct2), local GPU.
Notes: `claude -p` on the Claude subscription (ANTHROPIC_API_KEY is stripped so it is never billed).
Prompts: prompts/*.md - edit them to change what the notes contain.
"""
import glob, os, re, shutil, site, subprocess, sys, time
from pathlib import Path

for d in glob.glob(os.path.join(site.getsitepackages()[-1], "nvidia", "*", "bin")):  # CUDA DLLs from pip wheels
    os.add_dll_directory(d); os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]

ROOT = Path(__file__).parent  # = Lectures/
PROMPTS = ROOT / "prompts"
MODEL = Path.home() / "models" / "hinglish-ct2"
VIDEO_EXT = {".mp4", ".mkv", ".webm", ".mov", ".avi"}
_model = None


def ts(sec):
    return f"[{int(sec) // 60:02d}:{int(sec) % 60:02d}]"  # minutes keep counting past 60, e.g. [75:30]


def part_no(name, fallback):
    m = re.search(r"part\s*(\d+)", name, re.I)
    return int(m.group(1)) if m else fallback


def audit_ok(before, after):
    """The audit may only add/fix, never shrink the notes."""
    return len(after) >= len(before)


def write_atomic(path, text):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)  # a killed run never leaves a half-written file


def transcribe(lec, work):
    global _model
    videos = sorted((v for v in lec.iterdir() if v.suffix.lower() in VIDEO_EXT), key=lambda v: v.name.lower())
    parts = sorted((part_no(v.name, i + 1), v) for i, v in enumerate(videos))
    for k, video in parts:
        part_file = work / f"part-{k}.md"
        if part_file.exists():
            continue
        if _model is None:
            from faster_whisper import WhisperModel, BatchedInferencePipeline
            _model = BatchedInferencePipeline(WhisperModel(str(MODEL), device="cuda", compute_type="int8_float16"))
        t = time.time()
        print(f"  transcribing {video.name}", flush=True)
        segs, info = _model.transcribe(str(video), language="en", batch_size=4, chunk_length=15)
        lines = []
        for s in segs:
            if s.text.strip().lower() not in ("", "nan"):  # model emits "nan" on silence
                lines.append(f"{ts(s.start)} {s.text.strip()}")
            print(f"\r    {ts(s.start)} / {ts(info.duration)}", end="", flush=True)
        write_atomic(part_file, "\n".join(lines) + "\n")
        print(f"\n    done in {time.time() - t:.0f}s ({info.duration:.0f}s audio)", flush=True)
    body = [f"# {lec.parent.name} - {lec.name}\n"]
    for k, video in parts:
        body.append(f"## Part {k} ({video.name})\n\n" + (work / f"part-{k}.md").read_text(encoding="utf-8"))
    write_atomic(work / "transcript.raw.md", "\n".join(body))


def skeleton(text):
    """Timestamps and part headings, in order: cleaning must keep these identical."""
    return re.findall(r"^(\[\d+:\d\d\]|## Part .*)", text, re.M)


def pdf_pages(lec, pages):
    import pypdf
    pdfs = sorted(lec.glob("*.pdf"))
    pages.mkdir(parents=True, exist_ok=True)
    for pdf in pdfs:  # usually one notes PDF per lecture
        for i, page in enumerate(pypdf.PdfReader(pdf).pages, 1):
            for j, img in enumerate(page.images):
                stem, ext = pages / f"p{i:02d}{'' if j == 0 else f'-{j}'}", Path(img.name).suffix.lower()
                if ext in (".jpg", ".jpeg", ".png"):
                    stem.with_suffix(ext).write_bytes(img.data)
                else:  # e.g. JPEG 2000 (.jp2) scans: Claude can't read them, so convert
                    img.image.convert("RGB").save(stem.with_suffix(".jpg"), quality=90)
    print(f"  {len(list(pages.iterdir()))} slide images from {len(pdfs)} pdf", flush=True)


def slide_refs(text):
    return set(re.findall(r"\]\(slides/([^)\s]+)\)", text))


def copy_slides(lec):
    """Copy only the slide images the notes embed (.work/pages -> slides/), so git gets just those."""
    refs = set()
    for f in ("long_notes.md", "short_notes.md"):
        if (lec / f).exists():
            refs |= slide_refs((lec / f).read_text(encoding="utf-8"))
    if refs:
        (lec / "slides").mkdir(exist_ok=True)
    for name in sorted(refs):
        src, dst = lec / ".work" / "pages" / name, lec / "slides" / name
        if not dst.exists():
            if src.exists():
                shutil.copy2(src, dst)
            else:
                print(f"  WARNING: notes embed slides/{name} but .work/pages/{name} does not exist", flush=True)


def claude(lec, prompt, target):
    """Run headless Claude Code in the lecture folder; it reads inputs and writes `target` itself."""
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}  # subscription only
    task = (PROMPTS / prompt).read_text(encoding="utf-8")
    if pdf_only(lec):
        task += "\n\n" + (PROMPTS / "pdf_only.md").read_text(encoding="utf-8")
    task += (
        f"\n\nTASK: lecture `{lec.parent.name} / {lec.name}`. Write the result to `{target}` (relative path).")
    t = time.time()
    print(f"  claude: {prompt} -> {target}", flush=True)
    r = subprocess.run(
        [shutil.which("claude"), "-p", "--model", "opus",
         "--setting-sources", "project", "--strict-mcp-config",  # no user hooks/plugins/MCP
         "--no-session-persistence", "--permission-mode", "acceptEdits",
         "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep"],
        input=task, cwd=lec, env=env, capture_output=True, text=True, encoding="utf-8", timeout=3 * 3600)
    out = lec / target
    if r.returncode or not out.exists() or out.stat().st_size < 500:
        sys.exit(f"claude failed on {prompt} (exit {r.returncode}); rerun to retry.\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    print(f"    done in {time.time() - t:.0f}s, {out.stat().st_size // 1024} KB", flush=True)


def git_push(lec):
    def git(*a):
        return subprocess.run(["git", *a], cwd=ROOT, check=True, capture_output=True, text=True).stdout
    rel = str(lec.relative_to(ROOT))
    git("add", "--", rel)
    if not git("diff", "--cached", "--name-only", "--", rel).strip():
        return
    what = "notes from PDF" if pdf_only(lec) else "transcript + notes"
    git("commit", "-m", f"{lec.parent.name} - {lec.name}: {what}", "--", rel)
    git("pull", "--rebase", "--autostash")
    git("push")
    print("  pushed to GitHub", flush=True)


def has_video(lec):
    return any(v.suffix.lower() in VIDEO_EXT for v in lec.iterdir())


def pdf_only(lec):
    """No video and no transcript: notes come from the PDF pages alone (prompts/pdf_only.md)."""
    return not has_video(lec) and not (lec / "transcript.md").exists()


def process(lec, ai=True):
    work = lec / ".work"
    work.mkdir(exist_ok=True)
    print(f"\n== {lec.parent.name} / {lec.name}{' (pdf only)' if pdf_only(lec) else ''}", flush=True)
    raw = work / "transcript.raw.md"
    if not (lec / "transcript.md").exists() and not raw.exists() and not pdf_only(lec):
        transcribe(lec, work)
    if not (work / "pages").exists() and any(lec.glob("*.pdf")):
        pdf_pages(lec, work / "pages")
    if not ai:
        copy_slides(lec)  # rerun after an agent wrote the notes
        return  # an agent (Claude Code / Antigravity) does the rest by following AGENTS.md
    if not (lec / "transcript.md").exists() and not pdf_only(lec):
        claude(lec, "clean_transcript.md", ".work/transcript.clean.md")
        clean = work / "transcript.clean.md"
        if skeleton(clean.read_text(encoding="utf-8")) != skeleton(raw.read_text(encoding="utf-8")):
            sys.exit(f"cleaning changed timestamps/lines; compare {raw} and {clean}, then rerun.")
        clean.replace(lec / "transcript.md")
    if not (lec / "long_notes.md").exists():
        draft, audited = work / "long_notes.draft.md", work / "long_notes.audited.md"
        if not draft.exists():
            claude(lec, "long_notes.md", ".work/long_notes.draft.md")
        audited.unlink(missing_ok=True)
        claude(lec, "audit.md", ".work/long_notes.audited.md")
        before, after = draft.read_text(encoding="utf-8"), audited.read_text(encoding="utf-8")
        if not audit_ok(before, after):
            sys.exit(f"audit made the notes shorter ({len(before)} -> {len(after)} chars); "
                     f"compare {draft} and {audited}, then rerun.")
        audited.replace(lec / "long_notes.md")
    if not (lec / "short_notes.md").exists():
        claude(lec, "short_notes.md", ".work/short_notes.draft.md")
        (work / "short_notes.draft.md").replace(lec / "short_notes.md")
    copy_slides(lec)
    git_push(lec)


def matches(lec, filt):
    """Whole names only: "Lecture 1" must not pick Lecture 12. Accepts subject, lecture, or "Subject/Lecture N"."""
    filt = filt.replace("\\", "/").strip("/")
    return not filt or filt in (lec.name, lec.parent.name, f"{lec.parent.name}/{lec.name}")


def main(filt="", ai=True):
    lectures = sorted(p for p in ROOT.glob("*/*") if p.is_dir() and matches(p, filt)
                      and (has_video(p) or (p / "transcript.md").exists() or any(p.glob("*.pdf"))))
    for lec in lectures:
        process(lec, ai)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--test"]:
        assert ts(65.9) == "[01:05]" and ts(4530) == "[75:30]"
        assert part_no("lec 12 part 2.mp4", 9) == 2 and part_no("Lec 12.mp4", 1) == 1
        assert audit_ok("abc", "abcd") and not audit_ok("abcd", "abc")
        raw = "## Part 1 (a.mp4)\n\n[00:01] icon function\n[01:05] courier"
        assert skeleton(raw) == skeleton(raw.replace("icon", "eigen").replace("courier", "Fourier"))
        assert skeleton(raw) != skeleton(raw.replace("[01:05] courier", "")), "dropped line must fail"
        assert skeleton(raw) == skeleton(raw.replace("[01:05] courier", "[01:05] (replay) Fourier"))
        assert slide_refs("x ![Slide 8: a](slides/p08.jpg)\n![b](slides/p9-1.png) [slide 3]") == {"p08.jpg", "p9-1.png"}
        lec = ROOT / "Engineering Mathematics" / "Lecture 1"
        assert matches(lec, "Lecture 1") and not matches(ROOT / "X" / "Lecture 12", "Lecture 1")
        assert matches(lec, "Engineering Mathematics") and matches(lec, "Engineering Mathematics\\Lecture 1") and matches(lec, "")
        print("ok")
    else:
        main(" ".join(a for a in args if a != "--no-ai"), ai="--no-ai" not in args)
