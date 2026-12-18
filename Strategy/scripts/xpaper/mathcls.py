"""Maths detection + topic for any GATE paper. Reuses eeclassify.score for EE-subject competition."""
import re, json, sys, collections
import eeclassify as ec

T = {
 "Linear Algebra": ["eigen", "!eigenvalue", "!determinant", "!rankof", "matrix", "!linearlyindependent", "!systemoflinearequations", "!nontrivialsolution", "!hermitian", "!skewsymmetric", "!orthogonalmatrix", "!cayley", "!vectorspace", "inverseof", "trace", "!linearequations", "!nullspace", "!inconsistent", "!uniquesolution", "!infinitelymanysolutions"],
 "Calculus": ["!lim", "!limit", "derivative", "!maxima", "!minima", "!maximumvalue", "!minimumvalue", "!taylorseries", "!maclaurin", "!meanvaluetheorem", "!rolle", "integral", "!doubleintegral", "!tripleintegral", "!partialderivative", "!converge", "!seriesexpansion", "!powerseries", "!infiniteseries", "dx", "!areaenclosed", "!areabounded", "!volumeof", "!inflection", "!differentiable", "!continuousat", "!stationarypoint", "!saddle", "!integrate", "!improperintegral", "!localmaximum", "!localminimum", "!globalm"],
 "Vector Calculus": ["!divergence", "!curl", "!gradient", "!lineintegral", "!surfaceintegral", "!stokes", "!greenstheorem", "!divergencetheorem", "!directionalderivative", "!vectorfield", "!irrotational", "!solenoidal", "!unitnormal", "!scalarfield"],
 "Differential Equations": ["!differentialequation", "d2y", "!dydx", "!particularsolution", "!generalsolution", "!initialcondition", "!integratingfactor", "!complementaryfunction", "!heatequation", "!waveequation", "!laplaceequation", "!boundarycondition", "!auxiliaryequation", "!odes", "!pde", "!ode", "!homogeneous"],
 "Complex Variables": ["!analytic", "!residue", "!contour", "!cauchyriemann", "!cauchysintegral", "!complexvariable", "!counterclockwise", "!anticlockwise", "!complexnumber", "!complexplane", "!singularit", "!laurent", "!polesof", "conjugate", "modulus", "imaginary"],
 "Probability & Statistics": ["!probability", "!randomvariable", "!variance", "!expectedvalue", "!dice", "die", "!coin", "!toss", "!poisson", "!binomial", "!gaussian", "!normaldistribution", "!normallydistributed", "!uniformlydistributed", "!standarddeviation", "pdf", "cdf", "!probabilitydensity", "!independentevents", "!drawn", "balls", "!median", "!regression", "!correlationcoefficient", "!samplemean", "!samplevariance", "mean", "!exponentiallydistributed", "!cumulativedistribution"],
 "Numerical Methods": ["!newtonraphson", "!trapezoidal", "!simpson", "!numericalintegration", "iteration", "!initialguess", "!eulersmethod", "!eulermethod", "!rungekutta", "!bisection", "!secant", "!gausselimination", "!stepsize", "!forwarddifference", "!truncationerror", "!luDecomposition", "!regulafalsi", "iterative"],
 "Transforms": ["!laplacetransform", "!fouriertransform", "!fourierseries", "!ztransform", "!inverselaplace"],
}
TW = {t: [(re.sub(r"[^a-z0-9]", "", (k[1:] if k[0] == "!" else k).lower()), 3 if k[0] == "!" else 1) for k in ks] for t, ks in T.items()}
# domain words that signal an applied (non-maths) question in any paper; weight 2 each, capped per word
DOM = ["beam", "soil", "stress", "strain", "fluid", "pipe", "heat", "temperature", "pressure", "concrete", "steel", "water", "velocity", "reactor",
       "distillation", "thermodynamic", "machining", "gear", "noise", "randomprocess", "autocorrelation", "powerspectral", "modulation", "bits", "channel",
       "signal", "circuit", "voltage", "current", "transistor", "amplifier", "sensor", "thermocouple", "strain gauge", "flow", "load", "mass", "force",
       "kg", "kn", "mpa", "column", "traffic", "rainfall", "catalyst", "reaction", "mole", "kmol", "compressor", "turbine", "engine", "fuel", "cost",
       "efficiency", "transfer function", "system", "filter", "frequency", "spring", "friction", "bearing", "survey", "cutting", "weld", "casting",
       "inventory", "plasticity", "liquid", "levelling", "staff", "bench", "reading", "sieve", "grain", "yield", "moles", "conversion", "sewage", "sampler", "kpa", "pavement", "girder", "irc", "effective", "depth", "mm", "kn", "m3", "discharge", "settlement", "aggregate", "cement", "flood", "hydrograph", "runoff", "aquifer", "footing", "pile", "truss", "slab", "bitumen", "vehicle", "lane", "rock", "clay", "sand", "porosity", "permeability", "consolidation", "shear", "moment", "deflection", "demand", "production", "cash", "drag", "reynolds", "nusselt", "boiling", "enthalpy", "entropy", "combustion", "sewage", "bod"]
DOMN = [re.sub(r"[^a-z0-9]", "", d) for d in DOM]

def mscore(text):
    n = ec.norm(text); w = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return {t: sum(wt * ec.hits(k, n, w) for k, wt in kws) for t, kws in TW.items()}, n, w

def classify(text, paper):
    ts, n, w = mscore(text)
    m = sum(ts.values())
    dom = sum(3 * ec.hits(k, n, w) for k in DOMN)
    # competition from EE-type subjects (only meaningful for EE/EC/IN)
    sc = ec.score(text); ee_other = max(v[0] for s, v in sc.items() if s != "Engineering Mathematics")
    other = max(dom, ee_other if paper in ("EE", "EC", "IN") else dom)
    is_m = m >= 3 and m >= 1.3 * other
    top = max(ts, key=ts.get) if is_m else None
    return is_m, top, m, other

if __name__ == "__main__":
    pass
