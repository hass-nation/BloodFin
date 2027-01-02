# BloodFin development plan (2027-01-01)

Current publish point v0.2.0. Each milestone must have at least 5 hours of conventional engineering work in scope (estimates, not measured time); every gate requires actual evidence. User requests no copying/porting of external source and exactly one commit per 20 development versions.

## Batch 1: one commit/release after v0.22.0
- [ ] 0.3 statistics: mergeable streaming moments and covariance, weighted mean, quantiles.
- [ ] 0.4 probability distributions: PDF, CDF, inverse distributions and validation.
- [ ] 0.5 dense matrices and vectors, dimensional validation.
- [ ] 0.6 LU, QR, Cholesky factorisations and linear solvers.
- [ ] 0.7 linear and weighted regression, diagnostics.
- [ ] 0.8 rolling statistics, returns, financial time series.
- [ ] 0.9 numerical optimisation and adaptive integration.
- [ ] 0.10 dates, calendars, day counts, coupon schedules.
- [ ] 0.11 bonds, cashflows, accrued interest, yields.
- [ ] 0.12 discount factors, yield curves, bootstrapping.
- [ ] 0.13 European/American option trees.
- [ ] 0.14 volatility smiles/surfaces, Greeks.
- [ ] 0.15 swaps, forwards, futures valuation.
- [ ] 0.16 seeded randomness and stochastic processes.
- [ ] 0.17 Monte Carlo pricing and variance reduction.
- [ ] 0.18 Vasicek, CIR, Heston models.
- [ ] 0.19 historical VaR, expected shortfall, drawdown.
- [ ] 0.20 scenario analysis, factor shocks, stress tests.
- [ ] 0.21 constrained portfolio optimisation and efficient frontiers.
- [ ] 0.22 integrated numerical validation, calibration and hardening.

## Batch 2: one commit/release after v1.0.0
- [ ] 0.23 risk parity, contributions, covariance conditioning.
- [ ] 0.24 robust, turnover-aware and tail-risk optimisation.
- [ ] 0.25 finite-difference PDE pricing.
- [ ] 0.26 jump diffusion and path-dependent derivatives.
- [ ] 0.27 Markov chains and regimes.
- [ ] 0.28 AR/ARMA and econometrics.
- [ ] 0.29 dynamic programming, Bellman solvers, economics.
- [ ] 0.30 market data schemas, CSV, local storage.
- [ ] 0.31 deterministic price-time matching.
- [ ] 0.32 order-book replay, liquidity/microstructure.
- [ ] 0.33 event-driven backtesting.
- [ ] 0.34 portfolio ledger and execution simulation.
- [ ] 0.35 walk-forward testing and strategy evaluation.
- [ ] 0.36 optional native terminal and scientific charts.
- [ ] 0.37 pricing, curve, portfolio and risk workspaces.
- [ ] 0.38 interactive backtesting and book visualisation.
- [ ] 0.39 profiling and targeted optimisation.
- [ ] 0.40 portability, packaging, platform validation.
- [ ] 0.41 independent correctness audit and API reference.
- [ ] 1.0 final research API and distribution.

No milestone is complete until package check, native and VM tests, documented independent references, relevant benchmarks, design notes and review are complete. Record compiler/platform and real execution outcomes. If native GUI or a platform is unsupported, report the actual limitation and do not assert it works. No real-money trade execution. No blanket speed or stability claims.

Local recoverability: archive checkpoint source and changelog outside project working directory. Source only, exclude toolchain/cache, never commit intermediate snapshots. Final remote commit/CI/tag only when the whole batch is ready.

Batch I implementation status: all 20 version scopes implemented and VM-regression verified in the local candidate, final 240/240; the checklist remains unchecked because native and benchmark gates have not been met. See DEVELOPMENT_STATUS.md. Batch II implementation may continue in a separate recoverable workspace while the first publication gate is blocked.

User authorized publishing the Batch I candidate commit now, before the native release gate. No release tag until native test and benchmark results are available. Batch II remains separate.
