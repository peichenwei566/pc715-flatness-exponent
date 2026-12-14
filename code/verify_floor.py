"""PC-715: rigorous check (interval arithmetic) that NO exponent can score below 34,465,169 on this benchmark,
and that d = 61/431 reaches exactly that score.  The held-out loss is the parabola
E(d) = (Suu + 2 d Suv + d^2 Svv)/88, so min_d E = (Suu - Suv^2/Svv)/88."""
import json, sys
from mpmath import iv
iv.dps = 60
mom = json.load(open(sys.argv[1])); N = mom["sample_count"]; rows = mom["sums"]
xs = [iv.log(iv.mpf(l) / 51) for l, _, _ in rows]
ys = [iv.log(iv.mpf(N * s4) / (s2 * s2)) for _, s2, s4 in rows]
fit = [i for i, r in enumerate(rows) if r[0] <= 97]; ho = [i for i, r in enumerate(rows) if r[0] > 97]
xb = sum(xs[i] for i in fit) / len(fit); yb = sum(ys[i] for i in fit) / len(fit)
u = [ys[i] - yb for i in ho]; v = [xs[i] - xb for i in ho]
Suu = sum(a * a for a in u); Suv = sum(a * b for a, b in zip(u, v)); Svv = sum(b * b for b in v)
Emin = 10 ** 12 * (Suu - Suv * Suv / Svv) / len(ho)
d = iv.mpf(61) / 431
Ed = 10 ** 12 * (Suu + 2 * d * Suv + d * d * Svv) / len(ho)
dstar = -Suv / Svv
print("10^12 * min_d E(d) in [%s, %s]" % (Emin.a, Emin.b))
print("10^12 * E(61/431)  in [%s, %s]" % (Ed.a, Ed.b))
print("minimiser d* in [%s, %s]" % (dstar.a, dstar.b))
assert Emin.a > 34465168 and Ed.b < 34465169
print("OK: every exponent has score >= 34465169 (ceiling), and 61/431 has score 34465169")
