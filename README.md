# BloodFin

[![BloodFin CI](https://github.com/hass-nation/BloodFin/actions/workflows/ci.yml/badge.svg)](https://github.com/hass-nation/BloodFin/actions/workflows/ci.yml)

An original MIT-licensed quantitative finance and numerical research library written in Blood. No Python runtime, no external package dependencies, no networking, and no real-money execution. Research use only; Blood is pre-alpha.

## v0.2.0 — numerical foundations

- Dividend-adjusted Black–Scholes–Merton European options, analytical Greeks and bounded implied volatility.
- Bisection, safeguarded secant and Newton bracketed scalar solvers with residual, interval, iteration and evaluation diagnostics.
- Neumaier compensated summation, composite trapezoid/Simpson integration and checked piecewise linear interpolation with explicit boundary policies.
- Streaming Welford moments, log returns and annualised volatility.
- Native regression and invariant tests, including 300 pricing scenarios; native benchmark harness.

Original implementations are derived from mathematical definitions, not copied or translated from third-party libraries. See the [engineering roadmap](ROADMAP.md), [numerics design](docs/numerics.md) and [changelog](CHANGELOG.md).

## Build, test and benchmark

Install the pinned [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) toolchain (Windows support is experimental).

```sh
blood --version
blood check
blood test
blood test --engine native
blood bench --samples 3
```

Both test engines are verified on GitHub Actions Ubuntu 24.04. Follow CI for the current commit status. The compiler release is pinned and checked against upstream SHA256SUMS.txt. No Python is required.

## Example: price and implied volatility

```blood
let p = bloodfin.pricing.European {
    spot: 100.0, strike: 100.0, years: 1.0,
    rate: 0.05, dividend: 0.02, volatility: 0.2
}
let call = bloodfin.pricing.price(.Call, p)
let iv = bloodfin.pricing.implied_volatility(.Call, p, 9.227005508154036, 5.0, 1e-10)
```

Both calls return Option<f64>. Invalid/unrepresentable inputs return None. Rates are continuously compounded decimals; expiry is years. Greeks use per-unit volatility/rate changes and theta per year. Implied volatility requires residual convergence, not just interval localisation.

## Example: scalar root

```blood
let cfg = bloodfin.numerics.RootConfig {
    x_tol: 1e-14, f_tol: 1e-12, max_iter: 128, method: .Secant
}
let result = bloodfin.numerics.bracketed(0.0, 2.0, cfg) { x =>
    Option.Some(x * x - 2.0)
}
```

The result is Result<RootReport, NumericError>. A report can distinguish successful residual convergence from mere interval localisation, exhausted iterations, or machine-precision stagnation. Inspect `residual_met()` before using the estimate.

## Example: integration and interpolation

```blood
let result = bloodfin.numerics.integrate(0.0, std.f64.PI, 100, .Simpson) { x =>
    Option.Some(x.sin())
}
let knots: [f64; 3] = [0.0, 1.0, 2.0]
let values: [f64; 3] = [1.0, 2.0, 4.0]
let y = bloodfin.numerics.interpolate(knots, values, 1.5, .Reject)
```

The integration report includes value and evaluation count; fixed grids do not certify truncation error. Interpolation validates its grid on every call and does not extrapolate unless requested.

## References

- Blood language and packages: https://github.com/anomalyco/blood/tree/v0.0.28/docs/guide
- Blood performance guide: https://github.com/anomalyco/blood/blob/v0.0.28/docs/guide/perf.md
- Black–Scholes (1973): https://doi.org/10.1086/260062
- Merton (1973): https://doi.org/10.2307/3003143
- Welford (1962): https://doi.org/10.1080/00401706.1962.10490022

See [ROADMAP.md](ROADMAP.md) for the original implementation policy and release gates. Next: statistics, elementary probability and time series.
