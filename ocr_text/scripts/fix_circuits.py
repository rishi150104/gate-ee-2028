# Manual relabels for Electric Circuits questions (reviewed 2026-11-14). Writes overrides.json + classified.json.
import json
PE,AE,EM,PS='Power Electronics','Analog Electronics','Electrical Machines','Power Systems'
EC='Electric Circuits'
AC,TR,TP,MC=(EC,'AC Steady State & Resonance'),(EC,'Transients (RL/RC/RLC)'),(EC,'Three-Phase Circuits'),(EC,'Magnetically Coupled Circuits')
FIX={
# wrong subject
'2007#24':(AE,'Diode Circuits'),'2007#26':(PE,'Inverters & AC Controllers'),'2007#79':('Engineering Mathematics','Linear Algebra'),
'2008#24':('Electromagnetic Fields','Electrostatics'),'2008#41':(AE,'Diode Circuits'),'2008#75':(EM,'DC Machines'),'2008#85':(EM,'Synchronous Machines'),
'2009#43':(PE,'Phase-Controlled Rectifiers'),'2009#46':(PE,'Power Devices'),'2010#46':('Digital Electronics','Boolean Algebra & Logic Gates'),
'2010#53':('Digital Electronics','Combinational Circuits'),'2010#55':(PE,'Power Devices'),'2011#13':(PE,'Inverters & AC Controllers'),
'2011#28':('Electrical & Electronic Measurements','Bridges'),'2012#35':(PE,'DC-DC Converters (Choppers)'),'2012#48':(PE,'Inverters & AC Controllers'),
'2012#49':(PE,'Inverters & AC Controllers'),'2013#52':(PS,'Per-Unit, Ybus & Load Flow'),'2014-S1#25':(PE,'Power Devices'),
'2014-S1#54':(PE,'DC-DC Converters (Choppers)'),'2014-S2#47':('Electrical & Electronic Measurements','Errors, CRO & Digital Instruments'),
'2014-S3#54':(PE,'Phase-Controlled Rectifiers'),'2015-S1#41':(PE,'DC-DC Converters (Choppers)'),'2015-S1#42':(PE,'DC-DC Converters (Choppers)'),
'2016-S1#9':('Signals & Systems','Signal Basics & LTI Systems'),'2016-S1#42':(EM,'Transformers'),'2016-S1#44':(PE,'Inverters & AC Controllers'),
'2016-S2#48':(PE,'Inverters & AC Controllers'),'2016-S2#51':(EM,'Transformers'),'2017_1#14':(AE,'Diode Circuits'),
'2017_2#13':(PE,'Inverters & AC Controllers'),'2017_2#48':(PE,'Phase-Controlled Rectifiers'),'2017_2#50':(PE,'DC-DC Converters (Choppers)'),
'2017_2#52':(PS,'Transmission Lines & Parameters'),'2018#8':(PS,'Transmission Lines & Parameters'),'2019#11':(EM,'Synchronous Machines'),
'2020#50':(PE,'DC-DC Converters (Choppers)'),'2021#24':(AE,'Diode Circuits'),'2022#16':(AE,'Op-Amp Circuits'),'2023#26':(PE,'Power Devices'),
'2023#44':(PE,'DC-DC Converters (Choppers)'),'2025#48':(PE,'Phase-Controlled Rectifiers'),'2026#47':(PE,'Inverters & AC Controllers'),
'2026#48':(PE,'DC-DC Converters (Choppers)'),
# wrong topic within circuits
'2007#49':TP,'2007#50':TR,'2007#57':MC,'2007#61':TR,'2007#62':AC,'2009#22':TR,'2010#5':TR,'2010#54':TR,'2011#3':AC,'2011#15':AC,
'2012#4':AC,'2012#16':AC,'2014-S1#8':TR,'2014-S2#30':AC,'2014-S3#42':AC,'2015-S1#55':AC,'2016-S1#25':MC,'2016-S1#39':TR,
'2016-S1#52':AC,'2016-S1#55':AC,'2016-S2#11':AC,'2016-S2#12':AC,'2016-S2#36':TP,'2016-S2#37':TR,'2017_2#22':TR,'2017_2#29':TP,
'2018#31':TR,'2018#48':AC,'2018#55':AC,'2019#41':TR,'2019#43':AC,'2021#14':AC,'2021#21':AC,'2022#27':AC,'2023#64':TP,
'2024#49':MC,'2026#26':AC,'2026#42':AC,
}
ov=json.load(open('overrides.json',encoding='utf-8')); rows=json.load(open('classified.json',encoding='utf-8'))
ov.update({k:list(v) for k,v in FIX.items()})
hit=set()
for r in rows:
    k=f"{r['set']}#{r['q']}"
    if k in FIX: r['subject'],r['topic'],r['conf']=*FIX[k],1; hit.add(k)
assert hit==set(FIX),set(FIX)-hit
json.dump(ov,open('overrides.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
json.dump(rows,open('classified.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(hit),'keys relabelled')
