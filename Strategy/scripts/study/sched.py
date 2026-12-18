import datetime as dt
# (start, end_exclusive, gate_hours, video_share)
P=[("P1",dt.date(2026,12,21),dt.date(2027,1,11),28,0.80),
   ("P2",dt.date(2027,1,11),dt.date(2027,3,29),17,0.70),
   ("P3",dt.date(2027,3,29),dt.date(2027,5,10),22,0.80),
   ("P4",dt.date(2027,5,10),dt.date(2027,9,27),30,0.78),
   ("P5",dt.date(2027,9,27),dt.date(2027,11,1),30,0.60)]
U=0.9
for done in (9,21):
  n=done; out=[]
  for name,a,b,h,s in P:
    wk=(b-a).days/7; v=wk*h*U*s/1.5; n+=v; out.append((name,round(wk,1),round(v),round(n)))
  print(done,out)
tot=sum((b-a).days/7*h*U for _,a,b,h,_ in P); print('GATE hours to 31 Oct',round(tot))
# full timeline hours to exam
extra=[(dt.date(2027,11,1),dt.date(2028,1,3),30),(dt.date(2028,1,3),dt.date(2028,1,17),30),(dt.date(2028,1,17),dt.date(2028,2,5),50)]
print('Nov->exam hours',round(sum((b-a).days/7*h*U for a,b,h in extra)))
print(dt.date(2028,2,5).strftime('%A'), dt.date(2027,3,29).strftime('%A'))
