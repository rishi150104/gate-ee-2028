import json, re, random, collections, pandas as pd
rows=[r for r in json.load(open('all_rows.json',encoding='utf-8')) if r['cat']=='GA']
V=re.compile(r"synonym|antonym|\bword|sentence|meaning|passage|grammat|blank|phrase|closest|opposite|infer|argument|paragraph|idiom|proverb|analogy|spelling|preposition|ERROR|assumption|conclusion|author|tone|implies|means|statement",re.I)
NQ=re.compile(r"figure|graph|diagram|coin|dice|probab|arrange|seat|coded|sequence|integer|value of|percent|%|ratio|average|how many|speed|km|cost|profit|age|cube|circle|triangle|square",re.I)
def kind(t):
    t=re.sub(r"^.{0,60}?Q\s*\.?\s*\d+\s","",t[:600])
    d=len(re.findall(r"\d",t)); v=len(V.findall(t)); nq=len(NQ.findall(t))
    if v>=1 and nq==0: return 'Verbal'
    if d<=4 and nq==0: return 'Verbal'
    return 'Quant'
for r in rows: r['k']=kind(r['text'])
df=pd.DataFrame(rows)
df['key']=df.text.str.lower().str.replace(r'^.{0,60}?q\s*\.?\s*\d+\s','',regex=True).str.replace(r'[^a-z]','',regex=True).str[:70]
u=df.drop_duplicates('key')
print(pd.crosstab(df.paper,df.k,margins=True)); print("unique", len(u), u.k.value_counts().to_dict(), "unique marks", u.marks.sum(), u.groupby('k').marks.sum().to_dict())
print("unique 2016+", len(u[u.year>=2016]), u[u.year>=2016].k.value_counts().to_dict())
print("per-set verbal mean", df.groupby('set').k.apply(lambda s:(s=='Verbal').sum()).mean())
print(pd.crosstab(df.year, df.paper).to_string())
random.seed(9)
for r in random.sample(rows,14): print(r['k'],'|',r['text'][:90])
