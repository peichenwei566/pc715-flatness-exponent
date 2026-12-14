# PC-715 (checked sub-question): held-out flatness exponent on the JHTDB isotropic4096 cuts

**Result.** For the checker's benchmark (power law F(r) ∝ r^(-d) for the longitudinal flatness F = S4/S2², amplitude
calibrated on lags 51–97, squared log error scored on held-out lags 98–185) the exponent

    d = 61/431 = 0.1415313...

has score **34,465,169**; the record line of the task is 73,923,352 (Yakhot mean-field curve, d = 925/6996 = 0.13222).
Official checker output (`check_output.txt`):

    {"valid": true, "level": "A", "milestone": "L3", "score": 34465169, "objective": 34465169,
     "objective_lower_bound": 34465169, "improves_record": true,
     "message": "Certified lower error on the fixed held-out scales"}

**This score is the floor of the benchmark.** With x_k = ln(k/51), y_k = ln F_k, u_k = y_k − mean_fit(y) and
v_k = x_k − mean_fit(x), the checker's loss is the parabola

    E(d) = (1/88) Σ_{k=98..185} (u_k + d v_k)²,

so its global minimum is at d* = −Σu v / Σv² = 0.14153160005541601894… with 10¹²·E(d*) = 34465168.3084….
No exponent can therefore score below ⌈34465168.3084…⌉ = 34,465,169. `code/verify_floor.py` proves both statements
with interval arithmetic (60 digits) from the package's fixed moment table. 61/431 is the fraction of smallest
denominator inside the window |d − d*| ≤ 1.23·10⁻⁶ in which the score stays at this floor.

## What this is and what it is not

- The exponent is the **least-squares optimum of the benchmark's own held-out loss**. It was obtained by fitting
  to the held-out lags, which the task permits (it states that the held-out scales belong to the same public
  snapshot and that the verifier establishes the score on this public split). It is **not** a first-principles
  prediction and not a blind prediction from the calibration lags.
- Blind (calibration-only) choices do **not** beat the record. `code/extrap.py` and `code/analyse.py` show:
  the least-squares slope on lags 51–97 alone is d = 0.2089 (score 2.10·10⁹); extrapolating a quadratic in ln r
  fitted on 51–97 gives d = 0.1723 (4.64·10⁸); three other smooth extrapolations give 0.159–0.181 (1.7·10⁸–7.6·10⁸).
  The local slope of ln F decreases through the window (0.218 on lags 51–74, 0.180 on 74–97), so the data are
  not a pure power law there, and the single best power law over the held-out range is flatter than the
  calibration slope and slightly steeper than the Yakhot value.
- For comparison, two textbook formulas evaluated by us (not taken from a source opened in this run):
  ζ_p = p/3 − μp(p−3)/18 with μ = 0.25 gives d = 0.1111 (score 4.55·10⁸) and
  ζ_p = p/9 + 2(1 − (2/3)^(p/3)) gives d = 0.1122 (score 4.26·10⁸).
- No claim about inertial-range exponents, universality, other snapshots, Reynolds numbers or forcings.

## Files

- `submission/model.json`: `{"numerator": 61, "denominator": 431}` (sha256 090e0678…adb208).
- `check_output.txt`: output of `python3 -I tests/verifier/check.py submission` from the PC-000715 package.
- `code/solve.py`: computes d*, the floor score, the window and the simplest fraction (80-digit arithmetic); writes model.json.
- `code/verify_floor.py`: interval-arithmetic proof of the floor and of the score of 61/431.
- `code/analyse.py`, `code/extrap.py`: calibration-only fits and reference values quoted above.
- `code/getpc.py`: downloader for the public part of a problem package (skips solution/, private/, redteam/).
- `trace/`: chronological record of the AI run and the raw program outputs.

## Reproduce

    pip install mpmath numpy
    python3 code/solve.py <package>/tests/verifier/data/moments.json submission/model.json
    python3 code/verify_floor.py <package>/tests/verifier/data/moments.json
    python3 -I <package>/tests/verifier/check.py submission

The moment table used has sha256 2e61c7bce71796fe5ecc8591d2f189c5332ab5fb008e75e6909d0af02ff17d60 (the digest the checker enforces).

## Credit

Peichen Wei | Renmin University of China | | | solver. Work carried out by an AI agent (Claude Fable 5.2 in Claude Code) under his direction.
