# Writes ../Strategy/Subjects/Electric_Circuits/Electric_Circuits.md from classified.json (run from ocr_text/)
import json,re,collections
d=[q for q in json.load(open('classified.json',encoding='utf-8')) if q['subject']=='Electric Circuits']
by=collections.defaultdict(list)
for q in d: by[q['topic']].append(q)
out=["# Electric Circuits — GATE EE PYQs (2007–2026)\n",f"{len(d)} questions, grouped by topic, oldest first. Text is from OCR of the papers — check the original PDF in `EE/` when a figure or symbol looks garbled.\n"]
for t in sorted(by,key=lambda t:-len(by[t])):
    out.append(f"\n## {t} ({len(by[t])})\n")
    for q in sorted(by[t],key=lambda q:(q['year'],q['set'],q['q'])):
        txt=re.sub(r'\s*(\([A-D]\))\s*',r'\n- \1 ',q['text'].strip())
        out.append(f"### GATE {q['set']} · Q{q['q']} · {q['marks']} mark{'s'*(q['marks']>1)}\n\n{txt}\n")
open('../Strategy/Subjects/Electric_Circuits/Electric_Circuits.md','w',encoding='utf-8').write('\n'.join(out))
print(len(d),{t:len(v) for t,v in by.items()})
