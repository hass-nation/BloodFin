# Dense linear algebra - v0.5.0 development draft

Matrix owns contiguous row-major f64 storage (index row*ncols+col); its private shape and storage fields cannot be modified by callers. Constructors reject zero dimensions, mismatched lengths, nonfinite entries, and more than four million cells (~32 MB f64 payload), checking limits before multiplying dimensions. This is a conservative reference-library allocation policy, not an operating-system memory guarantee. Bounds checking precedes indexing; set validates before mutation. to_row_major explicitly clones the data.

Operations: transpose, identity, elementwise addition/subtraction/multiplication, scalar scaling, dot product, matrix-vector product, matrix-matrix product, outer product, trace and Frobenius/Euclidean norms. Shape mismatch and nonrepresentable operations return typed errors; no broadcasting, implicit coercion, sparse representation or external BLAS. Zero-sized vectors are accepted by dot/norm (both return zero).

Complexity: transpose O(mn), elementwise O(mn), matvec O(mn), matmul O(mnp) with O(np) transposed right-hand operand in addition to output; trace O(n), scaled norm O(mn). The original reference multiplication uses contiguous row traversal in both operands and the existing BloodFin compensated Sum to reduce cancellation. Product rounding is still ordinary f64; intermediate product or sum overflow is rejected even when an exact real result might be finite.

Scaled Euclidean norm tracks a maximum absolute scale and sum of squared scaled values. When a new maximum appears, rescale the preceding sum by (old/new)^2. This follows directly from factoring out the maximum term, avoiding squaring very large or tiny values before normalisation. If the resulting norm cannot be represented, return NonFinite.

Mathematical fixtures: 2x3 by 3x2 -> [[58,64],[139,154]], cancellation [1e16,1,-1e16] dot unit weights -> 1; norm of (3,4) -> 5 including scaling by 1e�200; trace and Frobenius of [[1,2],[3,4]]; identity, transpose roundtrip, transpose-product identity across 25 deterministic matrices, invalid shapes and overflow. This is algebraic reference evidence, not comparison against a library implementation.

Twelve dedicated tests; benchmark definitions for 3x3 multiplication and scaled vector norm. Native timings pending the Windows SDK or alternative native runner.
