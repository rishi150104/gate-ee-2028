"""C4. Bayesian video pace (gamma-Poisson with hours as exposure) -> finish-date distribution and triage size.

  videos in week w ~ Poisson(lambda * hours_w),  lambda = videos per GATE hour
  prior lambda ~ Gamma(a0, b0): mean 16 videos / 30 h (Video_Course_Plan), weight = 3 planned weeks (90 h) (A:)
  posterior Gamma(a0 + sum videos, b0 + sum hours)  (conjugate)
Future weeks: hours from the proj.py schedule (26 h to 3 Jan, 20 h to 31 Mar, 24 h to 9 May 2027, then 30 h),
week-to-week utilisation noise sd 0.15 and 6% lost weeks at 30% (A:, from proj.py). Rows without hours use the schedule.

CSV (pace_template.csv): week_start,videos,hours     (one row per week; hours = GATE hours that week, may be blank)

Usage: py -3.13 pace.py pace.csv [--done 15]   (--done = videos finished BEFORE the first logged week) [--deadline 2027-10-31] [--p 0.8] [--lost 0.06] [--hours 30]
       py -3.13 pace.py              (synthetic demo + self-check)
"""
import argparse, datetime as dt, sys
import numpy as np, pandas as pd

TOTAL = 634; PLAN_WK, PLAN_H = 16, 30; PRIOR_H = 90.0
START = dt.date(2026, 12, 21)


def sched_hours(d, flat=None):
    if flat: return flat
    if d < dt.date(2027, 1, 4): return 26
    if d < dt.date(2027, 4, 1): return 20
    if d < dt.date(2027, 5, 10): return 24
    return 30


def posterior(df):
    h = [r.hours if pd.notna(r.hours) else sched_hours(pd.to_datetime(r.week_start).date()) for r in df.itertuples()]
    a0 = PLAN_WK / PLAN_H * PRIOR_H
    return a0 + df.videos.sum(), PRIOR_H + float(np.sum(h))


def simulate(a, b, remaining, start, n=20000, weeks=160, lost=0.06, flat=None, seed=0):
    rng = np.random.default_rng(seed)
    lam = rng.gamma(a, 1 / b, n)[:, None]
    hrs = np.array([sched_hours(start + dt.timedelta(7 * w), flat) for w in range(weeks)])[None, :]
    u = rng.gamma(1 / .15 ** 2, .15 ** 2, (n, weeks)) * np.where(rng.random((n, weeks)) < lost, .3, 1)
    cum = np.cumsum(rng.poisson(lam * hrs * u), 1)
    return cum   # videos finished by end of each future week, per path


def finish_weeks(cum, remaining):
    w = np.argmax(cum >= remaining, 1).astype(float); w[cum[:, -1] < remaining] = np.inf
    return w


def p_by(cum, remaining, start, deadline):
    wk = (deadline - start).days // 7
    return float(np.mean(cum[:, wk - 1] >= remaining)) if wk >= 1 else 0.0


def triage(cum, remaining, start, deadline, p=0.8, step=5):
    for k in range(0, remaining, step):
        if p_by(cum, remaining - k, start, deadline) >= p: return k
    return remaining


def run(df, done, deadline, p=0.8, lost=0.06, flat=None):
    a, b = posterior(df)
    start = (pd.to_datetime(df.week_start).max().date() + dt.timedelta(7)) if len(df) else START
    rem = TOTAL - done - int(df.videos.sum()); cum = simulate(a, b, rem, start, lost=lost, flat=flat)
    w = finish_weeks(cum, rem)
    q = np.percentile(w, [10, 50, 90])
    date = lambda x: "never (>160 wk)" if not np.isfinite(x) else (start + dt.timedelta(7 * (int(x) + 1))).isoformat()
    k = triage(cum, rem, start, deadline, p)
    res = dict(rate=a / b, rate_sd=np.sqrt(a) / b, per_week30=a / b * 30, p_deadline=p_by(cum, rem, start, deadline),
               P10=date(q[0]), P50=date(q[1]), P90=date(q[2]), triage=k, start=start)
    print(f"Posterior pace: {res['rate']:.3f} videos/GATE-hour (sd {res['rate_sd']:.3f}) = {res['per_week30']:.1f}/week at 30 h "
          f"(plan prior 16.0)")
    print(f"Remaining {rem} videos from {start}: finish P10 {res['P10']}, P50 {res['P50']}, P90 {res['P90']}")
    print(f"P(finish by {deadline}) = {res['p_deadline']:.2f}")
    print(f"Triage to reach P >= {p}: skip {k} videos (or skim ~{min(2 * k, rem)} at 2x, each costing half a video)")
    for kk in (0, 50, 100, 150, 200):
        print(f"  skip {kk:3d}: P(by deadline) {p_by(cum, rem - kk, start, deadline):.2f}")
    return res


def demo():
    rng = np.random.default_rng(2)
    weeks = [START + dt.timedelta(7 * i) for i in range(10)]
    hrs = rng.uniform(14, 22, 10).round(1); vids = rng.poisson(0.33 * hrs)
    df = pd.DataFrame(dict(week_start=weeks, videos=vids, hours=hrs))
    r = run(df, 15, dt.date(2027, 10, 31))
    mle = vids.sum() / hrs.sum()
    assert min(mle, 16 / 30) < r["rate"] < max(mle, 16 / 30)                  # shrinkage between data and plan
    rem = 619 - int(vids.sum()); a, b = posterior(df); cum = simulate(a, b, rem, r["start"])
    ps = [p_by(cum, rem - k, r["start"], dt.date(2027, 10, 31)) for k in range(0, 300, 25)]
    assert all(np.diff(ps) >= 0)                                                 # more triage never hurts
    assert p_by(cum, rem - r["triage"], r["start"], dt.date(2027, 10, 31)) >= 0.8
    assert abs(posterior(df.iloc[:0])[0] / posterior(df.iloc[:0])[1] - 16 / 30) < 1e-12  # no data -> prior
    print("pace self-check OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--done", type=int, default=15)
    ap.add_argument("--deadline", default="2027-10-31"); ap.add_argument("--p", type=float, default=0.8)
    ap.add_argument("--lost", type=float, default=0.06); ap.add_argument("--hours", type=float)
    a = ap.parse_args()
    if not a.csv: demo(); sys.exit()
    run(pd.read_csv(a.csv), a.done, pd.Timestamp(a.deadline).date(), a.p, a.lost, a.hours)
