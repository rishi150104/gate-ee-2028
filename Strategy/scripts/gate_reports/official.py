# Data transcribed from the official GATE 2023/2024/2025 Statistical & Performance Reports (EE rows).
import numpy as np
Y=[2023,2024,2025,2026]
INFO={ # reg, app, qual, Mt, mean, sd, Mq(gen,ews/obc,sc), topper, lowest
2023:dict(reg=58342,app=55292,qual=6213,Mt=57.24,mean=9.09,sd=10.90,Mq=(25,22.5,16.6),top=66,low=-10.67),
2024:dict(reg=73728,app=59599,qual=12596,Mt=67.48,mean=16.18,sd=9.55,Mq=(25.7,23.1,17.1),top=77,low=-8.33),
2025:dict(reg=83355,app=67701,qual=11902,Mt=71.55,mean=14.3,sd=10.69,Mq=(25,22.5,16.6),top=81.67,low=-15.67),
2026:dict(reg=81947,app=65801,qual=13726,Mt=75.45,mean=16.62,sd=11.16,Mq=(27.7,24.9,18.4),top=92,low=-18.67)}
CAT={ # registered, appeared, qualified
2023:dict(GEN=(19923,14888,1686),EWS=(4776,3986,585),OBC=(27262,22144,2356),SC=(13199,10221,1154),ST=(5201,4053,432)),
2024:dict(GEN=(21292,16517,2912),EWS=(5009,4272,1031),OBC=(27993,23302,4522),SC=(13866,11052,3046),ST=(5568,4456,1085)),
2025:dict(GEN=(21651,16670,2931),EWS=(6342,5418,1124),OBC=(33903,28405,4510),SC=(15458,12345,2491),ST=(6001,4863,846)),
2026:dict(GEN=(21078,16130,3179),EWS=(6242,5334,1182),OBC=(33573,27908,5259),SC=(15159,11766,3054),ST=(5895,4663,1052))}
# appeared, marks bins: <0,[0,10),[10,20),...,[90,100]
MK={2023:[3595,26932,17179,5283,1682,512,97,12,0,0,0],
    2024:[620,14378,28160,11467,3391,1133,351,85,14,0,0],
    2025:[5263,25312,23161,8679,3172,1329,575,171,38,1,0],
    2026:[1763,16464,27282,12743,4789,1890,643,168,47,10,2]}
# qualified, by category, score bins: <0,[0,100),...,[900,1000]
SQ={2023:dict(GEN=[0,0,0,11,466,593,316,168,87,36,9],EWS=[0,0,0,1,242,174,90,45,26,6,1],OBC=[0,0,0,13,1096,670,352,148,55,15,7],SC=[0,0,0,717,257,115,41,17,5,1,1],ST=[0,0,0,241,101,46,24,13,2,3,2]),
    2024:dict(GEN=[0,0,0,26,951,1084,433,254,110,40,14],EWS=[0,0,0,4,502,294,144,61,18,4,4],OBC=[0,0,0,30,2356,1270,522,232,81,27,4],SC=[0,0,0,1672,962,300,73,27,9,3,0],ST=[0,0,0,605,338,86,28,19,6,2,1]),
    2025:dict(GEN=[0,0,0,13,876,1026,546,276,129,48,17],EWS=[0,0,0,2,508,322,192,59,29,11,1],OBC=[0,0,0,18,2106,1256,644,310,134,37,5],SC=[0,0,0,1091,943,289,113,40,12,3,0],ST=[0,0,0,401,294,99,32,14,5,1,0]),
    2026:dict(GEN=[0,0,0,22,907,1265,592,248,99,35,11],EWS=[0,0,0,3,561,380,160,53,17,8,0],OBC=[0,0,0,24,2608,1592,678,264,67,18,8],SC=[0,0,0,1365,1132,388,114,42,8,2,3],ST=[0,0,0,515,352,122,43,9,7,2,2])}
# qualified, by category, marks bins [11,20),[20,30),...,[90,100]
MQc={2023:dict(GEN=[7,758,629,236,50,6,0,0,0],EWS=[1,322,189,61,12,0,0,0,0]),
     2024:dict(GEN=[12,1026,1233,418,169,47,7,0,0],EWS=[1,524,336,133,29,6,2,0,0]),
     2025:dict(GEN=[10,1000,1094,486,236,79,26,0,0],EWS=[1,554,349,148,53,18,1,0,0]),
     2026:dict(GEN=[10,504,1584,700,270,83,23,5,0],EWS=[1,449,470,187,50,19,6,0,0])}
# official rank ranges by score bin (start,end): 200-300 ... 900-1000
RK={2023:[(5908,11360),(3069,5682),(1471,2946),(648,1417),(257,622),(82,239),(21,78),(1,19)],
    2024:[(12834,21862),(5151,12331),(2117,4975),(917,2044),(324,885),(100,316),(24,92),(1,22)],
    2025:[(12647,19014),(5651,12184),(2659,5473),(1132,2586),(433,1096),(124,415),(24,116),(1,23)],
    2026:[(14498,22413),(6238,14021),(2491,6054),(904,2410),(288,871),(90,278),(25,88),(1,23)]}
GENDER={2024:dict(M=(52716,42616,10569),F=(21005,16978,2025)),2025:dict(M=(58761,47430,10037),F=(24586,20264,1865)),2026:dict(M=(56857,45350,11412),F=(25083,20447,2313))}
def score(m,y):
    mq=INFO[y]['Mq'][0]; mt=INFO[y]['Mt']; return np.minimum(1000,350+550*(m-mq)/(mt-mq))
def marks(s,y):
    mq=INFO[y]['Mq'][0]; mt=INFO[y]['Mt']; return mq+(s-350)*(mt-mq)/550

out=[]; P=out.append
P("## A. Headline numbers (EE)")
P("| Year | Registered | Appeared | Turn-out | Qualified | Qual. % | Mean marks | SD | Mt (top 0.1%) | Topper | Mt/mean |")
P("|---|---|---|---|---|---|---|---|---|---|---|")
for y in Y:
    d=INFO[y]; P(f"| {y} | {d['reg']:,} | {d['app']:,} | {d['app']/d['reg']:.0%} | {d['qual']:,} | {d['qual']/d['app']:.1%} | {d['mean']} | {d['sd']} | {d['Mt']} | {d['top']} | {d['Mt']/d['mean']:.1f}× |")

P("\n## B. Official score → AIR (rank ranges per 100-point score band)")
P("Interpolated AIR at score s (log-linear between band edges):")
def air_at(s,y):
    # band k covers [200+100k, 300+100k): starting rank at top edge, ending at bottom
    xs=[];ys=[]
    for k,(a,b) in enumerate(RK[y]):
        lo=200+100*k; hi=lo+100
        xs+= [lo,hi]; ys+=[b,a]
    xs=np.array(xs);ys=np.log(np.array(ys,float))
    o=np.argsort(xs); return float(np.exp(np.interp(s,xs[o],ys[o])))
P("| Score | " + " | ".join(str(y) for y in Y)+" | Mean | Marks needed 2023/24/25/26 |")
P("|---|---|---|---|---|---|---|")
for s in [950,900,850,800,750,700,650,600,550,500,400]:
    a=[air_at(s,y) for y in Y]
    P(f"| {s} | " + " | ".join(f"{x:,.0f}" for x in a)+f" | {np.exp(np.mean(np.log(a))):,.0f} | "+" / ".join(f"{marks(s,y):.1f}" for y in Y)+" |")

P("\n## C. Marks → AIR from the official marks histogram (appeared candidates)")
P("Candidates at or above x marks (exact at bin edges; log-interpolated inside):")
edges=np.array([0,10,20,30,40,50,60,70,80,90,100])
def above(m,y):
    c=np.array(MK[y][1:],float); tail=np.array([c[i:].sum() for i in range(len(c))]+[0.0])
    t=np.maximum(tail,0.5); return float(np.exp(np.interp(m,edges,np.log(t))))
P("| Marks ≥ | "+" | ".join(str(y) for y in Y)+" |"); P("|---|---|---|---|---|")
for m in [80,75,70,65,60,55,50,45,40,30,25]:
    P(f"| {m} | "+" | ".join(f"{above(m,y):,.0f} ({above(m,y)/INFO[y]['app']:.2%})" for y in Y)+" |")

P("\n## D. EWS: category rank and competition")
P("EWS qualified candidates at or above a score (official category × score table):")
def cat_above(cat,s,y):
    c=np.array(SQ[y][cat],float); lo=np.array([-1e9,0,100,200,300,400,500,600,700,800,900])
    # count bins fully >= s plus linear share of the bin containing s
    tot=0
    for i,n in enumerate(c):
        a=lo[i]; b=a+100 if i>0 else 0
        if i==0: continue
        if a>=s: tot+=n
        elif b>s: tot+=n*(b-s)/100
    return tot
P("| Score ≥ | EWS 2023 | EWS 2024 | EWS 2025 | EWS 2026 | GEN 2023/24/25/26 | All categories 2026 (official AIR) | EWS share of the top |")
P("|---|---|---|---|---|---|---|---|")
for s in [900,800,700,650,600,550,500]:
    e=[cat_above('EWS',s,y) for y in Y]; g=[cat_above('GEN',s,y) for y in Y]
    allc=sum(cat_above(c,s,2026) for c in SQ[2026])
    P(f"| {s} | "+" | ".join(f"{x:.0f}" for x in e)+" | "+" / ".join(f"{x:.0f}" for x in g)+f" | {allc:.0f} (AIR ≈{air_at(s,2026):,.0f}) | {e[3]/allc:.1%} |")
P("\nShare of each category among appeared vs among the top (score ≥ 700), 2026:")
P("| Category | Share of appeared | Share of qualified | Share of score ≥ 700 | Qualification rate |")
P("|---|---|---|---|---|")
for c in ['GEN','EWS','OBC','SC','ST']:
    app=CAT[2026][c][1]; q=CAT[2026][c][2]
    top=cat_above(c,700,2026); T=sum(cat_above(k,700,2026) for k in SQ[2026])
    P(f"| {c} | {app/INFO[2026]['app']:.1%} | {q/INFO[2026]['qual']:.1%} | {top/T:.1%} | {q/app:.1%} |")

P("\n## E. Growth and qualification by category")
P("| Category | Appeared 2023 → 2026 | Growth | Qualification rate 2023 / 24 / 25 / 26 |")
P("|---|---|---|---|")
for c in ['GEN','EWS','OBC','SC','ST']:
    a=[CAT[y][c][1] for y in Y]; r=[CAT[y][c][2]/CAT[y][c][1] for y in Y]
    P(f"| {c} | {a[0]:,} → {a[3]:,} | {a[3]/a[0]-1:+.0%} | "+" / ".join(f"{x:.1%}" for x in r)+" |")

P("\n## F. Gender")
for y in GENDER:
    m=GENDER[y]['M'];f=GENDER[y]['F']
    P(f"- {y}: female {f[1]:,} appeared ({f[1]/(f[1]+m[1]):.0%}), qualification rate F {f[2]/f[1]:.1%} vs M {m[2]/m[1]:.1%}")

P("\n## G. Tail shape (how fast the crowd thins out)")
for y in Y:
    xs=np.array([40,50,60,70]); ys=np.log([above(x,y) for x in xs]); b=np.polyfit(xs,ys,1)[0]
    P(f"- {y}: candidates ≥ x fall by a factor of {np.exp(-b*1):.3f} per mark (×{np.exp(-b*10):.1f} per 10 marks) between 40 and 70 marks")
P("\n## H. Year-on-year drift at fixed score (log-linear fit 2023-26)")
for sc in [900,800,700,600]:
    a=np.log([air_at(sc,y) for y in Y]); f=np.polyfit(Y,a,1)
    P(f"- score {sc}: AIR × {np.exp(f[0]):.2f} per year; extrapolated 2028 AIR ≈ {np.exp(np.polyval(f,2028)):,.0f}")
for m in [50,55,60,65,70]:
    a=np.log([max(above(m,y),0.5) for y in Y[1:]]); f=np.polyfit(Y[1:],a,1)
    P(f"- marks ≥ {m}: 2024-26 count × {np.exp(f[0]):.2f}/yr; 2028 extrapolation ≈ {np.exp(np.polyval(f,2028)):,.0f} candidates")
print("\n".join(out))
# self-checks
assert sum(MK[2026])==65801 and sum(MK[2025])==67701 and sum(MK[2023])==55292
for y in Y: assert sum(sum(v) for v in SQ[y].values())==INFO[y]['qual'], y
