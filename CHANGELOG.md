# Changelog

## 1.0.0-rc.1 - Batch II research candidate

Candidate scope only. Actual test outcomes are in DEVELOPMENT_STATUS.md; native platform checks, benchmark timings and GUI checks are independent gates.

- v0.23: covariance conditioning, risk contributions and risk budgeting.
- v0.24: constrained robust mean-variance and finite-scenario CVaR with turnover costs.
- v0.25: implicit/Crank-Nicolson European and projected-SOR American PDE pricing.
- v0.26: compound Poisson jump diffusion, European mixture and discrete path contracts.
- v0.27: finite Markov chains and Gaussian regime filtering/smoothing.
- v0.28: AR and conditional ARMA fits, forecasts and residual diagnostics.
- v0.29: finite discounted MDP, value and policy iteration, terminal-payoff horizon.
- v0.30: validated numeric CSV and checksummed binary market data with opt-in filesystem adapters.
- v0.31: integer price-time matching, IOC/FOK, cancel/reduce and depth.
- v0.32: causal event replay, top-of-book metrics and volume-weighted trades.
- v0.33: next-open bar backtest, fees, slippage, cash and participation limits.
- v0.34: FIFO portfolio ledger, marked equity and displayed-depth execution planning.
- v0.35: rolling/expanding walk-forward evaluation and future-perturbation tests.
- v0.36: numerical chart geometry and extrema-preserving envelope.
- v0.37: headless pricing, curve, portfolio and risk view models.
- v0.38: playback cursor and prefix-safe backtest/book inspection; optional unverified native terminal prototype.
- v0.39: candidate sorting, linear price-level aggregation and independent matching reference.
- v0.40: platform matrix, pinned distribution checksums and separate consumer workspace.
- v0.41: cross-module and adversarial audit (eight tests), parser error/bounds fixes and evaluation work cap.
- v1.0 milestone: compiler-derived public API reference, package candidate metadata, release checklist and scope limitations.

## Batch I - development snapshot (v0.22 milestone)

The Batch I development commit is on main (90093024dc51a9ce72446750399b461dc62e3e70). Linux x86_64 CI verified 240 VM tests, 240 native tests and 49 measured benchmark workloads. The package remained version 0.2.0; no v0.22 release tag was published.

- v0.3: streaming moments, mergeable covariance, weighted statistics and quantiles.
- v0.4: normal, exponential, lognormal, uniform and Bernoulli probability functions.
- v0.5: checked dense matrices, vector operations and matrix multiplication.
- v0.6: LU, QR and Cholesky factorisations and system solvers.
- v0.7: linear and weighted regression with diagnostics.
- v0.8: rolling statistics, returns and time series.
- v0.9: bounded scalar minimisation and adaptive integration.
- v0.10: Gregorian dates, business calendars, day counts and coupon schedules.
- v0.11: fixed-rate bonds, cashflows, accrued interest, yields, duration and convexity.
- v0.12: discount factors, zero/forward curves and sequential bootstrap.
- v0.13: European and American recombining binomial options.
- v0.14: calendar-ordered total variance surfaces and numerical option sensitivities.
- v0.15: prospective dual-curve swaps, asset forwards, FRAs and futures settlement.
- v0.16: seeded integer/uniform/normal draws, replayable stochastic transitions.
- v0.17: European and discrete Asian Monte Carlo with antithetic/control variates.
- v0.18: Vasicek/CIR bond and process models; discretised Heston simulation.
- v0.19: empirical weighted VaR, fractional-tail ES and equity drawdown.
- v0.20: factor scenarios, P&L attribution, covariance contributions and option repricing.
- v0.21: box-constrained long-only mean-variance allocation and risk-aversion frontier.
- v0.22: bounded volatility fit with residual diagnostics and integrated cross-module validation.

See DEVELOPMENT_STATUS.md for actual test execution, numerical limitations and checkpoint evidence. Native tests, performance measurements, supported-platform checks and publication are separate from VM validation. No unmeasured timing or elapsed engineering-hour claims.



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



