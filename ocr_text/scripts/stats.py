import json, collections, statistics as st
rows = json.load(open('classified.json', encoding='utf-8'))
for r in rows:  # question type
    t = r['text']
    if 'Question Type : NAT' in t or 'Question Type: NAT' in t: r['qt'] = 'NAT'
    elif r['year'] >= 2024 and 'is/are' in t: r['qt'] = 'MSQ'
    elif '(A)' in t and '(B)' in t or 'Question Type : MCQ' in t: r['qt'] = 'MCQ'
    else: r['qt'] = 'NAT' if r['year'] >= 2014 else 'MCQ'
years = sorted({r['year'] for r in rows})
sets = collections.defaultdict(set)
for r in rows: sets[r['year']].add(r['set'])
tot = {y: sum(r['marks'] for r in rows if r['year'] == y) / len(sets[y]) for y in years}
def per_year(key):
    """marks per year (avg over sets, scaled to 100)"""
    d = collections.defaultdict(lambda: collections.defaultdict(float))
    for r in rows:
        d[r[key] if isinstance(key, str) else key(r)][r['year']] += r['marks'] / len(sets[r['year']]) * 100 / tot[r['year']]
    return d
subj = per_year('subject')
SUBJ = sorted(subj, key=lambda s: -sum(subj[s].values()))
recent = [y for y in years if y >= 2016]
mid = [y for y in years if 2007 <= y <= 2015]
out = {}
out['years'] = years
out['subject_by_year'] = {s: [round(subj[s].get(y, 0), 1) for y in years] for s in SUBJ}
out['subject_summary'] = []
for s in SUBJ:
    a = [subj[s].get(y, 0) for y in years]; r_ = [subj[s].get(y, 0) for y in recent]; m_ = [subj[s].get(y, 0) for y in mid]
    out['subject_summary'].append(dict(s=s, all=round(st.mean(a), 1), recent=round(st.mean(r_), 1), old=round(st.mean(m_), 1),
                                       mn=round(min(r_), 1), mx=round(max(r_), 1), sd=round(st.pstdev(r_), 1),
                                       last3=round(st.mean(subj[s].get(y, 0) for y in (2024, 2025, 2026)), 1)))
top = per_year(lambda r: (r['subject'], r['topic']))
out['topics'] = []
for (s, t), d in top.items():
    if s == 'General Aptitude': continue
    n_all = sum(1 for r in rows if r['subject'] == s and r['topic'] == t)
    n_rec = sum(1 for r in rows if r['subject'] == s and r['topic'] == t and r['year'] in recent)
    yrs_hit = sum(1 for y in recent if d.get(y, 0) > 0)
    out['topics'].append(dict(s=s, t=t, recent=round(st.mean(d.get(y, 0) for y in recent), 2), all=round(st.mean(d.get(y, 0) for y in years), 2),
                              q_all=n_all, q_rec=n_rec, freq=f"{yrs_hit}/{len(recent)}"))
out['topics'].sort(key=lambda x: -x['recent'])
# marks split & qtype (recent)
ms = collections.defaultdict(lambda: [0, 0]); qt = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    if r['year'] in recent:
        ms[r['subject']][r['marks'] - 1] += 1 / len(sets[r['year']])
        qt[r['year']][r['qt']] += 1 / len(sets[r['year']])
out['onetwo'] = {s: [round(v[0] / len(recent), 1), round(v[1] / len(recent), 1)] for s, v in ms.items()}
out['qtype'] = {y: {k: round(v) for k, v in c.items()} for y, c in qt.items()}
out['counts'] = {'questions': len(rows), 'sets': sum(len(v) for v in sets.values()), 'per_set': {s: sum(1 for r in rows if r['set'] == s) for v in sets.values() for s in v}}
json.dump(out, open('stats.json', 'w'), indent=1)
print(f"{'Subject':38}{'All':>6}{'07-15':>7}{'16-26':>7}{'24-26':>7}{'min':>6}{'max':>6}{'sd':>5}")
for x in out['subject_summary']:
    print(f"{x['s']:38}{x['all']:6}{x['old']:7}{x['recent']:7}{x['last3']:7}{x['mn']:6}{x['mx']:6}{x['sd']:5}")
print()
print('by year:', years)
for s in SUBJ: print(f"{s[:22]:22}", ' '.join(f"{v:4.0f}" for v in out['subject_by_year'][s]))
print()
for t in out['topics'][:60]: print(f"{t['recent']:5} {t['all']:5} {t['freq']:>6} q={t['q_all']:3} | {t['s'][:20]:20} | {t['t']}")
print(out['onetwo']); print(out['qtype'])
