# BloodFin

An original MIT-licensed quantitative finance and numerical research library written in Blood. No Python runtime or third-party source-code porting. The research core has no external package dependencies, networking or real-money execution. Blood is pre-alpha; the library is not production trading software.

**Development snapshot:** Batch I candidate v0.22.0, with 240/240 VM tests passed. Package metadata remains v0.2.0 pending native validation and a tagged release. See [development status](DEVELOPMENT_STATUS.md) for actual verified outcomes, [the 40-milestone plan](BATCH_PLAN.md) for the current version schedule, and [engineering policy](ROADMAP.md) for original implementation and release principles. The older version grouping in the engineering policy was superseded by BATCH_PLAN.md.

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

## Build, test and benchmark

Install the pinned [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) toolchain. Verify the distribution archive against the corresponding upstream SHA256SUMS.txt. Windows native linking requires the appropriate SDK and compiler runtime; installation and supported-platform status are separate release gates.

Run in the package root:

```sh
blood --version
blood check
blood test --engine vm --timeout 30
blood test --engine native --timeout 30
blood bench --samples 3
```

Only claim native support for a platform after those native tests actually pass. Benchmark workloads are present, but their timings must be measured rather than inferred from VM results. No Python is required.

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

