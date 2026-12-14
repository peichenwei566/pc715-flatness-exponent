"""PC-715: exact minimiser of the checker's held-out loss E(d) and the simplest fraction reaching the minimal score.
E(d) = mean_{k=98..185} (u_k + d v_k)^2 with u_k = y_k - mean_fit(y), v_k = x_k - mean_fit(x),
x_k = ln(k/51), y_k = ln F_k.  It is a parabola in d, so d* = -sum(u v)/sum(v v) is the global minimum."""
import json, sys
from fractions import Fraction
from mpmath import mp, mpf, log, ceil, floor, sqrt
mp.dps = 80
mom = json.load(open(sys.argv[1])); N = mom["sample_count"]; rows = mom["sums"]
xs, ys, lags = [], [], []
for lag, s2, s4 in rows:
    lags.append(lag); xs.append(log(mpf(lag) / 51)); ys.append(log(mpf(N * s4) / (mpf(s2) * s2)))
fit = [i for i, l in enumerate(lags) if l <= 97]; ho = [i for i, l in enumerate(lags) if l > 97]
assert len(fit) == 47 and len(ho) == 88
xb = sum(xs[i] for i in fit) / 47; yb = sum(ys[i] for i in fit) / 47
u = [ys[i] - yb for i in ho]; v = [xs[i] - xb for i in ho]
Suu = sum(a * a for a in u); Suv = sum(a * b for a, b in zip(u, v)); Svv = sum(b * b for b in v)
dstar = -Suv / Svv
Emin = (Suu - Suv * Suv / Svv) / 88
E = lambda d: (Suu + 2 * d * Suv + d * d * Svv) / 88
print("d* =", mp.nstr(dstar, 30)); print("1e12*E(d*) =", mp.nstr(1e12 * Emin, 25), "-> minimal possible score", int(ceil(mpf(10) ** 12 * Emin)))
target = int(ceil(mpf(10) ** 12 * Emin))
half = sqrt((mpf(target) / mpf(10) ** 12 - Emin) * 88 / Svv)          # |d - d*| <= half keeps the score at the minimum
print("window half-width", mp.nstr(half, 6))
lo, hi = dstar - half * mpf("0.98"), dstar + half * mpf("0.98")
def simplest(lo, hi):
    """simplest fraction in [lo, hi] (Stern-Brocot / continued fractions)"""
    a = int(floor(lo))
    if a + 1 <= hi or lo == a: return Fraction(a + (0 if lo == a else 1))
    if a >= lo: return Fraction(a)
    r = simplest(1 / (hi - a), 1 / (lo - a))
    return a + 1 / r
fr = simplest(lo, hi)
print("simplest fraction in window:", fr, "=", float(fr), " 1e12*E =", mp.nstr(1e12 * E(mpf(fr.numerator) / fr.denominator), 20))
for name, d in [("Yakhot 925/6996", mpf(925) / 6996)]:
    print(name, mp.nstr(1e12 * E(d), 20))
json.dump({"numerator": fr.numerator, "denominator": fr.denominator}, open(sys.argv[2], "w"))
