"""Split each (subject, topic) into microtopics by keyword -> ../Strategy/PYQ_Analysis/GATE_EE_Microtopic_Analysis.md (run from ocr_text/)
Each question gets the FIRST matching microtopic in list order (specific before generic), else 'Other / mixed'."""
import json, re, collections

# subject -> topic -> [(microtopic, keywords)]; keywords are matched like concepts.py:
# stripped to [a-z0-9]; < 5 chars -> whole word, else substring of the space-less text
M = {
 "Engineering Mathematics": {
  "Linear Algebra": [
   ("Eigenvalues & eigenvectors, Cayley-Hamilton", ["eigen", "characteristic equation", "cayley"]),
   ("Rank & systems of linear equations", ["rank", "no solution", "unique solution", "infinitely many", "consistent", "linearly independent", "linearly dependent", "linear equations", "nontrivial", "non-trivial"]),
   ("Determinant, inverse & special matrices", ["determinant", "inverse", "trace", "orthogonal", "symmetric", "skew", "matrix"])],
  "Calculus": [
   ("Maxima & minima", ["maximum", "minimum", "maxima", "minima", "stationary", "saddle"]),
   ("Mean value theorems & series", ["mean value", "rolle", "taylor", "maclaurin", "series", "converge", "sequence", "sum"]),
   ("Limits, continuity & differentiability", ["limit", "lim", "continuous", "differentiable", "hopital"]),
   ("Partial derivatives", ["partial"]),
   ("Definite integrals, area & volume", ["integral", "integrat", "area", "volume", "dx"])],
  "Differential Equations": [
   ("Partial differential equations", ["partial differential", "heat equation", "wave equation"]),
   ("First-order ODEs (exact, integrating factor)", ["first order", "first-order", "integrating factor", "exact", "separable"]),
   ("Higher-order linear ODEs (constant coefficients)", ["second order", "second-order", "d2y", "homogeneous", "auxiliary", "characteristic", "euler", "cauchy"]),
   ("ODE: general / initial-value problems", ["differential equation", "dy/dx", "initial condition", "initial value"])],
  "Complex Variables": [
   ("Contour integrals & residues", ["contour", "residue", "counterclockwise", "counter clockwise", "anticlockwise", "anti-clockwise", "closed path", "unit circle", "cauchy", "integral"]),
   ("Analytic functions & Cauchy-Riemann", ["analytic", "cauchy-riemann", "harmonic"]),
   ("Complex numbers & mappings", ["modulus", "argument", "complex number", "conjugate", "mapping", "bilinear"])],
  "Probability & Statistics": [
   ("Distributions (binomial, Poisson, normal, uniform, exponential)", ["poisson", "binomial", "normal", "gaussian", "exponential", "uniform", "distribution", "pdf", "cdf", "density function"]),
   ("Random variables: mean, variance, correlation", ["mean", "variance", "expected", "expectation", "random variable", "standard deviation", "median", "mode", "correlation"]),
   ("Basic & conditional probability", ["probability", "dice", "die", "coin", "ball", "conditional", "bayes", "independent"])],
  "Vector Calculus": [
   ("Line/surface integrals & Gauss/Stokes/Green theorems", ["line integral", "surface integral", "stokes", "green", "gauss", "divergence theorem", "closed curve"]),
   ("Gradient, divergence, curl", ["divergence", "curl", "gradient", "directional derivative", "solenoidal", "irrotational"])],
  "Numerical Methods": [
   ("Root finding (Newton-Raphson, bisection)", ["newton", "raphson", "bisection", "root"]),
   ("Numerical integration (trapezoidal, Simpson)", ["trapezoid", "simpson"]),
   ("Numerical ODE solutions (Euler, Runge-Kutta)", ["euler", "runge"])],
 },
 "Electric Circuits": {
  "Network Theorems & DC": [
   ("Maximum power transfer", ["maximum power", "max power", "maximum possible power"]),
   ("Thevenin / Norton equivalents", ["thevenin", "norton"]),
   ("Superposition, reciprocity, Tellegen, Millman", ["superposition", "reciprocity", "tellegen", "millman", "substitution theorem"]),
   ("Graph theory (tree, incidence, cut-set)", ["graph", "tree", "incidence matrix", "cutset", "cut-set", "tieset", "tie-set", "twig"]),
   ("AC phasor circuits & power (tagged here)", ["phasor", "complex power", "reactive power", "power factor", "rms", "impedance", "sinusoidal", "lagging", "leading", "reactance", "cos", "sin"]),
   ("Transients (tagged here)", ["switch", "t = 0", "t=0", "initially", "closed for a long", "at t"]),
   ("Dependent sources", ["dependent", "controlled source", "vccs", "ccvs", "vcvs", "cccs"]),
   ("Equivalent resistance, star-delta, ladders", ["star-delta", "delta-star", "star delta", "equivalent resistance", "ladder", "infinite"]),
   ("Nodal / mesh analysis, KCL / KVL", ["node", "nodal", "mesh", "kcl", "kvl", "loop"]),
   ("General circuit solving (figure-based)", ["current", "voltage", "resistance", "resistor", "power", "circuit", "source"])],
  "Transients (RL/RC/RLC)": [
   ("Second-order RLC (damping)", ["rlc", "damping", "critically", "underdamped", "overdamped", "second order", "second-order"]),
   ("Laplace-domain circuit analysis", ["laplace", "s-domain", "s domain"]),
   ("Switching at t = 0 (RL/RC)", ["switch", "t = 0", "t=0", "closed at", "opened at"]),
   ("Time constant, charging & discharging", ["time constant", "charging", "discharging", "charged", "initially"])],
  "Three-Phase Circuits": [
   ("Three-phase power & two-wattmeter", ["wattmeter", "three-phase power", "total power", "reactive power", "power factor", "active power", "complex power"]),
   ("Unbalanced loads, neutral & phase sequence", ["unbalanced", "neutral", "phase sequence", "abc", "acb"]),
   ("Balanced star / delta, line & phase quantities", ["star", "delta", "line voltage", "phase voltage", "line current", "balanced", "wye"])],
  "Two-Port Networks": [
   ("Interconnection & reciprocity / symmetry", ["cascade", "series", "parallel", "reciprocal", "symmetric"]),
   ("h / g (hybrid) parameters", ["h11", "h12", "h21", "h22", "h-parameter", "h parameter", "hybrid", "g11"]),
   ("ABCD (transmission) parameters", ["abcd", "transmission parameter"]),
   ("Z / Y parameters", ["z11", "z12", "z21", "z22", "y11", "y12", "y21", "y22", "impedance parameter", "admittance parameter", "z-parameter", "y-parameter", "z parameter", "y parameter"]),
   ("Port measurements (general two-port)", ["port"])],
  "AC Steady State & Resonance": [
   ("Resonance, Q-factor & bandwidth", ["resonan", "q-factor", "q factor", "quality factor", "bandwidth", "half power", "half-power", "selectivity"]),
   ("AC power & power factor", ["complex power", "active power", "reactive power", "power factor", "apparent", "real power", "average power"]),
   ("Phasor analysis & impedance", ["phasor", "impedance", "rms", "sinusoidal", "steady state", "admittance", "reactance"])],
  "Magnetically Coupled Circuits": [
   ("Mutual inductance & dot convention", ["mutual", "coupling", "dot", "coupled"]),
   ("Ideal transformer in circuits", ["ideal transformer", "turns ratio", "transformer"])],
 },
 "Electrical Machines": {
  "Transformers": [
   ("Autotransformer & parallel operation", ["autotransformer", "auto-transformer", "auto transformer", "parallel", "load sharing", "share"]),
   ("Three-phase connections & vector groups", ["vector group", "delta-star", "star-delta", "delta/star", "star/delta", "yd", "dy", "three-phase transformer", "three phase transformer", "phase shift", "scott", "open delta", "open-delta", "v-v"]),
   ("Efficiency & regulation", ["efficiency", "regulation"]),
   ("Equivalent circuit & OC/SC tests", ["open circuit", "open-circuit", "short circuit", "short-circuit", "equivalent circuit", "core loss", "copper loss", "no load", "no-load", "iron loss"]),
   ("Magnetics: core, inrush, hysteresis, eddy", ["inrush", "hysteresis", "eddy", "magnetizing", "magnetising", "flux", "frequency", "core"]),
   ("Construction, windings & general", ["transformer", "winding", "turns"])],
  "Induction Machines": [
   ("Single-phase induction motors", ["single phase", "single-phase", "capacitor start", "split phase", "double revolving"]),
   ("Starting, speed control & braking", ["starting", "starter", "v/f", "speed control", "rotor resistance", "slip ring", "slip-ring", "braking", "plugging", "star-delta"]),
   ("Torque-slip, maximum torque", ["torque", "breakdown", "pull-out", "pullout"]),
   ("Equivalent circuit, power flow, losses & efficiency", ["equivalent circuit", "rotor copper", "air gap", "air-gap", "airgap", "rotor input", "efficiency", "loss", "blocked rotor", "no load", "no-load", "circle diagram"]),
   ("Slip, speed & rotor frequency", ["slip", "synchronous speed", "rotor frequency", "pole", "rpm"])],
  "Synchronous Machines": [
   ("Salient pole / two-reaction theory", ["salient", "xd", "xq", "direct axis", "quadrature axis", "d-axis", "q-axis", "reluctance"]),
   ("Synchronization & parallel operation", ["synchroniz", "synchronis", "parallel", "sharing"]),
   ("Power angle & infinite bus", ["power angle", "load angle", "infinite bus", "maximum power", "torque angle", "delta"]),
   ("Excitation, V-curves & power factor", ["excitation", "v-curve", "v curve", "over-excited", "overexcited", "under-excited", "underexcited", "condenser", "field current", "leading", "lagging"]),
   ("EMF, synchronous reactance, regulation & tests", ["regulation", "synchronous reactance", "synchronous impedance", "open circuit", "short circuit", "emf", "mmf", "zpf", "potier", "generated voltage"])],
  "DC Machines": [
   ("Losses, efficiency & tests (Swinburne, Hopkinson)", ["swinburne", "hopkinson", "efficiency", "loss"]),
   ("Armature reaction & commutation", ["armature reaction", "commutation", "interpole", "compensating winding"]),
   ("Speed control & torque", ["speed control", "field weakening", "ward", "torque", "speed"]),
   ("EMF / back EMF & windings", ["back emf", "emf", "generated", "lap", "wave wound", "wave-wound", "conductors"]),
   ("Generator types & characteristics", ["shunt", "series", "compound", "separately excited", "characteristic", "magnetization", "magnetisation", "critical"])],
  "Electromechanical Energy Conversion & Special": [
   ("Energy, co-energy & force", ["energy", "co-energy", "coenergy", "force", "reluctance"]),
   ("Special machines (stepper, BLDC, universal)", ["stepper", "bldc", "brushless", "universal", "doubly"])],
 },
 "Signals & Systems": {
  "Signal Basics & LTI Systems": [
   ("Z-transform (tagged here)", ["z-transform", "z transform", "ztransform", "z-plane", "z plane"]),
   ("Laplace / transfer function (tagged here)", ["laplace", "transfer function", "roc", "region of convergence", "poles"]),
   ("Sampling (tagged here)", ["sampl", "nyquist rate", "aliasing"]),
   ("Fourier / frequency response (tagged here)", ["fourier", "spectrum", "frequency response", "dtft", "dft", "fft", "magnitude response", "phase response"]),
   ("LTI system properties (causal, BIBO, time-invariant, linear)", ["causal", "time invariant", "time-invariant", "bibo", "stable", "memoryless", "linear", "invertible"]),
   ("Convolution", ["convolution", "convolved"]),
   ("Impulse & step response, difference equations", ["impulse response", "step response", "unit impulse", "unit step", "difference equation", "differential equation"]),
   ("Signal energy, power, periodicity & operations", ["energy", "power", "periodic", "fundamental period", "even", "odd", "time scaling", "shift"])],
  "Fourier Series & Transform": [
   ("DTFT / DFT", ["dtft", "dft", "fft", "discrete time", "discrete-time"]),
   ("Fourier series coefficients & Parseval", ["fourier series", "coefficient", "harmonic", "parseval"]),
   ("Fourier transform & properties", ["fourier transform", "ctft", "transform"]),
   ("Filters & frequency selectivity", ["filter", "pass"])],
  "Laplace Transform": [
   ("ROC", ["roc", "region of convergence"]),
   ("Inverse, initial & final value", ["inverse", "initial value", "final value"]),
   ("Transfer function & poles", ["poles", "transfer function"]),
   ("Laplace pairs & properties", ["laplace", "transform"])],
  "Sampling": [("Sampling, Nyquist rate & aliasing", ["sampl", "nyquist", "aliasing"])],
  "Z-Transform": [("ROC & inverse Z", ["roc", "inverse", "z-transform", "z transform"])],
 },
 "Power Systems": {
  "Per-Unit, Ybus & Load Flow": [
   ("Load flow (Gauss-Seidel, Newton-Raphson, bus types)", ["gauss-seidel", "gauss seidel", "newton-raphson", "newton raphson", "load flow", "power flow", "slack", "pv bus", "pq bus", "jacobian"]),
   ("Ybus / Zbus formation", ["ybus", "y-bus", "y bus", "zbus", "z-bus", "bus admittance", "bus impedance", "admittance matrix"]),
   ("Per-unit system", ["per unit", "per-unit", "pu", "base"]),
   ("Power transfer between buses", ["active power", "reactive power", "sending", "receiving", "power angle"])],
  "Faults & Symmetrical Components": [
   ("Neutral grounding", ["grounding", "earthing", "petersen"]),
   ("Unsymmetrical faults (LG, LL, LLG)", ["single line to ground", "line-to-ground", "line to ground", "lg fault", "line to line", "line-to-line", "double line", "unsymmetrical", "line-ground", "phase-to-ground"]),
   ("Sequence components & networks", ["zero sequence", "zero-sequence", "positive sequence", "positive-sequence", "negative sequence", "negative-sequence", "sequence", "symmetrical component"]),
   ("Symmetrical (3-phase) faults & fault MVA", ["three phase fault", "three-phase fault", "symmetrical fault", "fault mva", "fault level", "short circuit mva", "subtransient", "sub-transient", "fault"])],
  "Transmission Lines & Parameters": [
   ("HVDC", ["hvdc"]),
   ("Corona, insulators, cables & sag", ["corona", "insulator", "string efficiency", "cable", "sag"]),
   ("Compensation & reactive power control", ["compensat", "shunt reactor", "series capacitor", "svc", "statcom", "facts"]),
   ("SIL, Ferranti effect & travelling waves", ["surge impedance", "sil", "ferranti", "travelling wave", "traveling wave", "propagation", "reflection"]),
   ("Inductance & capacitance (GMR / GMD)", ["gmr", "gmd", "inductance", "capacitance", "bundle", "transposition", "spacing"]),
   ("ABCD & line models (short / medium / long)", ["abcd", "short line", "medium line", "long line", "nominal", "sending end", "receiving end", "sending-end", "receiving-end"]),
   ("Line performance (general)", ["transmission line", "line", "km"])],
  "Stability, Economic Dispatch & Control": [
   ("Economic dispatch & incremental cost", ["economic", "incremental cost", "fuel cost", "cost", "lagrange", "penalty"]),
   ("Load frequency control, droop & governor", ["droop", "governor", "agc", "load frequency", "speed regulation", "tie line", "tie-line", "frequency"]),
   ("Swing equation, equal-area & inertia", ["swing", "equal area", "equal-area", "inertia", "critical clearing", "transient stability", "accelerating"]),
   ("Steady-state stability limit", ["steady state stability", "steady-state stability", "stability limit", "maximum power"])],
  "Protection & Switchgear": [
   ("Lightning & surge arresters", ["lightning", "arrester", "bil", "insulation coordination"]),
   ("Circuit breakers (restriking, recovery voltage)", ["circuit breaker", "restriking", "recovery", "arc", "interrupt"]),
   ("Relays (overcurrent, distance, differential)", ["relay", "distance", "overcurrent", "over-current", "differential", "mho", "plug setting", "time multiplier"])],
 },
 "Control Systems": {
  "Block Diagram, SFG & Transfer Function": [
   ("Root locus / Routh stability (tagged here)", ["root locus", "root-locus", "breakaway", "routh"]),
   ("Signal flow graph & Mason's rule", ["signal flow", "mason", "forward path"]),
   ("Block diagram reduction", ["block diagram"]),
   ("Sensitivity & effect of feedback", ["sensitivity", "disturbance"]),
   ("Transfer function, poles & zeros", ["transfer function", "poles", "zeros", "closed loop", "closed-loop", "open loop", "open-loop", "feedback"])],
  "Stability: Routh & Root Locus": [
   ("Root locus", ["root locus", "root-locus", "breakaway", "break-away", "asymptote", "centroid", "departure", "arrival"]),
   ("Routh-Hurwitz & range of K", ["routh", "range of k", "marginally", "for stability", "oscillat", "right half", "rhp", "stable", "stability", "characteristic equation"])],
  "Frequency Response (Bode/Nyquist/Polar)": [
   ("Nyquist & polar plots", ["nyquist", "polar", "encircle"]),
   ("Gain & phase margin", ["gain margin", "phase margin", "crossover", "cross-over"]),
   ("Bode plots", ["bode", "corner", "db", "decade", "asymptotic"]),
   ("Resonant peak, bandwidth & Nichols", ["resonant", "nichols", "bandwidth"])],
  "State Space": [
   ("Controllability & observability", ["controllab", "observab"]),
   ("State transition matrix & solution", ["state transition", "zero input", "zero-input", "solution"]),
   ("State model & transfer function, eigenvalues", ["state space", "state-space", "state variable", "eigen", "transfer function", "matrix"])],
  "Time Response & Steady-State Error": [
   ("Steady-state error, system type & error constants", ["steady state error", "steady-state error", "error constant", "kp", "kv", "ka", "ramp", "parabolic"]),
   ("Second-order specs (damping, overshoot, settling)", ["damping", "overshoot", "settling", "rise time", "peak time", "natural frequency", "underdamped", "zeta"]),
   ("First-order & step response", ["first order", "first-order", "time constant", "step response", "unit step"])],
  "Compensators & Controllers": [
   ("Lead / lag compensators", ["lead", "lag", "compensator"]),
   ("P / PI / PD / PID controllers", ["pid", "proportional", "integral", "derivative", "controller"])],
 },
 "Analog Electronics": {
  "BJT & MOSFET (Biasing, Small-Signal)": [
   ("Current mirrors & differential amplifiers", ["current mirror", "differential", "cmrr", "cmos"]),
   ("Small-signal model & gain (gm, hybrid-pi)", ["small signal", "small-signal", "gm", "transconductance", "hybrid", "early voltage", "voltage gain", "gain", "amplifier"]),
   ("MOSFET biasing & operating region", ["mosfet", "nmos", "pmos", "threshold", "vth", "drain", "triode", "kn", "fet"]),
   ("BJT biasing & operating region", ["bjt", "npn", "pnp", "beta", "vbe", "vce", "collector", "emitter", "active region", "saturation", "cutoff", "transistor", "biased", "region"])],
  "Diode Circuits": [
   ("Zener diodes & regulators", ["zener", "regulator"]),
   ("Clippers & clampers", ["clipper", "clamper", "clamp", "clip", "limiter"]),
   ("Rectifiers & filters", ["rectifier", "half wave", "half-wave", "full wave", "full-wave", "bridge", "ripple", "filter", "peak inverse"]),
   ("Diode characteristics & models", ["diode", "forward", "reverse", "saturation current", "thermal voltage", "ideality", "junction", "led", "solar", "photo"])],
  "Op-Amp Circuits": [
   ("Non-ideal op-amp (finite gain, offset, slew, GBW)", ["slew", "offset", "gain bandwidth", "gain-bandwidth", "finite", "open loop gain", "open-loop gain", "bias current", "unity gain"]),
   ("Comparators, Schmitt triggers & multivibrators", ["comparator", "schmitt", "hysteresis", "astable", "square wave", "multivibrator"]),
   ("Integrators, differentiators & active filters", ["integrator", "differentiator", "filter", "low pass", "low-pass", "high pass", "high-pass", "band pass", "band-pass"]),
   ("Difference / instrumentation / precision circuits", ["difference", "instrumentation", "cmrr", "precision", "log"]),
   ("Inverting / non-inverting / summing amplifiers", ["inverting", "summing", "gain", "virtual", "op-amp", "opamp", "operational"])],
  "Amplifiers, Feedback & Oscillators": [
   ("Oscillators", ["oscillat", "barkhausen", "wien", "colpitts", "hartley", "phase shift", "crystal"]),
   ("555 timer", ["555", "timer", "monostable"]),
   ("Power amplifiers (class A/B/AB)", ["class a", "class b", "class ab", "push pull", "push-pull", "power amplifier"]),
   ("Feedback amplifiers", ["feedback", "loop gain", "desensitivity"]),
   ("Amplifier frequency response & Miller effect", ["miller", "bandwidth", "3db", "3 db", "cutoff", "frequency response"])],
 },
 "Digital Electronics": {
  "Boolean Algebra & Logic Gates": [
   ("K-map & minimization", ["k-map", "kmap", "karnaugh", "minimiz", "minimal", "simplif", "don't care", "dont care", "minterm", "maxterm", "sop", "pos"]),
   ("Logic gate circuits & realization (TTL/CMOS)", ["nand", "nor", "xor", "xnor", "realiz", "ttl", "cmos", "fan-out", "fanout", "gate"]),
   ("Boolean expressions & truth tables", ["boolean", "expression", "function", "truth table", "logic", "output"])],
  "Combinational Circuits": [
   ("Multiplexers", ["mux", "multiplexer"]),
   ("Decoders & encoders", ["decoder", "encoder"]),
   ("Adders & subtractors", ["adder", "subtractor"])],
  "Sequential Circuits": [
   ("Counters", ["counter", "mod", "ripple", "ring", "johnson"]),
   ("Shift registers & state machines", ["shift register", "sequence", "state diagram", "fsm", "next state"]),
   ("Flip-flops & latches", ["flip-flop", "flip flop", "flipflop", "jk", "latch", "sr", "clock", "clk", "q0", "q1", "q2"])],
  "Number Systems, ADC/DAC & Microprocessor": [
   ("ADC / DAC", ["adc", "dac", "analog to digital", "analog-to-digital", "digital to analog", "digital-to-analog", "successive", "flash", "quantiz", "quantis", "r-2r", "resolution"]),
   ("Microprocessor (8085)", ["8085", "microprocessor", "instruction", "register", "accumulator", "memory", "opcode", "mvi", "mov"]),
   ("Number systems & codes", ["binary", "hex", "octal", "bcd", "gray", "complement", "signed"])],
 },
 "Electrical & Electronic Measurements": {
  "Instruments (PMMC/MI/Dynamometer)": [
   ("Range extension (shunts & multipliers)", ["shunt", "multiplier", "range extension", "full scale", "full-scale"]),
   ("Meter readings for non-sinusoidal waveforms (avg / rms)", ["rms", "average", "form factor", "reads", "reading", "peak"]),
   ("Instrument types & torque (PMMC, MI, dynamometer)", ["pmmc", "moving coil", "moving iron", "dynamometer", "thermocouple", "rectifier type", "electrostatic"])],
  "Errors, CRO & Digital Instruments": [
   ("CRO & Lissajous figures", ["cro", "oscilloscope", "lissajous", "probe"]),
   ("Digital meters & counters", ["digital", "dvm", "dmm", "counter", "digit"]),
   ("Errors, accuracy & loading", ["error", "limiting", "accuracy", "uncertaint", "standard deviation", "precision", "resolution", "loading"])],
  "Bridges": [
   ("AC bridges (Schering, Maxwell, Hay, Anderson, Wien)", ["schering", "maxwell", "hay", "anderson", "wien", "owen", "de sauty", "desauty", "ac bridge"]),
   ("DC bridges (Wheatstone, Kelvin)", ["wheatstone", "kelvin"]),
   ("Bridge balance (general)", ["bridge", "balance"])],
  "Power & Energy Measurement": [
   ("Energy meters", ["energy meter", "kwh", "revolution", "creep", "meter constant"]),
   ("Wattmeters & two-wattmeter method", ["wattmeter"])],
  "Instrument Transformers": [
   ("Current transformers (CT)", ["current transformer", "ct"]),
   ("Potential transformers (PT)", ["potential transformer", "pt", "voltage transformer"])],
 },
 "Power Electronics": {
  "Power Devices": [
   ("Series / parallel operation & strings", ["series", "parallel", "string", "sharing"]),
   ("Diode reverse recovery", ["reverse recovery", "recovery"]),
   ("Switching & conduction losses (IGBT, MOSFET)", ["switching loss", "conduction loss", "turn on", "turn-on", "turn off", "turn-off", "energy loss", "igbt", "mosfet", "loss"]),
   ("SCR triggering, ratings & snubbers", ["latching", "holding", "gate", "trigger", "dv/dt", "di/dt", "dvdt", "didt", "snubber", "scr", "thyristor", "triac", "gto"])],
  "Phase-Controlled Rectifiers": [
   ("Source inductance & overlap", ["source inductance", "overlap", "commutation"]),
   ("Input power factor & harmonics", ["power factor", "displacement", "distortion", "harmonic", "thd"]),
   ("Three-phase controlled rectifiers", ["three phase", "three-phase", "six pulse", "six-pulse", "3-phase"]),
   ("Single-phase controlled rectifiers", ["single phase", "single-phase", "half wave", "half-wave", "full wave", "semiconverter", "semi-converter", "full converter", "fully controlled", "half controlled"]),
   ("Uncontrolled (diode) rectifiers", ["diode", "uncontrolled"])],
  "DC-DC Converters (Choppers)": [
   ("Buck-boost, Cuk, flyback & isolated", ["buck-boost", "buck boost", "buckboost", "cuk", "flyback", "forward converter", "isolated"]),
   ("CCM / DCM boundary & ripple", ["dcm", "ccm", "discontinuous", "critical", "ripple", "boundary"]),
   ("Boost converter", ["boost", "step up", "step-up"]),
   ("Buck converter / chopper", ["buck", "step down", "step-down", "chopper", "duty", "converter", "switch"])],
  "Inverters & AC Controllers": [
   ("AC voltage controllers & cycloconverters", ["ac voltage", "ac controller", "cyclo", "integral cycle", "triac"]),
   ("PWM & modulation index", ["pwm", "modulation index", "carrier"]),
   ("Square-wave inverters & harmonics", ["square wave", "square-wave", "harmonic", "thd", "fundamental", "180", "120", "quasi"]),
   ("Inverter topologies (half / full bridge, 3-phase, VSI / CSI)", ["full bridge", "full-bridge", "half bridge", "half-bridge", "three-phase", "vsi", "csi", "inverter"])],
  "Electric Drives": [
   ("DC drives", ["dc motor", "separately excited", "armature"]),
   ("Induction motor drives", ["induction", "v/f"])],
 },
 "Electromagnetic Fields": {
  "Electrostatics": [
   ("Method of images", ["image", "grounded plane", "conducting plane"]),
   ("Capacitance & dielectrics, boundary conditions", ["capacitance", "capacitor", "dielectric", "permittivity", "boundary"]),
   ("Potential, energy & Laplace/Poisson", ["potential", "work", "energy", "equipotential", "laplace", "poisson"]),
   ("Charge distributions, E-field & Gauss's law", ["point charge", "line charge", "surface charge", "charge density", "coulomb", "electric field", "gauss", "charge"])],
  "Magnetostatics & Inductance": [
   ("Inductance & magnetic energy", ["inductance", "magnetic energy", "mutual"]),
   ("Magnetic force (Lorentz)", ["force", "lorentz"]),
   ("Biot-Savart, Ampere's law & H/B fields", ["biot", "ampere", "magnetic field", "flux density", "loop", "solenoid", "filament"]),
   ("Magnetic boundaries & circuits", ["reluctance", "permeability", "boundary"])],
  "Maxwell's Equations & Waves": [
   ("Maxwell's equations, Faraday & displacement current", ["maxwell", "displacement current", "faraday", "induced"]),
   ("EM waves & Poynting vector", ["wave", "poynting", "propagation"])],
 },
}

norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
words = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower())
def match(kws, n, w):
    return any(re.search(rf"\b{k}\b", w) if len(k) < 5 else k in n for k in map(norm, kws) if k)

rows = [r for r in json.load(open('classified.json', encoding='utf-8')) if r['subject'] != 'General Aptitude']
years = sorted({r['year'] for r in rows})
recent = [y for y in years if y >= 2016]
sets = collections.defaultdict(set)
for r in rows: sets[r['year']].add(r['set'])
OTHER = 'Other / mixed (no keyword match)'
for r in rows:
    n, w = norm(r['text'][:900]), words(r['text'][:900])
    r['micro'] = next((mt for mt, kws in M.get(r['subject'], {}).get(r['topic'], []) if match(kws, n, w)), OTHER)

agg = collections.defaultdict(lambda: dict(q=0, q16=0, marks16=0.0, yrs=set(), last=0))
for r in rows:
    a = agg[(r['subject'], r['topic'], r['micro'])]
    a['q'] += 1; a['last'] = max(a['last'], r['year'])
    if r['year'] in recent:
        a['q16'] += 1; a['yrs'].add(r['year']); a['marks16'] += r['marks'] / len(sets[r['year']]) / len(recent)
# self-check: every question counted exactly once
assert sum(a['q'] for a in agg.values()) == len(rows)

subj_m = collections.defaultdict(float); top_m = collections.defaultdict(float)
for (s, t, _), a in agg.items(): subj_m[s] += a['marks16']; top_m[(s, t)] += a['marks16']
unmatched = sum(a['q'] for (s, t, mt), a in agg.items() if mt == OTHER)
row = lambda name, a: f"| {name} | {a['marks16']:.2f} | {len(a['yrs'])}/{len(recent)} | {a['q16']} | {a['q']} | {a['last']} |"

out = ['# GATE EE – Microtopic Analysis (2007–2026)', '',
       'Every core question (General Aptitude excluded) is split from its topic into one **microtopic** by keyword matching. '
       'Within each topic the list is ordered from specific to generic, and a question takes the first microtopic it matches.', '',
       '**How to read it**',
       '- **Avg marks 16–26**: average marks per paper over the last 11 years. Multi-session years are averaged.',
       '- **Years asked**: how many of the last 11 papers had at least one question on it.',
       '- **Last asked**: the most recent year it appeared.',
       f'- **Accuracy:** keyword-based, so treat it as a guide. {unmatched} of {len(rows)} questions ({unmatched / len(rows):.0%}) matched no keyword and are listed as "Other / mixed" (usually circuit-figure questions whose text was lost in OCR). '
       'Rows marked "(tagged here)" are questions the topic classifier put in a catch-all topic that really belong to a neighbouring topic.',
       '- Generated by `ocr_text/scripts/microtopics.py`; topic totals match `GATE_EE_Topic_by_Year.md`.', '',
       '## Top 40 microtopics overall (by avg marks, 2016–26)', '',
       '| # | Microtopic | Subject → Topic | Avg marks 16–26 | Years asked | Last asked |', '|---:|---|---|---:|---:|---:|']
ranked = sorted(((k, a) for k, a in agg.items() if k[2] != OTHER), key=lambda x: -x[1]['marks16'])
for i, ((s, t, mt), a) in enumerate(ranked[:40], 1):
    out.append(f"| {i} | {mt} | {s} → {t} | {a['marks16']:.2f} | {len(a['yrs'])}/{len(recent)} | {a['last']} |")
out.append('')
for s in sorted(subj_m, key=lambda s: -subj_m[s]):
    out += [f'## {s} (≈{subj_m[s]:.1f} marks/paper)', '']
    for t in sorted({t for (s2, t) in top_m if s2 == s}, key=lambda t: -top_m[(s, t)]):
        out += [f'### {t} (≈{top_m[(s, t)]:.1f})', '',
                '| Microtopic | Avg marks 16–26 | Years asked | Qs 2016–26 | Qs 2007–26 | Last asked |', '|---|---:|---:|---:|---:|---:|']
        items = sorted(((mt, a) for (s2, t2, mt), a in agg.items() if (s2, t2) == (s, t)), key=lambda x: (x[0] == OTHER, -x[1]['marks16'], -x[1]['q']))
        out += [row(mt, a) for mt, a in items] + ['']
open('../Strategy/PYQ_Analysis/GATE_EE_Microtopic_Analysis.md', 'w', encoding='utf-8').write('\n'.join(out))
print(f'unmatched {unmatched}/{len(rows)}')
for (s, t), v in sorted(top_m.items(), key=lambda x: -x[1]):
    o = agg.get((s, t, OTHER), {'q': 0})['q']; tot = sum(a['q'] for k, a in agg.items() if k[:2] == (s, t))
    print(f'{o:3}/{tot:3} other | {s[:20]:20} | {t}')
