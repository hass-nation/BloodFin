# BloodFin

An original MIT-licensed quantitative finance and numerical research library written in Blood. No Python runtime or third-party source-code porting. The research core has no external package dependencies, networking or real-money execution. Blood is pre-alpha; the library is not production trading software.

**Development snapshot:** Batch II, version 1.0.0-rc.1, an experimental research release candidate. Batch I Linux native checks (240 tests and 49 benchmarks) passed on Blood 0.0.28; see [measured CI evidence](docs/batch1-ci.md). Batch II full headless VM regression passed 337 tests (see [candidate evidence](docs/batch2-vm.md)); native, platform, benchmark and GUI gates are distinct and pending. See [development status](DEVELOPMENT_STATUS.md), [the 40-milestone plan](BATCH_PLAN.md), [compiler-derived API reference](API.md) and [engineering policy](ROADMAP.md). Neither stable API nor native GUI support is claimed.

## Core API

| Area | Namespace | Design and limitations |
|---|---|---|
| Numerical methods | bloodfin.numerics | [Roots and summation](docs/numerics.md), [optimisation and adaptive integration](docs/adaptive.md) |
| Statistics and distributions | bloodfin.stats, bloodfin.probability, bloodfin.timeseries | [Streaming moments](docs/statistics.md), [probability](docs/probability.md), [time series](docs/timeseries.md) |
| Linear algebra and regression | bloodfin.linalg, bloodfin.regression | [Matrices](docs/matrices.md), [factorisations](docs/factorizations.md), [regression](docs/regression.md) |
| Financial time and fixed income | bloodfin.time, bloodfin.fixedincome, bloodfin.curves | [Dates](docs/dates.md), [bonds](docs/bonds.md), [yield curves](docs/curves.md) |
| Derivatives | bloodfin.pricing, bloodfin.derivatives, bloodfin.volatility, bloodfin.instruments | [Trees](docs/trees.md), [surfaces and Greeks](docs/volatility.md), [swaps/forwards/futures](docs/instruments.md) |
| Stochastic models | bloodfin.stochastic, bloodfin.montecarlo, bloodfin.models | [Simulation](docs/stochastic.md), [Monte Carlo](docs/montecarlo.md), [short-rate/Heston models](docs/models.md) |
| Risk and asset allocation | bloodfin.risk, bloodfin.stress, bloodfin.portfolio | [Historical risk](docs/risk.md), [factor stress](docs/stress.md), [portfolio optimisation](docs/portfolio.md) |
| Calibration | bloodfin.calibration | [Flat volatility calibration](docs/calibration.md) |
| Portfolio and robust optimisation | bloodfin.allocation, bloodfin.robust | [Risk budgeting](docs/allocation.md), [robust CVaR and turnover](docs/robust.md) |
| Advanced derivatives | bloodfin.pde, bloodfin.jumps | [PDE pricing](docs/pde.md), [jump and path models](docs/jumps.md) |
| Econometrics and economics | bloodfin.regimes, bloodfin.econometrics, bloodfin.economics | [Regime models](docs/regimes.md), [AR/ARMA](docs/econometrics.md), [Bellman solvers](docs/economics.md) |
| Market data and matching | bloodfin.marketdata, bloodfin.book, bloodfin.replay | [Data formats](docs/marketdata.md), [matching](docs/book.md), [replay](docs/replay.md), [optimisation](docs/book-optimization.md) |
| Strategy research | bloodfin.backtest, bloodfin.ledger, bloodfin.walkforward | [Bar backtest](docs/backtest.md), [FIFO ledger](docs/ledger.md), [walk-forward](docs/walkforward.md) |
| Research visualisation | bloodfin.charts, bloodfin.workspaces, bloodfin.inspector | [Chart geometry](docs/charts.md), [view models](docs/workspaces.md), [inspection](docs/inspector.md) |

## Build, test and benchmark

Install the pinned [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) toolchain. Verify the distribution archive against the corresponding upstream SHA256SUMS.txt. Windows native linking requires the appropriate SDK and compiler runtime; installation and supported-platform status are separate release gates.

Run in the package root:

```sh
blood --version
blood check
blood test --engine vm --skip-tag native-only --timeout 30
blood test --engine native --timeout 30
blood bench --samples 3
```

Only claim native support for a platform after those native tests actually pass. Benchmark workloads are present, but their timings must be measured rather than inferred from VM results. No Python is required.

The VM excludes the one native-only filesystem effect test; the native suite does not exclude it. The root workspace includes the separate [synthetic consumer example](examples/research/README.md). It imports the library through a local package dependency with no external package requirements. The optional [native terminal draft](examples/terminal/README.md) is deliberately not a root workspace member. It requires the official Blood UI dependencies; dependency resolution and graphical verification remain outstanding.

Read the [platform and distribution guide](docs/portability.md) for the supported-toolchain distinction and the [correctness audit](docs/audit.md) for test evidence, assumptions and limitations.

## European pricing

```blood
let p = bloodfin.pricing.European {
    spot: 100.0, strike: 100.0, years: 1.0,
    rate: 0.05, dividend: 0.02, volatility: 0.2
}
let call = bloodfin.pricing.price(.Call, p)
let iv = bloodfin.pricing.implied_volatility(.Call, p, 9.227005508154036, 5.0, 1e-10)
```

Both calls return Option<f64>. Rates and volatility are decimals, expiry is in years, and Greeks use per-unit rate and volatility changes. Implied volatility requires a price residual within tolerance.

## Historical tail risk

```blood
let report = bloodfin.risk.historical([1.0f64, 2.0, 3.0, 4.0], 0.625)
```

Losses are signed (positive for a loss). The result distinguishes errors and returns empirical VaR and fractional-tail expected shortfall. For this illustrative sample the VaR is 3 and expected shortfall is 11/3. It is not a forecast or financial recommendation.

## Development policy

Algorithms are independently implemented from mathematical definitions and cited specifications; external libraries may be reference oracles only. VM, native, benchmark, documentation and portability evidence are distinguished. No release or version is claimed to be complete while a required verification gate is outstanding. No intermediate GitHub commits: each 20-milestone batch is validated and published as one commit.




