"""PC-715: flatness exponent. Calibration-only fits (lags 51-97) versus the held-out loss E(d)."""
import json, sys, math
from fractions import Fraction
import numpy as np
mom = json.load(open(sys.argv[1]))
N = mom["sample_count"]; rows = mom["sums"]
k = np.array([r[0] for r in rows], float)
y = np.array([math.log(N * r[2]) - 2 * math.log(r[1]) for r in rows])
x = np.log(k / 51)
fit = k <= 97; ho = ~fit
def E(d):
    a = np.mean(y[fit] + d * x[fit]); return np.mean((y[ho] - a + d * x[ho]) ** 2)
# E(d) is quadratic in d: residual_k = (y_k - ybar_fit) + d (x_k - xbar_fit)
u = y[ho] - y[fit].mean(); v = x[ho] - x[fit].mean()
dstar = -np.sum(u * v) / np.sum(v * v)
print("held-out optimum d* =", dstar, "score", 1e12 * E(dstar))
print("Yakhot 925/6996 =", 925 / 6996, "score", 1e12 * E(925 / 6996))
# calibration-only estimates of the exponent (no held-out lag used)
sl = -np.polyfit(x[fit], y[fit], 1)[0]
print("calibration OLS slope (51-97) d =", sl, "score", 1e12 * E(sl))
for lo, hi in [(51, 74), (74, 97), (51, 60), (60, 97), (80, 97)]:
    s = (k >= lo) & (k <= hi); d = -np.polyfit(x[s], y[s], 1)[0]
    print(f"  slope on {lo}-{hi}: d={d:.6f} score {1e12*E(d):.4e}")
# local slope trend within calibration window: quadratic fit in log r
c2, c1, c0 = np.polyfit(x[fit], y[fit], 2)
print("quadratic fit on calibration: y = c0 + c1 x + c2 x^2:", c0, c1, c2)
for name, d in [("K41", 0.0), ("K62 mu=0.25", 2 * (2/3 + 0.25*2/18) - (4/3 - 0.25*4/18)), ("She-Leveque", 2 * (2/9 + 2*(1-(2/3)**(2/3))) - (4/9 + 2*(1-(2/3)**(4/3))))]:
    print(name, d, "score", 1e12 * E(d))
ds = np.linspace(0.05, 0.2, 16)
print([(round(d, 3), f"{1e12*E(d):.3e}") for d in ds])
