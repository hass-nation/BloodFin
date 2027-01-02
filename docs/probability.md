# Probability distributions - v0.4.0 development draft

Core continuous distributions: Normal(mean, sd), Exponential(rate), LogNormal(log_mean, log_sd), Uniform(lo, hi). Discrete Bernoulli(success). All result-bearing APIs reject invalid parameters and nonfinite observations. Densities are per unit of observation and may underflow to zero; no nonfinite density may be returned. CDF is P(X <= x); survival is P(X > x), evaluated directly whenever cancellation would otherwise erase a small tail.

## Mathematics and conventions

Normal with z=(x-mu)/sigma: density exp(-z^2/2)/(sqrt(2*pi)*sigma), CDF erfc(-z/sqrt(2))/2, survival erfc(z/sqrt(2))/2. Use Blood standard-library transcendental operations, not a copied approximation. Compute density in log-space. If x-mu overflows, use x/sigma-mu/sigma. The standard quantile inverts the smaller tail on [0,40] using monotone bisection. Relative probability residual <=2e-12 is the primary stopping rule; best residual <=1e-10 may be accepted at machine stagnation. Otherwise return PrecisionLimit. This is a tail-probability criterion, not a certified x-error bound, and does not certify the final transformed quantile when location/scale rounding dominates. Unbounded endpoints p=0,1 rejected.

Exponential: rate >0, x>=0; PDF rate*exp(-rate*x), CDF -expm1(-rate*x), survival exp(-rate*x), quantile -log1p(-p)/rate. At p=0 return 0; p=1 rejected. For x<0 the density/CDF are zero and survival one.

Lognormal: log(X) has Normal(log_mean, log_sd) distribution. The Jacobian divides normal density by x; combine logarithms before exponentiation. At x<=0 PDF/CDF are zero; survival one. Quantile exp(normal_quantile(p)), p=0 returns 0, p=1 rejected; a positive quantile that underflows to zero gives PrecisionLimit.

Uniform: finite ordered bounds and representable width. PDF constant over support (including endpoints by convention), CDF linear and clamped outside; survival computed from the upper endpoint. Quantiles use convex combination of endpoints for p in [0,1].

Bernoulli: P(X=1)=success, P(X=0)=1-success. CDF is a right-continuous step function; generalized inverse is 0 for p <= 1-success, otherwise 1. Endpoint p=0 defined as 0 even for success=1; p=1 returns 0 for success=0, otherwise 1.

## Validation

Analytic symmetric normal density at zero, affine location/scale, standard normal quantile 0.975, independent closed-form exponential and uniform quantiles, lognormal transformation, Bernoulli mass. Tail inversion across probabilities from 1e-300 through 0.999999999999; normal symmetry and survival at x=10; exponential tiny probabilities using expm1/log1p; numerical integration of the standard normal density; invalid parameter and endpoint tests. Fifteen dedicated test definitions. Benchmark definitions for normal survival, normal inverse, exponential inverse; actual native timings not available until SDK is installed.

Reference definitions: NIST/SEMATECH e-Handbook of Statistical Methods, Probability Distributions https://www.itl.nist.gov/div898/handbook/eda/section3/eda36.htm. Formulae derived from distributions; no third-party implementation copied. Native standard-library math operations are public APIs.
