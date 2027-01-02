# Box-constrained mean-variance allocation

The optimiser minimises 0.5*lambda*w^T C w - mu^T w for positive risk aversion lambda, positive definite covariance C and fully invested long-only positions with per-asset lower and upper bounds. Expected returns and covariance must be in consistent horizon units. Short positions, leverage, expected-return equality constraints, cardinality and turnover are not supported by this API. Feasibility requires sum(lower)<=1<=sum(upper), each bound between 0 and 1, and matching shapes. Covariance is scaled for the Cholesky validation; singular or ill-conditioned covariance is rejected rather than silently repaired.

The Euclidean projection onto the bounded simplex is characterised by w_i = clamp(z_i-lambda_proj, lower_i, upper_i). The sum decreases monotonically with lambda_proj; bisection of the finite bracket [min(z_i-upper_i),max(z_i-lower_i)] finds unit budget. An unresolved numeric projection is rejected, never repaired by arbitrary normalisation that could violate bounds.

The solver uses projected gradient with step 1/L where L=lambda*max_i sum_j |C_ij| bounds the Hessian spectral norm. Stationarity is the infinity norm of L*(w - project(w-gradient/L)), measured at the returned iterate. A small residual is an approximate first-order certificate for this convex problem; it is not exact optimality or an objective-gap guarantee for arbitrary scaling. Iteration-limit results are explicitly distinguished. Every result reports weights, expected return, variance, objective, stationarity, iterations and status.

The frontier function solves the same convex problem for each explicit positive risk-aversion value; these are supported mean-variance points, not a target-return grid. Check each convergence status. No historical return forecast, suitability determination or trading instruction is provided.

Fixtures cover the projection KKT form, active bounds, analytic two-asset optimum, fixed weights, monotone risk-aversion frontier, a three-asset independently enumerated feasible grid, infeasibility, indefinite covariance and explicit iteration-limit status.
