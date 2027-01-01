# BloodFin

[![BloodFin CI](https://github.com/hass-nation/BloodFin/actions/workflows/ci.yml/badge.svg)](https://github.com/hass-nation/BloodFin/actions/workflows/ci.yml)

MIT-licensed experimental research software.

Experimental quantitative finance research library written natively in Blood.
No external runtime dependencies, networking or trading execution.

## v0.1.0 development snapshot

- Dividend-adjusted Black–Scholes–Merton European call/put pricing, including expiry and zero volatility.
- Analytic delta, gamma, vega, theta and rho.
- Bounded implied volatility solver.
- Streaming Welford moments, log returns and annualised volatility.
- Normal PDF/CDF using Blood standard-library math.
- Native Blood test suites and independently computed Python reference checks.

**Status: development snapshot, not a production release.** GitHub CI verified Blood 0.0.28 on Ubuntu 24.04: package check passed, 11/11 VM tests passed, 11/11 native tests passed, and 6/6 Python reference tests passed. The Python checks validate reference mathematics independently; they do not execute Blood. See [CI run #2](https://github.com/hass-nation/BloodFin/actions/runs/53095841927). Blood itself is pre-alpha; do not use this with real money.

## Build and test

Install Blood 0.0.28 from https://github.com/anomalyco/blood/releases/tag/v0.0.28 (Windows support is experimental), then from this directory:

```sh
blood --version
blood check
blood test
blood test --engine native
python tools/reference_checks.py
```

Before extending the code, consult the installed Blood skill and run the upstream package discovery commands. The manifest pins the compiler; upgrade intentionally.

## Example API

```blood
let p = bloodfin.pricing.European {
    spot: 100.0, strike: 100.0, years: 1.0,
    rate: 0.05, dividend: 0.02, volatility: 0.2
}
let call = bloodfin.pricing.price(.Call, p)
let iv = bloodfin.pricing.implied_volatility(.Call, p, 9.227005508154036, 5.0, 1e-10)
```

Both calls return Option<f64>. Invalid/unrepresentable inputs return None.
Rates are continuously compounded decimals; expiry is years; all prices in matching
currency units. Greeks use per-unit volatility/rate changes and theta per year.
Implied volatility is a bounded numerical result, not a guarantee of identifiability
for options whose price rounds to an arbitrage bound.

## Roadmap

1. Baseline complete: compile and test on the pinned Blood release; CI verifies both engines.
2. Differential test against established pricing libraries, benchmark VM/native, and add CI.
3. Add discount curves, day-count conventions, bonds and rate instruments.
4. Add Monte Carlo reproducibility, numerical integration and portfolio risk.
5. Add market data and deterministic matching/backtesting as separate packages.

## References

- Blood tagged language guide: https://github.com/anomalyco/blood/blob/v0.0.28/docs/guide/language.md
- Blood packages: https://github.com/anomalyco/blood/blob/v0.0.28/docs/guide/packages.md
- Blood standard math: https://github.com/anomalyco/blood/blob/v0.0.28/std/math.blood
- Black-Scholes (1973), https://doi.org/10.1086/260062
- Merton (1973), https://doi.org/10.2307/3003143
- Welford (1962), https://doi.org/10.1080/00401706.1962.10490022

