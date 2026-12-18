"""Split OCR'd papers into questions: (year, set, qno, marks, section, text) -> questions.json"""
import re, json, os, sys, glob

OCR = sys.argv[1]; OUT = sys.argv[2]
MARK = re.compile(r"(?m)(?:^[ \t]*Q[ \t]*(\.?)[ \t]*(?:No\.?[ \t]*)?|Question\s*Number\s*[:;.]?\s*(?=\d)(\.?))(\d{1,2})(?!\d)")
# Ignore exam-instruction/answer-key noise: start after the first "carry one mark" header if present
HDR = re.compile(r"carr\w*\s*one\s*mark", re.I)


def sets_of(text):
    """Sequential scan: accept Q.n when n == last+1 (gaps <=2 allowed); dotted Q.1 restarts a set."""
    out, cur, last = [], [], 0
    ms = list(MARK.finditer(text))
    for i, m in enumerate(ms):
        n = int(m.group(3))
        dot = m.group(1) or ("Number" in m.group(0))  # "Question Number : N" is a strong marker
        nxt = int(ms[i + 1].group(3)) if i + 1 < len(ms) else 0
        if n == 1 and dot and last >= 10 and nxt in (last + 2, last + 3):
            continue  # OCR misread of Q.11/Q.21 etc. as Q.1
        if n == 1 and dot and last >= 10:
            out.append(cur); cur, last = [], 0
        if last < n <= last + 3 and (dot or n == last + 1):
            cur.append((n, m.start(), m.end())); last = n
    out.append(cur)
    res = []
    for s in out:
        if not s:
            continue
        qs = []
        for i, (n, a, b) in enumerate(s):
            end = s[i + 1][1] if i + 1 < len(s) else min(len(text), b + 3000)
            qs.append((n, re.sub(r"=== PAGE \d+ ===", " ", text[b:end])))
        res.append(qs)
    return res


def marks_section(year, n, kind):
    """kind: 'ga' (GA-only set), 'core' (separately numbered 55-q core), 'all' (unified paper)."""
    if kind == "ga":
        return (1 if n <= 5 else 2), "GA"
    if kind == "core":
        return (1 if n <= 25 else 2), "CORE"
    if year <= 2008:  # 85 questions, Q1-20 1m
        return (1 if n <= 20 else 2), "CORE"
    if year == 2009:
        return (1 if n <= 20 else 2), "CORE"
    if year <= 2013 or year == 2017:  # 2017 put GA at Q56-65
        if n >= 56:
            return (1 if n <= 60 else 2), "GA"
        return (1 if n <= 25 else 2), "CORE"
    if n <= 10:
        return (1 if n <= 5 else 2), "GA"
    return (1 if n <= 35 else 2), "CORE"


rows = []
for f in sorted(glob.glob(os.path.join(OCR, "*.txt"))):
    name = os.path.basename(f)[:-4]
    year = int(name[2:6])
    tag = name[6:] or ""
    text = raw = open(f, encoding="utf-8").read()
    h = HDR.search(text)
    if h:
        text = text[max(0, h.start() - 300):]
    sets = sets_of(text)
    if sum(len(x) for x in sets if len(x) >= 8) < 50:  # instructions mention Q.21..Q.75: restart at the real Q.1
        m2 = re.search(r"carr\w*\s*one\s*mark\s*each\.?\s*\n\s*Q\s*\.?\s*1\b", raw, re.I)
        if m2:
            text = raw[m2.start():]; sets = sets_of(text)
    sizes = [len(s) for s in sets]
    print(name, sizes, file=sys.stderr)
    # assemble logical papers: GA(10)+core(55) pairs, or unified sets (>=55)
    papers, pending_ga = [], None
    for s in sets:
        L = len(s)
        if L < 8:
            continue
        if L <= 12:
            pending_ga = s
            continue
        if L <= 58 and year >= 2014 and max(n for n, _ in s) <= 56:
            p = [("core", n, t) for n, t in s]
            if pending_ga:
                p = [("ga", n, t) for n, t in pending_ga] + p
            papers.append(p); pending_ga = None
        else:
            papers.append([("all", n, t) for n, t in s])
    if year == 2013:
        papers = papers[:1]  # 4 booklet codes of the same paper
    for si, p in enumerate(papers):
        setname = f"{year}{tag}" + (f"-S{si+1}" if len(papers) > 1 else "")
        for kind, n, t in p:
            mk, sec = marks_section(year, n, kind)
            rows.append(dict(year=year, set=setname, q=n, marks=mk, section=sec,
                             text=re.sub(r"\s+", " ", t).strip()[:1500]))
json.dump(rows, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
from collections import Counter
c = Counter(r["set"] for r in rows)
for k in sorted(c):
    print(k, c[k], sum(r["marks"] for r in rows if r["set"] == k))
