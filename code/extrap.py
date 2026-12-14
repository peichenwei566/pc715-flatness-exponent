"""Calibration-only choice of the exponent: fit a smooth curve to ln F on lags 51-97 only,
extrapolate it to lags 98-185, and take the power-law exponent that minimises the *predicted* loss."""
import json, sys, math, numpy as np
mom = json.load(open(sys.argv[1])); N = mom["sample_count"]; rows = mom["sums"]
k = np.array([r[0] for r in rows], float)
y = np.array([math.log(N * r[2]) - 2 * math.log(r[1]) for r in rows]); x = np.log(k / 51)
fit = k <= 97; ho = ~fit
def E(d):
    a = np.mean(y[fit] + d * x[fit]); return np.mean((y[ho] - a + d * x[ho]) ** 2)
v = x[ho] - x[fit].mean()
for deg in (1, 2, 3):
    c = np.polyfit(x[fit], y[fit], deg); yp = np.polyval(c, x[ho])
    d = -np.sum((yp - y[fit].mean()) * v) / np.sum(v * v)
    print(f"poly degree {deg} in ln r: predicted-optimal d = {d:.6f}, true held-out score {1e12*E(d):.4e}")
# alternative smooth forms fitted on calibration only
from numpy.linalg import lstsq
r = k / 51
for name, basis in [("a + b ln r + c r", lambda r: np.c_[np.ones_like(r), np.log(r), r]),
                    ("a + b ln r + c/r", lambda r: np.c_[np.ones_like(r), np.log(r), 1 / r]),
                    ("a + b ln r + c r^(2/3)", lambda r: np.c_[np.ones_like(r), np.log(r), r ** (2/3)])]:
    co = lstsq(basis(r[fit]), y[fit], rcond=None)[0]; yp = basis(r[ho]) @ co
    d = -np.sum((yp - y[fit].mean()) * v) / np.sum(v * v)
    print(f"{name}: d = {d:.6f}, true held-out score {1e12*E(d):.4e}")
