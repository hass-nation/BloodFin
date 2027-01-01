# Numerics design (v0.2)

All algorithms are original Blood implementations derived from mathematical definitions. No external library code was referenced as an implementation source or copied. See the Blood tagged language and performance guides for syntax and benchmark tooling.

## Root finding

For a continuous real function f, maintain an interval [a,b] with endpoint values of differing sign or an exact endpoint zero. Bisection halves the bracket using a midpoint formed without adding two large same-sign endpoints. Secant interpolation uses a weighted average of endpoints with weights derived from the normalised magnitudes of their residuals. Newton proposes x - f(x)/f'(x) from the endpoint with smaller absolute residual. Nonfinite or noncentral proposals fall back to bisection, guaranteeing bracket contraction when representable.

`RootReport.status` distinguishes residual convergence, interval localisation, exhausted iterations and machine-precision stagnation. Only `residual_met()` certifies the requested residual (not a bound on the true root error). Sign changes do not prove continuity; a discontinuity can localise without a root. The best sample is chosen by smallest absolute residual. An undefined derivative is not fatal; an undefined objective is. The solver counts evaluations including endpoints; derivative calls are separate. Units of x tolerance and residual tolerance are independent. Zero tolerances allow exact-only stopping; iteration count is bounded.

The option pricing adapter keeps its initial API and accepts only a residual-converged volatility. Boundary prices are still dealt with explicitly.

## Compensated sum

A running sum keeps a separate correction for the low-order information lost in each floating addition. Derive the correction by subtracting the rounded total from the larger addend first, then adding the smaller term. If an intermediate cannot be represented, the operation fails rather than contaminating the accumulator. This improves cancellation but is not arbitrary precision or an exact superaccumulator.

## Integration

A uniform composite trapezoid approximates each interval by its chord. Composite Simpson uses weights 1,4,2,...,4,1 divided by three and requires even panels. Accumulate weighted contributions with compensated summation. Finite intervals, panel cap, representable grid and finite samples are checked. Reversing integration limits changes the sign; a zero interval gives zero with no evaluations. Fixed grids do not provide a certified error estimate.

## Interpolation

Require at least two finite, strictly increasing knots and finite ordinates. Find neighbouring knots with binary search after linear-time validation. Return exact ordinates for exact knots, or the affine combination between neighbours. Boundary behavior is explicit: reject, clamp, or linear extrapolation. This simple checked one-shot API validates on every call; a reusable validated curve is deferred to the fixed-income milestone.

## Verification

Native tests use mathematical reference values, invariants and explicit failure cases. The former Python-only sweep has been replaced by the equivalent 300-scenario native pricing parity/bounds sweep; all baseline reference values and Greeks checks are retained. Baseline Python reference method and historical CI remain in Git history. No Python package/runtime is required.

Benchmark using `blood bench --samples 3` on the pinned compiler. Three independent workloads report the tool's runtime and allocation statistics. Runner measurements are informational, not a claim of outperforming other libraries. Record environment and reproducibility details in changelog before release.
