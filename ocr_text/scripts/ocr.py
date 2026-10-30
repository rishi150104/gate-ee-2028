import sys, glob, os
import pymupdf
from rapidocr_onnxruntime import RapidOCR

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
ocr = RapidOCR()
for f in sorted(glob.glob(os.path.join(src, "*.pdf"))):
    name = os.path.splitext(os.path.basename(f))[0]
    dst = os.path.join(out, name + ".txt")
    if os.path.exists(dst):
        continue
    doc = pymupdf.open(f)
    pages = []
    for i, p in enumerate(doc):
        t = p.get_text()
        alpha = sum(c.isalpha() for c in t)
        # scanned page, or text layer holds only labels over question images -> OCR full render
        if len(t.strip()) < 200 or (p.get_images() and alpha < 600):
            img = p.get_pixmap(dpi=200).tobytes("png")
            res, _ = ocr(img)
            t = "\n".join(r[1] for r in res) if res else ""
        pages.append(f"=== PAGE {i+1} ===\n{t}")
    open(dst, "w", encoding="utf-8").write("\n".join(pages))
    print(name, len(doc), flush=True)
