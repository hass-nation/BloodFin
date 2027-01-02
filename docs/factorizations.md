# Matrix factorisations and linear solvers — v0.6.0 development draft

Original implementations use the private checked Matrix representation, Blood standard floating-point primitives and the original compensated Sum helper. No external solver or source donor.

Inputs: LU/Cholesky require an n-by-n matrix. Thin QR requires m>=n. The caller chooses a finite tolerance in [0,1). A pivot must be nonzero and, for tol>0, its magnitude divided by max absolute original entry must exceed tol. This is a relative numerical rejection threshold, not a condition-number estimate or rank certificate. Use positive tolerances with floating-point data. A zero tolerance merely requires an exactly nonzero computed pivot. Arithmetic overflow in intermediates returns NonFinite.

## LU

Partial pivoting chooses the maximum magnitude in the remaining column and swaps complete rows and permutation entries, preserving PA=LU. Packed representation stores unit lower off-diagonal multipliers and upper triangle. Forward substitution solves Ly=Pb and backward substitution solves Ux=y. FMA helps reduce elimination rounding. A signed log determinant accumulates logarithms of pivot magnitudes and combines pivot signs with permutation parity; avoids raw determinant product overflow/underflow. Computational work O(n^3) factorisation, O(n^2) solves, O(n^2) storage.

## Cholesky

Validate symmetry relative to original matrix maximum absolute entry; zero tolerance requires exact pair equality. For nonzero tolerance, accepted asymmetric pairs are averaged to define a symmetric approximate matrix. Recurrence L_ij=(A_ij - sum_{k<j} L_ik*L_jk)/L_jj for i>j, L_ii=sqrt(A_ii - sum_{k<i} L_ik^2). Reject nonpositive diagonal residuals, small positive pivots according to tol. Solve LL^T x=b by two triangular substitutions. O(n^3) factorisation, O(n^2) solves and storage.

## QR

Thin, full-column-rank QR by modified Gram-Schmidt with a second orthogonalisation pass. Each column residual v begins as a column of A; subtract projections onto already computed columns of Q, accumulating coefficients in R. Repeat projections to recover orthogonality lost through rounding, then normalise by scaled norm2. The resulting thin Q is m-by-n, R is n-by-n. Reject rank-deficient columns according to tolerance; wide matrices unsupported. Solve least squares via Q^T b and upper triangular substitution, not normal equations. O(mn^2) work, O(mn+n^2) storage. No column pivoting, minimum-norm solution for deficient rank, or full condition estimation in this version.

## Validation

PA=LU, LL^T=A, QR=A, Q^T Q=I, known linear-system solutions and residuals, signed log determinant including determinant far beyond f64 range, noisy straight-line fit from independently calculated sums (intercept .9, slope 1.4), residual orthogonality, nearly dependent columns, singular/indefinite/semidefinite/asymmetric matrices, mismatched right-hand sides and tolerance errors. Twelve dedicated tests; three benchmark workloads for factorisation and solve. Native benchmark values pending compiler linker dependencies.
