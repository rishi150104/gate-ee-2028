"""Shared loader for adv_E: core EE questions with the microtopic labels of xpaper/micro.py."""
import json, re, pandas as pd

R = "C:/Users/Prince MSI1/Desktop/New folder/GATE EE/ocr_text/"
SUBJ = {"Engineering Mathematics": "Maths", "Electric Circuits": "Circuits", "Electrical Machines": "Machines",
        "Signals & Systems": "S&S", "Power Systems": "PS", "Control Systems": "Control",
        "Analog Electronics": "Analog", "Power Electronics": "PE", "Electromagnetic Fields": "EMF",
        "Digital Electronics": "Digital", "Electrical & Electronic Measurements": "Meas"}
OTHER = "Other / mixed"

src = open(R + "scripts/microtopics.py", encoding="utf-8").read()
ns = {}; exec(src[:src.index("norm = lambda")], ns); M = ns["M"]   # same keyword table as micro.py
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
words = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower())
def match(kws, n, w): return any(re.search(rf"\b{k}\b", w) if len(k) < 5 else k in n for k in map(norm, kws) if k)

def load():
    rows = json.load(open(R + "classified.json", encoding="utf-8"))
    for r in rows:
        n, w = norm(r["text"][:900]), words(r["text"][:900])
        r["micro"] = next((mt for mt, kws in M.get(r["subject"], {}).get(r["topic"], []) if match(kws, n, w)), OTHER)
    Q = pd.DataFrame(rows)
    Q["s"] = Q.subject.map(SUBJ).fillna("GA")
    Q["t"] = Q.s + ": " + Q.topic
    Q["m"] = Q.s + ": " + Q.micro
    Q["mcq"] = Q.text.str.contains(r"\(A\).*\(B\)", regex=True)
    return Q

def bh(p):
    """Benjamini-Hochberg q-values."""
    import numpy as np
    p = np.asarray(p, float); o = np.argsort(p); n = len(p)
    q = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    out = np.empty(n); out[o] = np.minimum(q, 1); return out
