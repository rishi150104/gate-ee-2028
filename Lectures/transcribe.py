"""Transcribe lecture videos to Hinglish (Roman script) with [mm:ss] timestamps.

Lectures/<Subject>/Lecture N/*.mp4  ->  Lectures/transcripts/<subject>/lecture-NN/transcript.md
Each video part is cached as part-K.md, so a rerun skips finished parts (resumable).

Usage:  python transcribe.py            # all lectures
        python transcribe.py "Lecture 12"   # only folders whose path contains this
Model:  Oriserve/Whisper-Hindi2Hinglish-Prime converted to CTranslate2 (int8_float16).
"""
import glob, os, re, site, sys, time
from pathlib import Path

for d in glob.glob(os.path.join(site.getsitepackages()[-1], "nvidia", "*", "bin")):  # CUDA DLLs from pip wheels
    os.add_dll_directory(d); os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]

ROOT = Path(__file__).parent  # = Lectures/
MODEL = Path.home() / "models" / "hinglish-ct2"
VIDEO_EXT = {".mp4", ".mkv", ".webm", ".mov", ".avi"}
SUBJECT_SLUG = {"Electric Circuits": "circuits"}  # add subjects here; others are auto-slugged


def ts(sec):
    return f"[{int(sec) // 60:02d}:{int(sec) % 60:02d}]"  # minutes keep counting past 60, e.g. [75:30]


def part_no(name, fallback):
    m = re.search(r"part\s*(\d+)", name, re.I)
    return int(m.group(1)) if m else fallback


def main(filt=""):
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    model = None
    for lec_dir in sorted(p for p in ROOT.glob("*/*") if p.is_dir() and p.parent.name != "transcripts" and filt in str(p)):
        videos = sorted((v for v in lec_dir.iterdir() if v.suffix.lower() in VIDEO_EXT), key=lambda v: v.name.lower())
        if not videos:
            continue
        subject = lec_dir.parent.name
        slug = SUBJECT_SLUG.get(subject) or re.sub(r"\W+", "-", subject.lower()).strip("-")
        num = re.search(r"\d+", lec_dir.name)
        out_dir = ROOT / "transcripts" / slug / (f"lecture-{int(num.group()):02d}" if num else lec_dir.name)
        out_dir.mkdir(parents=True, exist_ok=True)
        parts = sorted((part_no(v.name, i + 1), v) for i, v in enumerate(videos))

        for k, video in parts:
            part_file = out_dir / f"part-{k}.md"
            if part_file.exists():
                print(f"skip  {video.name} (done)")
                continue
            if model is None:
                model = BatchedInferencePipeline(WhisperModel(str(MODEL), device="cuda", compute_type="int8_float16"))
            t = time.time()
            print(f"start {video.name}", flush=True)
            segs, info = model.transcribe(str(video), language="en", batch_size=4, chunk_length=15)
            lines = []
            for s in segs:
                if s.text.strip().lower() not in ("", "nan"):  # model emits "nan" on silence
                    lines.append(f"{ts(s.start)} {s.text.strip()}")
                print(f"\r  {ts(s.start)} / {ts(info.duration)}", end="", flush=True)
            tmp = part_file.with_suffix(".tmp")
            tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
            tmp.replace(part_file)  # atomic: a killed run never leaves a half-written part
            print(f"\ndone  {video.name}: {time.time() - t:.0f}s for {info.duration:.0f}s audio", flush=True)

        body = [f"# {subject} - {lec_dir.name}\n"]
        for k, video in parts:
            body.append(f"## Part {k} ({video.name})\n\n" + (out_dir / f"part-{k}.md").read_text(encoding="utf-8"))
        (out_dir / "transcript.md").write_text("\n".join(body), encoding="utf-8")
        print(f"wrote {out_dir / 'transcript.md'}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        assert ts(65.9) == "[01:05]" and ts(4530) == "[75:30]"
        assert part_no("lec 12 part 2.mp4", 9) == 2 and part_no("Lec 12.mp4", 1) == 1
        print("ok")
    else:
        main(" ".join(sys.argv[1:]))
