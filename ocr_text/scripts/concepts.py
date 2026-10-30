import json, re, collections
rows = [r for r in json.load(open('classified.json', encoding='utf-8')) if r['section'] != 'GA']
C = {
 "Eigenvalues/eigenvectors": ["eigen"], "Rank / system of linear equations": ["rank", "linearequations", "nosolution", "uniquesolution"],
 "Probability (discrete/conditional)": ["probability"], "Random variable / mean / variance": ["randomvariable", "variance", "expectation", "expectedvalue"],
 "Complex contour integral / residue": ["contour", "residue", "counterclockwise", "anticlockwise", "unitcircle"],
 "Line/surface integral, div/curl/grad": ["lineintegral", "divergence", "curl", "gradient", "directionalderivative", "surfaceintegral"],
 "ODE (solution / initial value)": ["differentialequation", "initialcondition", "initialvalue"], "Maxima/minima & limits": ["maximum value", "minimumvalue", "maxima", "minima", "lim"],
 "Thevenin / Norton / max power transfer": ["thevenin", "norton", "maximumpower"], "Switching transients (t=0)": ["att0", "closedatt", "openedatt", "switchisclosed", "switchisopened", "initiallyuncharged"],
 "Resonance / Q-factor / bandwidth": ["resonan", "qfactor", "qualityfactor"], "Two-port parameters": ["twoport", "parameters", "z11", "y11"],
 "Wattmeter / 3-phase power measurement": ["wattmeter"], "Electrostatics: charges, E-field, potential": ["pointcharge", "linecharge", "chargedensity", "permittivity", "electricfield", "equipotential"],
 "Magnetic field / flux density (EMF)": ["magneticfield", "fluxdensity", "biotsavart", "amperes"],
 "LTI system properties (causal/BIBO/time-invariant)": ["causal", "timeinvariant", "bibo", "memoryless"], "Convolution": ["convolution"],
 "Fourier series / transform": ["fourier"], "Laplace / ROC": ["laplace", "roc", "regionofconvergence"], "Z-transform": ["ztransform", "zplane"], "Sampling / Nyquist rate": ["sampl", "nyquistrate", "aliasing"],
 "Transformer tests, efficiency, regulation": ["transformer"], "Induction motor: slip, torque, equivalent circuit": ["inductionmotor", "inductionmachine", "slip"],
 "Synchronous machine: excitation, power angle, infinite bus": ["synchronous", "alternator", "infinitebus"], "DC machine: back emf, speed, torque": ["dcmotor", "dcgenerator", "dcshunt", "dcseries", "dcmachine", "separatelyexcited"],
 "Per-unit system": ["perunit", "pu"], "Y-bus / load flow": ["ybus", "busadmittance", "loadflow", "powerflow", "slackbus"],
 "Symmetrical faults / fault MVA": ["fault"], "Sequence components": ["zerosequence", "positivesequence", "negativesequence", "sequencecomponent", "symmetricalcomponent", "sequenceimpedance"], "Economic dispatch / incremental cost": ["economic", "incrementalcost", "fuelcost", "costof"],
 "Swing equation / equal-area / inertia H": ["swing", "equalarea", "inertia", "criticalclearing", "stabilitylimit"], "Relays / circuit breakers": ["relay", "circuitbreaker"],
 "Transmission line ABCD / SIL / Ferranti": ["abcd", "surgeimpedance", "ferranti", "transmissionline", "longline"],
 "Routh-Hurwitz / range of K for stability": ["routh", "rangeofk", "marginallystable", "forstability"], "Root locus": ["rootlocus", "breakaway"], "Bode / gain & phase margin": ["bode", "gainmargin", "phasemargin", "crossover"],
 "Nyquist / polar plot": ["nyquistplot", "nyquistcriterion", "nyquist", "polarplot"], "Steady-state error / system type": ["steadystateerror", "errorconstant"],
 "2nd-order response (zeta, overshoot, settling)": ["dampingratio", "overshoot", "settlingtime", "risetime", "peaktime"], "Block diagram / signal flow graph": ["blockdiagram", "signalflowgraph", "mason"],
 "State space (controllability, STM)": ["statespace", "statevariable", "controllab", "observab", "statetransition"], "Compensators / PID": ["compensator", "pid", "controller"],
 "Op-amp circuits": ["opamp", "operationalamplifier"], "BJT biasing / small-signal": ["bjt", "transistor", "collector", "emitter"], "MOSFET circuits": ["mosfet", "nmos", "pmos"], "Diode circuits (clipper/clamper/rectifier)": ["diode", "zener"],
 "Boolean / K-map / logic gates": ["boolean", "kmap", "karnaugh", "logic", "nand", "nor"], "Flip-flops / counters": ["flipflop", "counter"], "ADC / DAC": ["adc", "dac", "analogtodigital", "digitaltoanalog"], "Microprocessor (8085)": ["8085", "microprocessor", "accumulator"],
 "Instruments (PMMC/MI/dynamometer)": ["pmmc", "movingcoil", "movingiron", "ammeter", "voltmeter"], "AC/DC bridges": ["wheatstone", "schering", "maxwell", "kelvin", "anderson", "bridgeisbalanced", "atbalance", "bridgecircuit"], "Measurement errors": ["error", "uncertaint"], "CRO / Lissajous": ["cro", "oscilloscope", "lissajous"], "CT / PT": ["currenttransformer", "potentialtransformer", "instrumenttransformer"],
 "Thyristor / SCR basics": ["thyristor", "scr", "triac"], "Controlled rectifiers (firing angle)": ["firingangle", "delayangle", "triggeringangle", "controlledrectifier", "fullconverter", "semiconverter"], "Buck / boost / buck-boost": ["buck", "boost", "chopper", "dcdc"],
 "Inverters / PWM": ["inverter", "pwm", "vsi"], "Drives (four-quadrant, braking)": ["braking", "fourquadrant", "drive"],
}
def norm(t): return re.sub(r"[^a-z0-9]", "", t.lower())
def words(t): return re.sub(r"[^a-z0-9]+", " ", t.lower())
recent = range(2016, 2027)
res = []
for c, kws in C.items():
    yrs = set(); n = 0
    for r in rows:
        n_, w_ = norm(r['text'][:900]), words(r['text'][:900])
        if any((re.search(rf"\b{k}\b", w_) if len(k) < 5 else k in n_) for k in kws):
            n += 1
            if r['year'] in recent: yrs.add(r['year'])
    res.append((len(yrs), n, c))
res.sort(reverse=True)
json.dump([dict(c=c, years=y, q=n) for y, n, c in res], open('concepts.json', 'w'), indent=1)
for y, n, c in res: print(f"{y:2}/11  q={n:3}  {c}")
