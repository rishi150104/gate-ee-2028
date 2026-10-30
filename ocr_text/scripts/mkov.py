import json,sys,os
C={'MA':'Engineering Mathematics','EC':'Electric Circuits','EMF':'Electromagnetic Fields','SS':'Signals & Systems','M':'Electrical Machines','PS':'Power Systems','CS':'Control Systems','ME':'Electrical & Electronic Measurements','AN':'Analog Electronics','DI':'Digital Electronics','PE':'Power Electronics'}
p='overrides.json'; ov=json.load(open(p)) if os.path.exists(p) else {}
for f in sys.argv[1:]:
    for line in open(f,encoding='utf-8'):
        if not line.strip(): continue
        k,code,*t=line.split(None,2)
        ov[k]=[C[code]]+([t[0].strip()] if t else [])
json.dump(ov,open(p,'w'),indent=0); print(len(ov),'overrides')
