import numpy as np, pandas as pd, scipy.stats as st
import data as D
exec(open("a3.py").read().split("O = pd.DataFrame")[0])  # reuse O list + score
O = pd.DataFrame(O, columns=["name","gen","ews","ev","grp"])
drop = ["NIT Jalandhar SP & ML","NIT Jalandhar EV Design","NIT Rourkela VLSI & Embedded","NIT Rourkela ML & Signal Processing","NIT Rourkela Communication & Networks","NIT Rourkela RF & Microwave"]
R = O[~O.name.isin(drop)].reset_index(drop=True)
S=20000; rng=np.random.default_rng(5); yr=rng.integers(0,5,S); common=rng.normal(27,35,S); idio=rng.normal(0,35,(S,len(R)))
for cat in ["gen","ews"]:
    cut=R[cat].values[None,:]+common[:,None]+idio
    print("ROBUST (n>=10, verified, no Jalandhar SP&ML/EV, no Rourkela EC dept)", cat)
    for M in [40,43,45,48,50,55,60,65]:
        ok=score(M,yr)[:,None]>=cut
        res={}
        for nm,mask in [("IIT",R.grp=="IIT"),("NIT",R.grp=="NIT"),("IIT+NIT",R.grp!="IIIT"),("all",R.grp.notna())]:
            ev=np.where(ok[:,mask.values],R.ev.values[mask.values],0).max(1); res[nm]=round(ev.mean(),1)
        P=ok.mean(0); bestN=R[(R.grp=="NIT")&(P>=.8)].sort_values("ev").tail(1)
        bestI=R[(R.grp=="IIT")&(P>=.8)].sort_values("ev").tail(1)
        print(M,res,"| best NIT P>=.8:",bestN.name.tolist(),bestN.ev.tolist(),"| best IIT:",bestI.name.tolist(),bestI.ev.tolist())
# IIIT CCMT
ii=pd.DataFrame(D.IIIT,columns=["inst","prog","r1"])
nit=pd.read_pickle("df.pkl")
print("\nIIIT CCMT n=%d R1 median %.0f (IQR %.0f-%.0f); NIT all median %.0f; NIT elec/ai median %.0f; MWU IIIT vs NIT elec p=%.3g"%(len(ii),ii.r1.median(),ii.r1.quantile(.25),ii.r1.quantile(.75),nit.r1o.median(),nit[nit.type.isin(["elec","ai"])].r1o.median(),st.mannwhitneyu(ii.r1,nit[nit.type.isin(["elec","ai"])].r1o).pvalue))
x=ii.groupby("inst").r1.max().to_frame().join(pd.DataFrame(D.IIIT_NIRF,index=["k","n","med"]).T,how="inner")
print(x); print("spearman max R1 vs NIRF median", st.spearmanr(x.r1,x.med)); x["rate"]=x.k/x.n; print("pooled IIIT CCMT placed rate %.2f (%d/%d)"%(x.k.sum()/x.n.sum(),x.k.sum(),x.n.sum()))
print("total IIIT CCMT placed per year across 8 institutes:", int(x.k.sum()))
