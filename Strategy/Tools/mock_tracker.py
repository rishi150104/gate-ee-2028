"""C1. Bayesian local-linear-trend (Kalman) tracker of true GATE ability from full mocks.

Unit of ability: AVERAGE-YEAR MARKS (marks that give the same GATE score in a 2022-26 average paper).
  * Official paper as a mock (paper = 2023, 2024, ...): raw -> that year's score (Mq/Mt formula) -> avg-year marks.
  * Commercial mock (paper empty): raw + offset_source, offset estimated in the filter (prior N(5, 3^2), A:).
State: [ability L, learning rate T (marks/week, damped), offset per commercial source].

CSV (mock_template.csv): date,source,raw_marks,paper
  date YYYY-MM-DD; source free text (e.g. GATE2024, MadeEasy, ACE); raw_marks after negative marking;
  paper = GATE year if the mock IS that official paper, else blank.

Usage: py -3.13 mock_tracker.py mocks.csv [--ews 1|0] [--diff_sd 4.5] [--mqmt 2027=26.0,70.0]
       py -3.13 mock_tracker.py            (synthetic demo + self-check)
"""
import argparse, datetime as dt, re, sys
import numpy as np, pandas as pd
import gate_tables as gt

# ---- A: assumptions (all overridable via kwargs of track()) ----
PRIOR = dict(L0=45.0, L0_sd=15.0,          # A: ability at first mock, vague
             T0=0.30, T0_sd=0.30,          # A: learning ~0.3 avg-year marks/week (~15/yr) at the start
             off0=5.0, off_sd=3.0,         # A: commercial series under-score by ~5 (stronger takers, harder papers)
             qL=0.6, qT=0.03, phi=0.98,    # A: level RW sd/sqrt(wk); trend RW sd; trend damping/week (half-life ~34 wk)
             exam_shift=-1.0)              # A: exam-day pressure vs mock conditions (marks)
DIFF_SD = 4.5                               # A: sd of mock-to-mock differences 4-5 -> per-mock noise = DIFF_SD/sqrt(2)


def observations(df, mqmt=None):
    """Return list of (date, y_avg_marks, source or None for calibrated)."""
    obs = []
    for _, r in df.iterrows():
        d = pd.to_datetime(r["date"]).date(); raw = float(r["raw_marks"])
        paper = r.get("paper", "")
        if pd.notna(paper) and str(paper).strip() not in ("", "nan"):
            yr = int(re.search(r"(20\d\d)", str(paper)).group(1))
            table = dict(gt.MQMT, **(mqmt or {}))
            if yr not in table:
                sys.exit(f"paper {yr}: Mq/Mt unknown, pass --mqmt {yr}=Mq,Mt (from that year's GATE report)")
            obs.append((d, float(gt.s2m(gt.raw_to_score(raw, yr, table))), None))
        else:
            obs.append((d, raw, str(r["source"]).strip()))
    return sorted(obs, key=lambda o: o[0])


def track(obs, diff_sd=DIFF_SD, **kw):
    p = dict(PRIOR, **kw); sig = diff_sd / np.sqrt(2)
    srcs = sorted({s for _, _, s in obs if s is not None}); k = 2 + len(srcs)
    x = np.zeros(k); P = np.zeros((k, k))
    x[0], x[1] = p["L0"], p["T0"]; P[0, 0], P[1, 1] = p["L0_sd"] ** 2, p["T0_sd"] ** 2
    for i in range(len(srcs)): x[2 + i] = p["off0"]; P[2 + i, 2 + i] = p["off_sd"] ** 2
    t_prev, hist = obs[0][0], []

    def predict(x, P, weeks):
        F = np.eye(k); ph = p["phi"] ** weeks
        F[0, 1] = (1 - ph) / (1 - p["phi"]); F[1, 1] = ph
        Q = np.zeros((k, k)); Q[0, 0] = p["qL"] ** 2 * weeks; Q[1, 1] = p["qT"] ** 2 * weeks
        return F @ x, F @ P @ F.T + Q
    for d, y, s in obs:
        x, P = predict(x, P, (d - t_prev).days / 7); t_prev = d
        H = np.zeros(k); H[0] = 1
        if s is not None: H[2 + srcs.index(s)] = -1.0   # commercial: y + offset = L  ->  y = L - offset
        S = H @ P @ H + sig ** 2; K = P @ H / S
        x = x + K * (y - H @ x); P = P - np.outer(K, H @ P)
        hist.append((d, y, s, x[0], np.sqrt(P[0, 0])))
    return dict(x=x, P=P, srcs=srcs, last=t_prev, hist=hist, sig=sig, predict=predict, p=p)


def forecast(st, exam=gt.EXAM_DATE, ews=True, n=40000, seed=1):
    rng = np.random.default_rng(seed)
    x, P = st["predict"](st["x"], st["P"], (exam - st["last"]).days / 7)
    mu = x[0] + st["p"]["exam_shift"]; sd = np.sqrt(P[0, 0] + st["sig"] ** 2)
    m = np.clip(rng.normal(mu, sd, n), 0, 100)
    s = gt.m2s(m); air = gt.score_to_air_random_year(s, rng)
    return dict(now=(st["x"][0], np.sqrt(st["P"][0, 0])), trend=st["x"][1], exam_mu=mu, exam_sd=sd,
                p60=(m >= 60).mean(), p65=(m >= 65).mean(), p70=(m >= 70).mean(),
                air=np.percentile(air, [10, 50, 90]), seat_ews=gt.seat_probs(s, rng, True), seat_gen=gt.seat_probs(s, rng, False),
                offsets={src: (st["x"][2 + i], np.sqrt(st["P"][2 + i, 2 + i])) for i, src in enumerate(st["srcs"])})


def report(f):
    L, Lsd = f["now"]
    print(f"Current ability: {L:.1f} avg-year marks, 90% band {L - 1.645 * Lsd:.1f}-{L + 1.645 * Lsd:.1f}; "
          f"learning rate {f['trend']:+.2f} marks/week")
    for src, (o, osd) in f["offsets"].items(): print(f"  offset {src}: {o:+.1f} (sd {osd:.1f}) marks")
    print(f"Exam-day forecast ({gt.EXAM_DATE}): mean {f['exam_mu']:.1f}, sd {f['exam_sd']:.1f} -> "
          f"P(>=60) {f['p60']:.2f}  P(>=65) {f['p65']:.2f}  P(>=70) {f['p70']:.2f}")
    a = f["air"]; print(f"Implied AIR: median {a[1]:.0f}, P10-P90 {a[0]:.0f}-{a[2]:.0f}")
    print(f"{'P(seat, last round)':32s} {'EWS':>5s} {'GEN':>5s}")
    for c in f["seat_ews"]: print(f"{c:32s} {f['seat_ews'][c]:5.2f} {f['seat_gen'][c]:5.2f}")


def demo():
    rng = np.random.default_rng(3)
    # synthetic: true ability rises 40 -> ~72 (concave), 26 mocks Jun 2027 - Jan 2028, MadeEasy offset 6
    dates = [dt.date(2027, 6, 1) + dt.timedelta(days=int(d)) for d in np.sort(rng.choice(np.arange(0, 245), 26, replace=False))]
    true = lambda d: 40 + 32 * (1 - np.exp(-(d - dt.date(2027, 6, 1)).days / 150))
    rows = []
    for i, d in enumerate(dates):
        y = true(d) + rng.normal(0, DIFF_SD / np.sqrt(2))
        if i % 4 == 3:   # every 4th mock = official paper; invert avg-year marks -> raw for that year
            yr = [2023, 2024, 2025, 2022][i % 16 // 4]; mq, mt = gt.MQMT[yr]
            raw = mq + (float(gt.m2s(y)) - 350) * (mt - mq) / 550; rows.append((d, f"GATE{yr}", round(raw, 2), yr))
        else: rows.append((d, "MadeEasy", round(y - 6, 2), ""))
    df = pd.DataFrame(rows, columns=["date", "source", "raw_marks", "paper"])
    st = track(observations(df)); f = forecast(st); report(f)
    L, Lsd = f["now"]; tv = true(dates[-1]); o = f["offsets"]["MadeEasy"][0]
    assert abs(L - tv) < 1.645 * Lsd + 1, (L, tv, Lsd)
    assert abs(o - 6) < 3, o
    assert f["p60"] >= f["p65"] >= f["p70"]
    assert all(f["seat_ews"][c] >= f["seat_gen"][c] - 0.02 for c in f["seat_ews"])
    # coverage check of the 90% band over 60 synthetic runs (should be roughly >= 0.8)
    hit = 0
    for s in range(60):
        r = np.random.default_rng(100 + s); obs = []
        for d in dates:
            obs.append((d, true(d) - 6 + r.normal(0, DIFF_SD / np.sqrt(2)), "X") if r.random() < .7 else (d, true(d) + r.normal(0, DIFF_SD / np.sqrt(2)), None))
        z = track(obs); hit += abs(z["x"][0] - true(dates[-1])) < 1.645 * np.sqrt(z["P"][0, 0])
    print(f"90% band coverage on 60 synthetic runs: {hit / 60:.2f}")
    assert hit / 60 >= 0.75
    print("mock_tracker self-check OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--ews", type=int, default=1)
    ap.add_argument("--diff_sd", type=float, default=DIFF_SD); ap.add_argument("--mqmt", action="append", default=[])
    a = ap.parse_args()
    if not a.csv: demo(); sys.exit()
    mq = {int(k): tuple(map(float, v.split(","))) for k, v in (s.split("=") for s in a.mqmt)}
    f = forecast(track(observations(pd.read_csv(a.csv), mq), a.diff_sd)); report(f)
    if not a.ews: print("(--ews 0: use the GEN column; EWS lost if family income incl. your salary >= 8 L)")
