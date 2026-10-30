"""Keyword classifier: subject + topic per question. Text normalised to [a-z0-9] only (OCR drops spaces)."""
import re, json, sys, os

# subject -> topic -> keywords (weight 1 each; "!kw" = weight 3, strong signal)
K = {
 "Engineering Mathematics": {
  "Linear Algebra": ["eigen", "!eigenvalue", "determinant", "rankof", "!rankofthematrix", "inverseofthematrix", "matrix", "systemoflinearequations", "!linearlyindependent", "trace", "!hermitian", "!skewsymmetric", "orthogonalmatrix", "nontrivialsolution"],
  "Calculus": ["!integral", "limit", "!lim", "derivative", "maxima", "minima", "maximumvalueofthefunction", "minimumvalue", "taylorseries", "meanvaluetheorem", "dx", "!rollestheorem", "areaenclosed", "volumeof", "doubleintegral", "partialderivative", "converge", "function", "polynomial", "maximumvalue", "!squareroot", "!fx", "!inflection", "!extrema", "!discontinu", "!continuous"],
  "Vector Calculus": ["!divergence", "!curl", "!gradient", "lineintegral", "surfaceintegral", "!stokestheorem", "directionalderivative", "vectorfield", "unitvector"],
  "Differential Equations": ["!differentialequation", "d2y", "dydx", "dy", "particularsolution", "generalsolution", "initialcondition", "homogeneous", "!ode", "solutionofthe"],
  "Complex Variables": ["!analytic", "!residue", "contour", "!complexvariable", "cauchy", "!unitcircle", "counterclockwise", "complexplane", "conjugate"],
  "Probability & Statistics": ["!probability", "!randomvariable", "variance", "!expectedvalue", "!dice", "!coin", "!toss", "!poisson", "!gaussian", "normaldistribution", "uniformlydistributed", "mean", "standarddeviation", "pdf", "cdf", "!independentevents", "drawn", "balls"],
  "Numerical Methods": ["!newtonraphson", "!trapezoidal", "!simpson", "!numericalintegration", "iteration", "initialguess", "eulersmethod", "rungekutta", "bisection", "numerical"],
 },
 "Electric Circuits": {
  "Network Theorems & DC": ["!theveni", "!norton", "!superposition", "!maximumpowertransfer", "!kcl", "!kvl", "!resistor", "resistance", "!ohm", "nodevoltage", "meshcurrent", "currentthrough", "dependentsource", "currentsource", "voltagesource", "!junctions", "!branches", "!graph", "!twig", "tree", "incidence", "!cutset", "!tieset", "!wheatstone", "equivalentresistance", "circuit", "inductor", "capacitor", "current", "voltage", "lamp", "!idealelements", "!equivalentcapacitance", "!circuitshown", "!vab"],
  "Transients (RL/RC/RLC)": ["!switch", "t0", "!steadystate", "!transient", "!timeconstant", "!closedatt", "openedatt", "initiallyuncharged", "capacitorvoltage", "inductorcurrent", "!att0"],
  "AC Steady State & Resonance": ["!phasor", "!resonan", "!qualityfactor", "bandwidth", "!seriesrlc", "parallelrlc", "reactance", "impedance", "rms", "!complexpower", "powerfactor", "lagging", "leading", "!sinusoidal", "!susceptance", "admittance"],
  "Two-Port Networks": ["!twoport", "!zparameter", "!yparameter", "!hparameter", "!abcdparameter", "!transmissionparameter", "!port", "z11", "y11", "h21", "reciprocal"],
  "Three-Phase Circuits": ["!threephase", "!3phase", "balanced", "!star", "!delta", "!wye", "!phasesequence", "linevoltage", "phasevoltage", "linecurrent", "!twowattmeter"],
  "Magnetically Coupled Circuits": ["!mutualinductance", "!coupled", "!couplingcoefficient", "!dotconvention", "!coefficientofcoupling", "idealtransformer"],
 },
 "Electromagnetic Fields": {
  "Electrostatics": ["!pointcharge", "!linecharge", "!surfacecharge", "!chargedensity", "!coulomb", "!electricfieldintensity", "electricfield", "!permittivity", "!epsilon", "!electrostatic", "!electricflux", "!gausslaw", "!potentialdifferencebetween", "!dielectric", "!capacitanceperunitlength", "!parallelplate", "!conductingsphere", "!sphere", "!freespace", "!uniformcharge", "!dipole", "!chargeq", "!vm"],
  "Magnetostatics & Inductance": ["!biotsavart", "!amperes", "!magneticfieldintensity", "!magneticfluxdensity", "!permeability", "!mu0", "!currentcarryingconductor", "!infinitelylong", "!solenoid", "!toroid", "!vectorpotential", "!magneticforce", "!infinitewire", "!loopofwire", "!lorentz", "!wb", "!selfinductance", "!magneticfield", "!coaxial", "!straightwire"],
  "Maxwell's Equations & Waves": ["!maxwell", "!displacementcurrent", "!poynting", "!electromagneticwave", "!planewave", "!propagat", "!faradayslaw", "!inducedemf", "!boundary", "!timevarying"],
 },
 "Signals & Systems": {
  "Signal Basics & LTI Systems": ["!lti", "!linear", "!timeinvariant", "!causal", "!bibo", "!memoryless", "!convolution", "!impulseresponse", "!unitstep", "!unitimpulse", "!periodic", "!fundamentalperiod", "!energy", "!evensignal", "!oddsignal", "xt", "xn", "yt", "yn", "!signal", "!discretetime", "!continuoustime", "!system"],
  "Fourier Series & Transform": ["!fourier", "!fourierseries", "!fouriertransform", "!dtft", "!dft", "!fft", "!spectrum", "!parseval", "!magnitudespectrum", "!harmoniccomponent", "!sinc", "!xj", "!xejw", "!xjw", "!frequencyresponse", "!bandlimited", "!filter", "!lowpass", "!highpass"],
  "Laplace Transform": ["!laplacetransform", "!laplace", "!roc", "!regionofconvergence", "!inverselaplace", "!finalvaluetheorem", "!initialvaluetheorem"],
  "Z-Transform": ["!ztransform", "!zplane", "!xz", "!hz", "!unitcircle", "!z1"],
  "Sampling": ["!sampling", "!sampled", "!nyquistrate", "!aliasing", "!samplingfrequency", "!samplingrate", "!reconstruct"],
 },
 "Electrical Machines": {
  "Transformers": ["!transformer", "!opencircuittest", "!shortcircuittest", "!corelosses", "!coreloss", "!ironloss", "!copperloss", "!allday", "!efficiency", "!regulation", "!autotransformer", "!kva", "!turnsratio", "!primary", "!secondary", "!magnetizing", "!noload", "!fullload", "!parallel", "!hvside", "!lvside", "!vector group", "!dy", "!yd", "!openadelta", "!scottt", "!hysteresis", "!eddycurrent", "!inrush"],
  "Induction Machines": ["!inductionmotor", "!induction", "!slip", "!slipring", "!squirrelcage", "!rotor", "!stator", "!blockedrotor", "!lockedrotor", "!startingtorque", "!maximumtorque", "!breakdowntorque", "!pullout", "!synchronousspeed", "!rpm", "!stardeltastarter", "!dol", "!singlephaseinductionmotor", "!capacitorstart", "!pole", "!vf", "!rotorresistance", "!inductiongenerator", "!airgappower", "!crawling", "!cogging"],
  "Synchronous Machines": ["!synchronous", "!alternator", "!synchronousgenerator", "!synchronousmotor", "!synchronousreactance", "!excitation", "!fieldcurrent", "!vcurve", "!powerangle", "!loadangle", "!salientpole", "!cylindricalrotor", "!infinitebus", "!xd", "!xq", "!ocic", "!emf", "!armaturereaction", "!damper", "!hunting", "!synchroniz"],
  "DC Machines": ["!dcmotor", "!dcgenerator", "!dcshunt", "!dcseries", "!shuntmotor", "!seriesmotor", "!separatelyexcited", "!armature", "!backemf", "!commutator", "!interpole", "!compensatingwinding", "!fieldwinding", "!wavewound", "!lapwound", "!lapwinding", "!wavewinding", "!armaturecurrent", "!armatureresistance", "!compound", "!swinburne", "!ward", "!dcmachine"],
  "Electromechanical Energy Conversion & Special": ["!energyconversion", "!coenergy", "!stepper", "!stepangle", "!universalmotor", "!bldc", "!reluctancemotor", "!magneticcircuit", "!reluctance", "!airgap", "!mmf", "!flux", "!rotating magneticfield", "!torque"],
 },
 "Power Systems": {
  "Transmission Lines & Parameters": ["!transmissionline", "!shortline", "!mediumline", "!longline", "!abcd", "!surgeimpedance", "!sil", "!ferranti", "!characteristicimpedance", "!propagationconstant", "!corona", "!sag", "!insulator", "!stringefficiency", "!cable", "!skineffect", "!proximity", "!gmd", "!gmr", "!transposed", "!bundled", "!conductor", "!sendingend", "!receivingend", "!lineparameters", "!voltageregulation", "!km", "!travellingwave", "!lightning", "!surge", "!hvdc", "!flexible", "!facts", "!svc", "!statcom", "!tcsc", "!seriescompensation", "!shuntcompensation", "!shuntreactor"],
  "Per-Unit, Ybus & Load Flow": ["!perunit", "!pu", "!base", "!ybus", "!zbus", "!busadmittance", "!busimpedance", "!loadflow", "!powerflow", "!gaussseidel", "!jacobian", "!slackbus", "!pvbus", "!pqbus", "!bus", "!singlelinediagram", "!fastdecoupled"],
  "Faults & Symmetrical Components": ["!fault", "!symmetricalcomponent", "!zerosequence", "!positivesequence", "!negativesequence", "!sequence", "!linetoground", "!lg", "!llg", "!threephasefault", "!faultcurrent", "!shortcircuitcurrent", "!subtransient", "!transientreactance", "!faultlevel", "!mva", "!neutralgrounding", "!grounded", "!earthing", "!petersen"],
  "Protection & Switchgear": ["!relay", "!protection", "!circuitbreaker", "!distancerelay", "!mho", "!impedancerelay", "!overcurrent", "!differentialrelay", "!idmt", "!plugsetting", "!tms", "!restriking", "!recovery voltage", "!arc", "!fuse", "!buchholz", "!ct", "!currenttransformer"],
  "Stability, Economic Dispatch & Control": ["!stability", "!swingequation", "!equalarea", "!inertiaconstant", "!criticalclearing", "!clearingangle", "!steadystatestabilitylimit", "!economicdispatch", "!economicload", "!incrementalcost", "!incrementalfuel", "!penaltyfactor", "!lossformula", "!loadfrequency", "!governor", "!droop", "!agc", "!frequency", "!tieline", "!generationcost", "!lagrange", "!hydro", "!thermal", "!plant", "!loadcurve", "!loadfactor", "!diversityfactor", "!distribution", "!feeder", "!reactivepower", "!powertransfer", "!generator"],
 },
 "Control Systems": {
  "Block Diagram, SFG & Transfer Function": ["!blockdiagram", "!signalflowgraph", "!mason", "!transferfunction", "!closedloop", "!openloop", "!feedback", "!unityfeedback", "!negativefeedback", "!sensitivity", "!forwardpath", "!gs", "!hs", "!cs", "!rs", "!gshs", "!plant"],
  "Time Response & Steady-State Error": ["!dampingratio", "!overshoot", "!peakovershoot", "!settlingtime", "!risetime", "!peaktime", "!naturalfrequency", "!underdamped", "!overdamped", "!criticallydamped", "!steadystateerror", "!errorconstant", "!typeof", "!typeoneSystem", "!rampinput", "!stepinput", "!stepresponse", "!secondorder", "!firstorder", "!dominantpole", "!zeta", "!wn"],
  "Stability: Routh & Root Locus": ["!routh", "!hurwitz", "!characteristicequation", "!rootlocus", "!breakaway", "!asymptote", "!centroid", "!rhp", "!righthalf", "!lefthalf", "!marginallystable", "!stable", "!poles", "!jw", "!jwaxis", "!sustainedoscillation", "!rangeofk", "!gaink"],
  "Frequency Response (Bode/Nyquist/Polar)": ["!bode", "!nyquist", "!polarplot", "!gainmargin", "!phasemargin", "!gaincrossover", "!phasecrossover", "!cornerfrequency", "!db", "!decade", "!asymptotic", "!encirclement", "!nichols", "!minimumphase", "!resonantpeak", "!magnitudeplot"],
  "Compensators & Controllers": ["!compensator", "!leadcompensator", "!lagcompensator", "!lead", "!lag", "!pid", "!pi controller", "!pdcontroller", "!picontroller", "!controller", "!derivative", "!integral"],
  "State Space": ["!statespace", "!statevariable", "!statematrix", "!statetransition", "!controllab", "!observab", "!xax", "!ax", "!bu", "!eat", "!statefeedback", "!xdot", "!x1", "!x2"],
 },
 "Electrical & Electronic Measurements": {
  "Instruments (PMMC/MI/Dynamometer)": ["!pmmc", "!movingcoil", "!movingiron", "!dynamometer", "!ammeter", "!voltmeter", "!galvanometer", "!fullscaledeflection", "!fsd", "!shunt", "!multiplier", "!ohmmeter", "!electrostaticvoltmeter", "!thermocouple", "!rectifiertype", "!deflectingtorque", "!controlling torque", "!damping torque", "!springcontrol", "!meter", "!reads", "!reading", "!multimeter", "!truerms", "!crestfactor", "!formfactor"],
  "Power & Energy Measurement": ["!wattmeter", "!energymeter", "!pressurecoil", "!currentcoil", "!twowattmeter", "!threewattmeter", "!creep", "!revolutions", "!kwh", "!meterconstant", "!varmeter", "!powerfactormeter", "!trivector", "!lpf"],
  "Bridges": ["!bridge", "!wheatstone", "!kelvin", "!maxwell", "!hay", "!anderson", "!schering", "!wien", "!owen", "!desauty", "!kelvindouble", "!balance", "!null"],
  "Instrument Transformers": ["!instrumenttransformer", "!currenttransformer", "!potentialtransformer", "!ct", "!pt", "!ratioerror", "!phaseangleerror", "!burden", "!cvt"],
  "Errors, CRO & Digital Instruments": ["!error", "!accuracy", "!precision", "!resolution", "!limitingerror", "!relativeerror", "!uncertainty", "!standarddeviation", "!cro", "!oscilloscope", "!lissajous", "!probe", "!digitalvoltmeter", "!dvm", "!dualslope", "!digit", "!frequencycounter", "!qmeter", "!megger", "!loading", "!measurement", "!measured", "!instrument", "!sensitivity"],
 },
 "Analog Electronics": {
  "Diode Circuits": ["!diode", "!zener", "!clipper", "!clamper", "!halfwave", "!fullwave", "!peakinverse", "!piv", "!ripplefactor", "!forwardbias", "!reversebias", "!cutin", "!led", "!pn junction", "!pnjunction", "!voltage regulator", "!rectifier"],
  "BJT & MOSFET (Biasing, Small-Signal)": ["!bjt", "!transistor", "!mosfet", "!jfet", "!fet", "!npn", "!pnp", "!emitter", "!collector", "!base", "!beta", "!hfe", "!vbe", "!vce", "!saturation", "!activeregion", "!cutoff", "!drain", "!source", "!gate", "!threshold", "!vth", "!transconductance", "!gm", "!smallsignal", "!hybrid", "!biasing", "!qpoint", "!commonemitter", "!commonsource", "!commoncollector", "!emitterfollower", "!sourcefollower", "!currentmirror", "!differentialamplifier", "!cmrr", "!nmos", "!pmos", "!cmos", "!earlyvoltage", "!ro", "!triode", "!saturationregion", "!kn", "!mobility"],
  "Op-Amp Circuits": ["!opamp", "!operationalamplifier", "!idealopamp", "!inverting", "!noninverting", "!virtual", "!integrator", "!differentiator", "!summing", "!comparator", "!schmitt", "!hysteresis", "!slewrate", "!gainbandwidth", "!offset", "!instrumentationamplifier", "!activefilter", "!precisionrectifier", "!logamplifier", "!vo", "!vout", "!output voltage"],
  "Amplifiers, Feedback & Oscillators": ["!amplifier", "!voltagegain", "!currentgain", "!inputresistance", "!outputresistance", "!inputimpedance", "!outputimpedance", "!bandwidth", "!3db", "!miller", "!feedbackamplifier", "!oscillator", "!wienbridge", "!rcphase", "!colpitts", "!hartley", "!crystal", "!barkhausen", "!555", "!timer", "!astable", "!monostable", "!multivibrator", "!powerampli", "!classa", "!classb", "!classab", "!pushpull", "!crossover"],
 },
 "Digital Electronics": {
  "Boolean Algebra & Logic Gates": ["!boolean", "!logicgate", "!nand", "!nor", "!xor", "!xnor", "!andgate", "!orgate", "!inverter", "!truthtable", "!minterm", "!maxterm", "!kmap", "!karnaugh", "!sop", "!pos", "!simplified", "!logicfunction", "!logic", "!fxyz", "!ttl", "!fanout", "!dontcare", "!sumofproducts", "!productofsums", "!expression", "!minimizedform", "!minimalform", "!realization"],
  "Combinational Circuits": ["!multiplexer", "!mux", "!demultiplexer", "!decoder", "!encoder", "!adder", "!fulladder", "!halfadder", "!subtractor", "!comparator", "!paritygenerator", "!priority", "!rom", "!pla", "!combinational"],
  "Sequential Circuits": ["!flipflop", "!jkflip", "!dflip", "!tflip", "!srflip", "!latch", "!counter", "!mod", "!ripplecounter", "!synchronouscounter", "!shiftregister", "!ringcounter", "!johnson", "!clock", "!clk", "!q0", "!q1", "!q2", "!presentstate", "!nextstate", "!statediagram", "!sequential", "!sequence detector"],
  "Number Systems, ADC/DAC & Microprocessor": ["!binary", "!octal", "!hexadecimal", "!hex", "!bcd", "!graycode", "!2scomplement", "!twoscomplement", "!1scomplement", "!signed", "!adc", "!dac", "!analogtodigital", "!digitaltoanalog", "!successiveapproximation", "!flash", "!quantization", "!quantisation", "!r2r", "!weightedresistor", "!microprocessor", "!8085", "!8086", "!microcontroller", "!8051", "!accumulator", "!instruction", "!register", "!memory", "!address", "!mvi", "!mov", "!opcode", "!stack", "!interrupt", "!lxi", "!hlt", "!jnz"],
 },
 "Power Electronics": {
  "Power Devices": ["!thyristor", "!scr", "!triac", "!diac", "!gto", "!igbt", "!powermosfet", "!powerdiode", "!latchingcurrent", "!holdingcurrent", "!gatetrigger", "!snubber", "!dvdt", "!didt", "!turnon", "!turnoff", "!commutation", "!reverserecovery", "!switchingdevice", "!safeoperating", "!ujt", "!seriesconnected", "!stringefficiency"],
  "Phase-Controlled Rectifiers": ["!firingangle", "!delayangle", "!triggeringangle", "!fullconverter", "!semiconverter", "!halfcontrolled", "!fullycontrolled", "!controlledrectifier", "!bridgerectifier", "!freewheeling", "!sourceinductance", "!overlapangle", "!dualconverter", "!sixpulse", "!threephasebridge", "!12pulse", "!displacementfactor", "!inputpowerfactor", "!distortionfactor", "!alpha", "!converter", "!thyristorbridge", "!uncontrolled", "!diodebridge", "!dclink"],
  "DC-DC Converters (Choppers)": ["!chopper", "!buck", "!boost", "!buckboost", "!cuk", "!flyback", "!forwardconverter", "!dcdc", "!dutycycle", "!dutyratio", "!continuousconduction", "!ccm", "!dcm", "!ripple", "!switchingfrequency", "!stepdown", "!stepup", "!dutycycle", "!switchingperiod"],
  "Inverters & AC Controllers": ["!inverter", "!vsi", "!csi", "!pwm", "!sinusoidalpwm", "!modulationindex", "!squarewave", "!quasisquare", "!180conduction", "!120conduction", "!harmonic", "!thd", "!acvoltagecontroller", "!accontroller", "!cycloconverter", "!integralcycle", "!fullbridge", "!halfbridge", "!hbridge", "!spwm", "!svpwm", "!fundamental"],
  "Electric Drives": ["!drive", "!speedcontrol", "!fourquadrant", "!regenerative", "!braking", "!pluggingn", "!dynamicbraking", "!motorload", "!loadtorque"],
 },
}

# parse weights
KW = {s: {t: [(k[1:] if k[0] == "!" else k, 3 if k[0] == "!" else 1) for k in kws]
          for t, kws in tops.items()} for s, tops in K.items()}
KW = {s: {t: [(re.sub(r"[^a-z0-9]", "", k.lower()), w) for k, w in kws] for t, kws in tops.items()} for s, tops in KW.items()}


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def hits(k, n, words):
    # short keywords must be whole words (spaces kept); long ones match inside space-stripped text
    if len(k) < 5:
        return min(len(re.findall(rf"\b{k}\b", words)), 2)
    return min(n.count(k), 2)


def score(text):
    n = norm(text)
    words = re.sub(r"[^a-z0-9]+", " ", text.lower())
    out = {}
    for s, tops in KW.items():
        ts = {t: sum(w * hits(k, n, words) for k, w in kws if k) for t, kws in tops.items()}
        out[s] = (sum(ts.values()), max(ts, key=ts.get) if any(ts.values()) else None, ts)
    return out


def classify(text):
    sc = score(text)
    ranked = sorted(sc.items(), key=lambda kv: -kv[1][0])
    (s1, (v1, t1, _)), (s2, (v2, _, _)) = ranked[0], ranked[1]
    conf = (v1 - v2) / (v1 + 1e-9) if v1 else 0
    return s1 if v1 else None, t1, round(conf, 2), s2


if __name__ == "__main__":
    base = sys.argv[1]
    rows = json.load(open(os.path.join(base, "questions.json"), encoding="utf-8"))
    over = {}
    p = os.path.join(base, "overrides.json")
    if os.path.exists(p):
        over = json.load(open(p, encoding="utf-8"))
    for r in rows:
        key = f"{r['set']}#{r['q']}"
        if r["section"] == "GA":
            r["subject"], r["topic"], r["conf"] = "General Aptitude", "GA", 1
            continue
        s, t, c, s2 = classify(r["text"][:900])
        r["subject"], r["topic"], r["conf"], r["alt"] = s, t, c, s2
        if key in over:
            o = over[key]
            r["subject"] = o[0]
            r["topic"] = o[1] if len(o) > 1 else score(r["text"][:900])[o[0]][1]
            r["conf"] = 1
    json.dump(rows, open(os.path.join(base, "classified.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(sum(1 for r in rows if r["section"] != "GA" and r["conf"] < 0.35), "low-confidence core questions")
