# BloodFin engineering roadmap

**Status:** planning baseline, 2027-01-01. This document does not change the package version.
**Product:** original native Blood quantitative-finance and scientific research framework, with an optional native research terminal.
**Current baseline:** 0.1.0 development snapshot; the pricing, Greeks, implied volatility and statistics APIs pass 11 VM tests and 11 native tests on Blood 0.0.28. Six independent Python reference tests also pass. [Verified baseline CI](https://github.com/hass-nation/BloodFin/actions/runs/53095898379).

## Non-negotiable engineering policy

- No copying, translating, porting, or mechanically reconstructing third-party source code. Derive original implementations from mathematical definitions, published papers, standards and independently documented requirements.
- The five comparison projects (QuantLib, NumPy, SciPy, Riskfolio-Lib and QuantEcon) may be used to understand public capabilities and independently validate outputs, never as source donors. Use public APIs and documentation as reference oracles; do not derive the implementation from their source.
- Every core algorithm, example, unit test and benchmark harness must be written in Blood. External numerical libraries may be used as independent reference oracles during development, not production runtime dependencies. Existing Python reference checks remain evidence until replaced with independently generated frozen test vectors; then make them optional or remove them from the main native package without losing verification.
- Blood's own first-party packages can be consumed through their public dependency interfaces; do not copy their source. Core finance algorithms remain original. Prefer existing `std`, `blas.Ref`, `decimal`, `rational`, `csv`, `arrow`, `parquet`, `sql`, `bsqlite`, `ui` and `verify` facilities where appropriate, after checking pinned-version availability, dependency capabilities, and licences.
- Keep native GUI, storage, and live connectivity in optional separate packages. The deterministic math/finance core must not require UI, network, database, Python or native FFI. No real-money execution while Blood is pre-alpha.
- Never invent benchmark numbers, adoption metrics, elapsed hours, test results, or comparisons. Record uncertainty and limitations.
- Maintain MIT licensing for original BloodFin source and document actual third-party dependencies and reference provenance.

## Release size and workflow

Every new minor release or stable release must be an integrated engineering milestone with at least **five hours of substantial human-equivalent engineering work in scope**. The ranges below are planning estimates, not measured AI runtime or completed time. Aim for 12–30+ hours per release. Do not pad work to fill a clock, subdivide one feature into artificial releases, or count routine documentation-only changes as releases. Urgent security/correctness fixes should be committed promptly; do not issue a separate smaller version update without the user's explicit approval.

A normal release includes:
1. Design and mathematical specification, units, error contracts and edge cases.
2. Substantive implementation with coherent public API, no placeholders or mock features.
3. Native regression tests, property/invariant tests and independent reference vectors.
4. Performance and numerical-error measurements relevant to the changed algorithms, including hardware/compiler/build flags and repeatable commands. If no valid benchmark is possible, report that explicitly and do not claim speedups.
5. Documentation, working example, migration notes, dependency/license audit, reviewer-style self-review.
6. Green CI (`blood check`, `blood test`, `blood test --engine native`, and lint once established) on the pinned compiler. Check failed/skipped/refused counts; no fabricated passes. Store the CI run URL and commit SHA in changelog. Use release tags only after gates pass.
7. One coherent feature PR or a small number of meaningful commits; avoid commit-per-function habits. Fix defects found during CI before marking the version complete. Do not silently bump version if an acceptance criterion remains unmet.

For each release, record planned effort (specification / implementation / verification / docs+review), completed scope, deviations, test evidence and benchmarks. The ranges in this document assume a competent engineer; actual work duration will vary.

## Architecture

- `bloodfin.numerics`: deterministic solvers, special functions, interpolation, integration and linear algebra interfaces.
- `bloodfin.stats`: robust streams, covariance, regression, distributions and time series.
- `bloodfin.time`: validated dates, calendars, schedules and day-count conventions.
- `bloodfin.market`: immutable quotes, curves, volatility surfaces and scenario snapshots.
- `bloodfin.instruments`: cashflows, bonds, options, swaps and other typed contracts.
- `bloodfin.pricing`: independent pricing engines and result/error types.
- `bloodfin.models`: reproducible stochastic processes, simulation and calibration.
- `bloodfin.risk`, `bloodfin.portfolio`: scenario risk and constrained optimisation.
- `bloodfin.economics`: Markov models and dynamic programming.
- Optional workspace members: research data, market microstructure/backtesting, native terminal, examples and benchmarks. Introduce modular layout gradually; do not break the existing API without migration notes.

Principles: explicit units and conventions; finite-value and dimension checks; stable summation; no implicit global evaluation date; deterministic seeds and input order; clear failure states; no silent extrapolation; separate exact money/tick arithmetic from floating-point model arithmetic; reproducible fixtures; pure computations by default with effects only at boundaries. Use typed failures for new fallible APIs and preserve or provide adapters for the baseline Option API.

## Version-by-version roadmap

| Version | Integrated milestone | Estimated human engineering |
|---|---|---:|
| 0.2.0 | Numerical kernel and release foundations | 12–18 h |
| 0.3.0 | Statistics, elementary probability and time series | 12–18 h |
| 0.4.0 | Dense linear algebra and regression | 16–24 h |
| 0.5.0 | Financial time, conventions, schedules and cashflows | 14–22 h |
| 0.6.0 | Fixed income and yield curves | 20–30 h |
| 0.7.0 | Derivatives pricing engine architecture and trees | 18–26 h |
| 0.8.0 | Deterministic stochastic simulation and Monte Carlo | 20–30 h |
| 0.9.0 | Advanced models and calibration | 24–36 h |
| 0.10.0 | Risk measures and scenario engine | 16–24 h |
| 0.11.0 | Constrained portfolio optimisation | 24–36 h |
| 0.12.0 | Computational economics and regime models | 18–28 h |
| 0.13.0 | Research data and storage | 16–24 h |
| 0.14.0 | Market microstructure and matching engine | 24–36 h |
| 0.15.0 | Deterministic event-driven backtesting | 22–32 h |
| 0.16.0 | Native graphical research terminal | 24–36 h |
| 0.17.0 | Performance, portability and packaging | 18–30 h |
| 0.18.0 | Independent validation and hardening | 24–36 h |
| 1.0.0 | Stable research API release candidate and release | 24–36 h |

Total estimated scope: **346–522 engineering hours** (excluding the existing baseline; estimates not elapsed time). Stable API means research-grade API stability within the documented Blood compiler envelope, not approval for financial production use. Delay 1.0 if its gates cannot be met.

### 0.2.0 — Numerical kernel and release foundations (12–18 h)
Scope:
- Define success/error types, solver tolerances, iteration limits and diagnostics (root, residual, iterations, evaluation count).
- Implement stable summation, bracketed bisection, safeguarded secant/Newton methods from mathematical definitions; refactor baseline implied-volatility solver to use the tested shared kernel with compatibility adapter.
- Implement trapezoidal/Simpson integration and piecewise linear interpolation with explicit boundary policy.
- Add deterministic native reference vectors, invalid input cases, regression and invariant tests; replace redundant Python-only tests with native checks retaining provenance and equivalent cases before removing them.
- Set up release checklist, changelog, module naming and benchmarks that return measured results.
Gate: roots near flat slopes and boundaries; rejected invalid brackets/nonfinite input; termination and residual verified; known integrals; interpolation endpoints/no accidental extrapolation; previous pricing tests unchanged or stronger. Report accuracy and runtime of all new solvers.

### 0.3.0 — Statistics, probability and time series (12–18 h)
Scope: mergeable streaming moments, covariance/correlation, stable weighted means, sample/population distinctions, quantiles with documented interpolation, normal/exponential/lognormal distribution CDF/PDF/quantiles where defined, simple/log returns, rolling volatility and moving-window statistics. Missing-value policy, invalid observations and timestamp/annualisation units explicit.
Gate: compare published and independently computed references; streaming/partition equivalence within tolerance; covariance symmetry/Cauchy-Schwarz bounds; quantile monotonicity and CDF inversion; rolling windows checked against direct recomputation. Include stress datasets with huge offsets and small variations.

### 0.4.0 — Dense linear algebra and regression (16–24 h)
Scope: checked row-major matrix abstraction, dimension-safe operations, matrix/vector multiplication using public pure-Blood BLAS provider, original partial-pivoted LU and Cholesky solvers, stable least squares via QR, OLS with residual diagnostics, covariance matrix construction and conditioning reports. Optional accelerated provider only outside core.
Gate: reconstruct factorizations, solve residuals scaled to matrix norm, SPD and rank-deficient cases, detect singular/ill-conditioned systems rather than returning unreliable results; compare known matrices and benchmark sizes. Document memory layout and complexity.

### 0.5.0 — Financial time, conventions, schedules and cashflows (14–22 h)
Scope: Gregorian date abstraction, leap years, ACT/360, ACT/365F, 30/360 with named variants, weekend calendars and supplied holiday sets, business-day adjustment, month and tenor arithmetic, coupon schedules with explicit stub and end-of-month policy, typed cashflows and compounding conventions.
Gate: boundary and leap-year cases, no hidden calendar assumption, documented business-day/stub examples, year-fraction references, no duplicate/unordered dates; exact decimal arithmetic at monetary boundaries where applicable. Do not imply full market holiday coverage.

### 0.6.0 — Fixed income and yield curves (20–30 h)
Scope: zero-coupon and fixed-rate bonds, present value, accrued interest, clean/dirty price, yield-to-maturity, Macaulay/modified duration, convexity, discount factor curve with log-linear interpolation, zero rates and forward rates, sequential single-curve bootstrap from synthetic instruments with maturity ordering and residual diagnostics.
Gate: par/zero-coupon identities, clean+accrued=dirty, price/yield roundtrip, finite-difference sensitivity checks, exact repricing of bootstrap inputs within stated tolerance, invalid discount factors and extrapolation rejected. Explicit quote and compounding conventions; negative rates not silently forbidden.

### 0.7.0 — Derivatives engine architecture (18–26 h)
Scope: separate contracts, market snapshot and pure price engines; typed option exercise/payoffs; preserve Black–Scholes API; original Cox–Ross–Rubinstein tree for European and American vanilla options; discrete exercise and early-exercise premium; finite-difference Greeks, convergence diagnostics; volatility smile interpolation on documented coordinates.
Gate: European tree convergence to closed form, American value >= European under matched inputs, no-arbitrage bounds, parity, reproducible grid and Greeks comparisons; reject invalid model probabilities.

### 0.8.0 — Stochastic simulation and Monte Carlo (20–30 h)
Scope: documented seeded RNG abstraction using Blood public facilities, normal variates, exact GBM stepping, antithetic and control variates, online estimate/standard error/confidence intervals, European and Asian payoffs, deterministic split-stream policy, convergence experiment harness.
Gate: fixed-seed reproducibility across repeated runs; sample-moment sanity checks with defined statistical tolerances; confidence intervals calibrated across multiple fixed seeds; convergence against analytical prices; test variance reduction empirically without promising speedups.

### 0.9.0 — Advanced models and calibration (24–36 h)
Scope: original Ornstein–Uhlenbeck/Vasicek and CIR process implementations; Heston stochastic volatility with clearly specified discretisation, safeguarded nonnegative variance treatment, calibration objective and bounded optimiser; model parameters and convergence/status reports. Heston scope may use simulation initially rather than an analytic characteristic-function engine.
Gate: limiting cases, positivity/domain checks, mean/variance references, recovery of identifiable synthetic parameters within measured error, calibration residuals, multiple starting points, model sensitivity and discretisation study. Do not claim all calibrations are globally optimal.

### 0.10.0 — Risk analytics and scenarios (16–24 h)
Scope: portfolio exposures, mark-to-model P&L, historical and parametric VaR, historical expected shortfall with defined empirical convention, drawdown, Sharpe/Sortino, sensitivity aggregation, parallel/snapshot curve and volatility shocks, stress scenarios and transparent risk reports.
Gate: hand-computable toy portfolios, tail-loss sign conventions, stress aggregation equals constituent P&L, historical sample-size limits, missing-factor cases and deterministic ordering; explain VaR limitations and assumptions.

### 0.11.0 — Portfolio optimisation (24–36 h)
Scope: original constrained quadratic optimiser (e.g. projected gradient or active-set after specification), minimum variance and mean-variance objective, box and budget constraints, feasibility detection, covariance conditioning, turnover-aware objective, risk contribution/risk-parity solver, efficient frontier generation. Extend to historical tail objective only with a separately validated solver.
Gate: two-asset analytical cases; feasible weights and sum-to-one; KKT residual checks for supported convex problems; compare small independent exhaustive grids; detect infeasible constraints and nonconvergence; no unsupported general convex solver claims.

### 0.12.0 — Quantitative economics and regime modelling (18–28 h)
Scope: discrete Markov chains, stochastic matrix validation, stationary distributions with convergence/uniqueness diagnostics, Markov simulation, AR(1) estimation and original Tauchen/Rouwenhorst discretisation, finite MDP value iteration and policy evaluation, regime-conditioned scenario examples.
Gate: stochastic row sums, known stationary distributions, reducible/periodic handling, Bellman residual, toy-policy optimality against enumeration, discretisation moment checks.

### 0.13.0 — Research data and storage (16–24 h)
Scope: typed OHLCV, quote, trade and corporate action/event metadata; schema validation and timestamp/UTC policy; CSV ingestion and optional Arrow/Parquet using Blood first-party packages; optional SQLite repository with deterministic fixture import; point-in-time queries and duplicate/missing-record policies. No copyrighted or credential-bearing market data bundled.
Gate: roundtrip and schema compatibility, corrupted input rejection, query point-in-time correctness, duplicate and timezone edge cases, data provenance, ingestion throughput benchmarks, core remains independent of storage.

### 0.14.0 — Market microstructure and matching (24–36 h)
Scope: deterministic integer-tick order book and checked quantities, bids/asks price-time priority, limit/market orders, IOC and cancellations, partial fills, explicit order/event IDs, trade journal and snapshots, spread/depth/imbalance metrics; model-check small finite state where practical.
Gate: conservation of filled/remaining quantity, FIFO at equal price, deterministic replay, cancellation and overflows, no crossed resting book under normal matching rules, property tests on random event sequences and latency/throughput distributions. Simulated matching only.

### 0.15.0 — Event-driven backtesting (22–32 h)
Scope: deterministic event scheduling, clock and execution simulator connected to order book, portfolio accounting, position/P&L and fees, configurable transaction costs and slippage, risk limits in simulation, replay logs and strategy interfaces; walk-forward/time-based splits, look-ahead checks and performance metrics. No live order submission.
Gate: reproducibility, cash/position accounting, no execution before order arrival, no future data leaks in supported interfaces, independent trade-ledger check, explicit timing assumptions and reproducible synthetic strategy examples.

### 0.16.0 — Native BloodFin research terminal (24–36 h)
Scope: separate optional Blood-native application using Blood's first-party GPU-rendered UI package; pricing/Greeks calculator, curve visualiser, risk/portfolio analysis, order-book/replay views, local datasets and result export; keyboard navigation, responsive layout and error feedback. Core remains headless with no UI/network dependencies.
Gate: actual native-app launch verified on a supported target, visual inspection and interaction tests for each panel, scientific plot axes and units labelled, accessible controls, results identical to library APIs; graceful invalid-input handling. If UI or automation is unavailable on target, report exact blocker before tagging.

### 0.17.0 — Performance, portability and distribution (18–30 h)
Scope: repeatable Blood-native benchmark harness with controlled warmups and repetitions, allocation awareness, profiling and substantive bottleneck fixes, comparison with separately written reference workloads and optional CBLAS, Linux/Windows/macOS test matrix where toolchain supports them, Wasm pure-core feasibility, package metadata and sample consumer project. Document compiler pin and environment.
Gate: verified platform support matrix, accuracy preserved after optimisation, benchmark methodology/raw data, measured improvements or honest regressions, clean install/use from tagged Git repository. No blanket faster-than claim.

### 0.18.0 — Independent validation and hardening (24–36 h)
Scope: broad numerical test corpus, extreme-value and adversarial input testing, deterministic property sweeps and optional Blood verify model checking, differential reference vectors for every supported financial engine, audit tolerances and convergence/error semantics, audit dependency and capability boundaries, resolve important defects, complete docs and examples.
Gate: zero unresolved critical correctness defects in supported scope, no unexplained differential failures, CI green with documented skips, all public APIs covered by tests, documented unsupported features and residual risks. Compiler safety gaps remain outside BloodFin's claims.

### 1.0.0 — Stable research release (24–36 h)
Scope: API freeze after compatibility review, migration guides, complete reference documentation including units, conventions and failure states, platform support, reproducible build/release evidence, examples covering pricing through research terminal, end-to-end benchmark report, early user feedback and fixes, changelog and archived reference datasets with provenance.
Gate: release candidate run and final run green; no critical unresolved issues; install from immutable tag verified; semantic versioning policy, documented deprecations and supported scope; licensed assets/data and source review. Research release only, not financial advice or production certification.

## Evidence sources

Use mathematical publications and original derivations for implementation. These sources are references, not copied implementation:
- Black and Scholes (1973): https://doi.org/10.1086/260062
- Merton (1973): https://doi.org/10.2307/3003143
- Welford (1962): https://doi.org/10.1080/00401706.1962.10490022
- Blood tagged guide: https://github.com/anomalyco/blood/blob/v0.0.28/docs/guide/language.md
- Blood package catalogue: https://github.com/anomalyco/blood/blob/v0.0.28/pkg/README.md
- Blood BLAS package: https://github.com/anomalyco/blood/blob/v0.0.28/pkg/blas/README.md
- Blood decimal package: https://github.com/anomalyco/blood/blob/v0.0.28/pkg/decimal/README.md
- Blood native UI package: https://github.com/anomalyco/blood/tree/v0.0.28/pkg/ui
- Reference feature catalogues (not source donors): https://www.quantlib.org/ ; https://numpy.org/doc/stable/ ; https://docs.scipy.org/doc/scipy/reference/ ; https://portfoliooptimization.org/ ; https://quantecon.org/software/
