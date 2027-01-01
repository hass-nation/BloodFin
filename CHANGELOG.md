# Changelog

## 0.2.0 — Numerical kernel (2027-01-01)

- Original bracketed bisection, safeguarded secant and Newton solver with validated config, typed errors and detailed stopping outcomes.
- Original streaming compensated summation, fixed-grid trapezoid/Simpson integration, linear interpolation and boundary policy.
- Implied volatility now delegates to the shared bracketed bisection kernel and accepts residual convergence only. Existing API preserved.
- Replaced Python reference runner with equivalent native checks including the 300-scenario parity and bounds sweep. Historical Python reference results remain available in Git history.
- Added seven native benchmarks and mathematical design documentation.

### Verification and benchmark baseline

Verified with Blood 0.0.28 (compiler de7e0ab5, Ubuntu 24.04, Clang 18.1.3, default Blood x86-64 target, GitHub-hosted runner). [Branch CI run #7](https://github.com/hass-nation/BloodFin/actions/runs/53097967677), commit fbdb07eac320a1653a7d707f6aca54462566b9fe: package check passed; 28/28 VM and 28/28 native tests passed, zero failed, skipped or refused. Seven benchmark workloads executed.

| Workload | Median ns/iteration | p95 ns/iteration |
|---|---:|---:|
| Compensated sum (4 values) | 5.06 | 5.20 |
| Interpolation (5 knots) | 6.55 | 6.64 |
| Bisection (sqrt 2) | 295.5 | 302.6 |
| Safeguarded Newton (sqrt 2) | 740.1 | 756.6 |
| Safeguarded secant (sqrt 2) | 874.3 | 890.7 |
| Simpson integration (128 panels) | 1602.3 | 1635.5 |
| Implied volatility | 4056.3 | 4094.6 |

Measured via `blood bench --samples 3`. Small fixed workloads, informational hosted-runner measurements with unknown CPU model in run #7. CPU model and operating-system architecture are logged in subsequent CI. No cross-language speed claim, no statistical inference from three samples; repeated runs may differ. Newton/secant are slower than bisection for this particular benchmark, not universally. Fixed integration grids do not certify discretisation error; solver residual is not a true-root distance guarantee. Interpolation performs O(n) validation before binary search. Local Windows compilation has not been verified.

Planned scope: 12–18 human-equivalent engineering hours, not a claim of actual elapsed runtime.

## 0.1.0 — Initial development snapshot

Native European option pricing, Greeks, implied volatility, streaming statistics and baseline CI. 11 VM tests and 11 native tests verified on Blood 0.0.28; six historical Python reference tests passed. [Historical CI](https://github.com/hass-nation/BloodFin/actions/runs/53095841927).
