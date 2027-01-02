# Streaming statistics (v0.3.0 development draft)

Status: package check and 43/43 explicit VM tests passed on verified Windows Blood 0.0.28. Native linker lacks SDK/MSVC libraries; native tests and benchmark remain pending. No v0.3.0 release or version bump.

## Design and contracts

RunningMoments stores count, mean, unnormalised second central moment and extrema. Each insertion takes constant time and storage, updates through Welford's recurrence and rejects nonfinite or unrepresentable intermediate states before committing any mutations. Count is capped at 2^53 so integer-to-f64 count conversion is exact. Empty streams have no summary; singleton sample variance is undefined. Extrema are undefined for an empty stream.

For disjoint partitions A and B, let delta = meanB - meanA and n = nA + nB. The merged mean is meanA + delta*nB/n; the merged unnormalised central sum is M2A + M2B + delta�*nA*nB/n. This identity follows by shifting each partition's deviations to the combined mean and expanding the squares. Merge is constant-time, and floating-point order can affect the last bits. Degenerate or unrepresentable intermediate calculations produce an error even if another algorithm could represent the mathematical result.

RunningCovariance applies the same identity to paired observations, tracking sums of squared deviations for x and y and the cross-deviation sum. Population covariance divides by n, sample covariance by n-1. Pearson correlation is the cross sum divided by the square roots of both squared-deviation sums; undefined for a constant variable or fewer than two pairs. Very small excursions beyond [-1,1] (1e-12 maximum) are clamped to that interval; larger excursions are errors. Pair streams require equal lengths. Merge assumes disjoint partitions; it cannot detect overlapping input.

Weighted mean computes a convex combination of the preceding mean and the new observation. Weights must be finite and nonnegative; zero contributes nothing, all-zero weights are rejected. All observations must be finite, including zero-weight observations. A nonrepresentable total weight is rejected; highly unequal weights can lose small contributions due to rounding.

Quantiles use the Hyndman-Fan type 7 convention: interpolate the sorted sample at zero-based rank (n-1)*p. Probability must be finite and in [0,1]. quantile_sorted checks ordering and finiteness in O(n), then interpolates in O(1). quantile_in_place first checks the entire buffer and then performs an original in-place max-heap construction and extraction (O(n log n), O(1) auxiliary storage); a successful call changes the caller's sample ordering. Invalid arguments are rejected before mutation. No missing-value imputation is implicit.

## Validation plan

Hand-computed or algebraically derived vectors: Welford example (mean=5, population variance=4), affine relation y=11-2x (sample covariance=-10/3, correlation=-1), mixed covariance example (population covariance=1.875), equal spacing type-7 quartiles. Verify empty partitions, transactional rejection, large offsets, weighted scaling, duplicate quantiles, sortedness, bounds and monotonicity.

Run blood check, blood test, blood test --engine native and blood bench --samples 3 on the pinned compiler. Capture full execution logs, failure/skip counts, machine and compiler metadata. Benchmark additions are defined but no timings are available.

Reference provenance (mathematical definitions, not implementation donors):
- Welford, B.P. (1962), Note on a Method for Calculating Corrected Sums of Squares and Products, DOI 10.1080/00401706.1962.10490022.
- Hyndman and Fan (1996), Sample Quantiles in Statistical Packages, DOI 10.1080/00031305.1996.10473566.
- Merge identities derived by expanding deviations around the combined mean; no third-party software source copied.
