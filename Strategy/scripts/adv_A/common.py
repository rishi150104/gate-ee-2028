"""Shared loaders for the adv_A analyses. Same unit as ocr_text/scripts/pyq_stats.py:
core marks normalised to 85 per paper, multi-session years averaged."""
import json, re, numpy as np, pandas as pd

REPO = r"C:/Users/Prince MSI1/Desktop/New folder/GATE EE"
XP = r"C:/Users/Prince MSI1/AppData/Local/Temp/claude/s/400485186743/scratchpad/agent_xpaper/all_rows.json"
SUBJ = {"Engineering Mathematics": "Maths", "Electric Circuits": "Circuits", "Electrical Machines": "Machines",
        "Signals & Systems": "S&S", "Power Systems": "PS", "Control Systems": "Control",
        "Analog Electronics": "Analog", "Power Electronics": "PE", "Electromagnetic Fields": "EMF",
        "Digital Electronics": "Digital", "Electrical & Electronic Measurements": "Meas"}
HOURS = {"Maths": 90, "Circuits": 90, "S&S": 70, "Control": 70, "Machines": 110, "PS": 100, "PE": 70,
         "Analog": 70, "Digital": 50, "EMF": 45, "Meas": 40}

def load_ee():
    Q = pd.DataFrame(json.load(open(REPO + "/ocr_text/classified.json", encoding="utf-8")))
    Q["mcq"] = Q.text.str.contains(r"\(A\).*\(B\)", regex=True)
    Q["s"] = Q.subject.map(SUBJ)
    Q["t"] = Q.s + ": " + Q.topic
    return Q

def year_matrix(core, col):
    per_set = core.groupby(["year", "set", col]).marks.sum().unstack(fill_value=0)
    per_set = per_set.div(per_set.sum(axis=1), axis=0) * 85
    return per_set.groupby(level="year").mean()

def load_x():
    return pd.DataFrame(json.load(open(XP, encoding="utf-8")))

_junk = re.compile(r"q\.?\s*\d+|\b(ee|ec|in|ce)\s*\d+\s*/\s*\d+|carry (one|two) marks? each|\(\s*[a-d]\s*\)|"
                   r"\(?round(ed)? off to (one|two|three|four|\d) decimal places?\.?\)?|\(?up to (one|two|three|\d) decimal places?\)?|"
                   r"electrical engineering( \(ee\))?|electronics and communication|instrumentation engineering|civil engineering|"
                   r"organi[sz]ing institute:?[^.]{0,30}|page \d+ of \d+|copyright\s*:?|gate \d{4}|"
                   r"correct\s*:\s*\d+\s*wrong\s*:\s*-?[\d.]+|question\s*type\s*:?\s*(mcq|nat|msq)|options\s*:|correct\s*answer\s*:|"
                   r"multiple (choice|select) questions?( \((mcq|msq)\))?|numerical answer type( \(nat\))?|for each wrong answer[^)]*|"
                   r"set \d|main ?paper|\b(iit|iisc) [a-z]+")
def clean(t):
    t = t.lower()
    t = re.split(r"type\s*q\.?\s*no\.?\s*section|section\s*key\s*marks", t)[0]
    t = _junk.sub(" ", t)
    t = re.sub(r"\b(19|20)\d\d\b", " ", t)
    return re.sub(r"\s+", " ", t).strip()
