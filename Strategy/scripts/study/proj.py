import numpy as np, datetime as dt
start=dt.date(2026,12,21); TOTAL=634
def hours(d, scen):
    # nominal GATE hours/week by calendar window
    if d<dt.date(2027,1,4): h=26           # year-end, job still on
    elif d<dt.date(2027,4,1): h=scen['switch']  # AI-job prep/interviews
    elif d<dt.date(2027,5,10): h=scen['onboard']
    else: h=scen['steady']
    return h
def run(done,scen,rng=None,util=0.9,vh=1.5,prac=0.2):
    n=done; d=start; w=0
    while n<TOTAL:
        h=hours(d,scen)
        u = util if rng is None else np.clip(rng.normal(util,0.12),0.3,1.05)
        if rng is not None and rng.random()<0.06: u*=0.3   # sick/festival/crunch week
        n+=h*u*(1-prac)/vh; d+=dt.timedelta(7); w+=1
    return d
base=dict(switch=20,onboard=24,steady=30)
plan=dict(switch=30,onboard=30,steady=30)
for name,sc in [('plan-as-written',plan),('with AI switch',base)]:
  for done in (9,21):
    for util in (1.0,0.9,0.8):
      print(name,done,util,run(done,sc,util=util))
rng=np.random.default_rng(1)
for done in (9,21):
  for vh in (1.5,1.75):
    ds=sorted(run(done,base,rng,vh=vh) for _ in range(5000))
    tgt=dt.date(2027,9,15); late=dt.date(2027,10,15)
    print('MC done',done,'h/video',vh,'P10',ds[500],'P50',ds[2500],'P90',ds[4500],
      'P(>15Sep)',np.mean([x>tgt for x in ds]),'P(>15Oct)',np.mean([x>late for x in ds]))
# required pace
wk=(dt.date(2027,9,15)-start).days/7
for done in (9,21): print('required/wk to 15 Sep',(TOTAL-done)/wk, 'weeks',wk)
# total hours
print('video hours',TOTAL*1.5, TOTAL*1.75)
# capacity hours Dec21->Sep15 with switch
d=start;H=0
while d<dt.date(2027,9,15): H+=hours(d,base)*0.9; d+=dt.timedelta(7)
print('cap hours to 15 Sep',H,'video-capacity',H*0.8/1.5)
