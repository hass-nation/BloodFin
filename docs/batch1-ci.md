# Batch I GitHub Actions evidence

Run 53249091108, job 164901942247, commit 90093024dc51a9ce72446750399b461dc62e3e70. Job native and all steps succeeded. Measured on hosted Ubuntu 24.04, x86_64. Three samples per benchmark; not a performance guarantee.

```
blood 0.0.28 (#de7e0ab5, store vintage #b6a0044a)
ok: check
ok listed=0 picked=240 executed=240 passed=240 failed=0 skipped=0 refused=0
ok listed=0 picked=240 executed=240 passed=240 failed=0 skipped=0 refused=0
Architecture:                            x86_64
Model name:                              AMD EPYC 7763 64-Core Processor
name                                           median ns/iter  p95 ns/iter  peak RSS
bloodfin.benchmarks.bench_adaptive_sine                8231.7        12187   2.0 MiB
bloodfin.benchmarks.bench_bond_metrics                 1922.2       1947.8   2.0 MiB
bloodfin.benchmarks.bench_bond_yield                   4533.1       4546.5   2.0 MiB
bloodfin.benchmarks.bench_bounded_projection            43.59        43.81   2.0 MiB
bloodfin.benchmarks.bench_cholesky_3x3                  211.1        213.7   2.0 MiB
bloodfin.benchmarks.bench_cir_zero_coupon               30.19        30.41   2.0 MiB
bloodfin.benchmarks.bench_compensated_sum                4.83         5.29   1.9 MiB
bloodfin.benchmarks.bench_coupon_schedule              4073.4       4086.7   2.0 MiB
bloodfin.benchmarks.bench_covariance_8                  51.24        51.72   2.0 MiB
bloodfin.benchmarks.bench_curve_bootstrap              8846.3       8871.2   2.0 MiB
bloodfin.benchmarks.bench_curve_discount                20.23        20.27   2.0 MiB
bloodfin.benchmarks.bench_drawdown                     6948.5       6951.9   2.0 MiB
bloodfin.benchmarks.bench_dual_curve_swap               709.0        714.7   2.0 MiB
bloodfin.benchmarks.bench_exponential_inverse            7.39         7.60   2.0 MiB
bloodfin.benchmarks.bench_factor_stress                 130.7        132.5   1.9 MiB
bloodfin.benchmarks.bench_flat_vol_fit                 5715.7       5726.0   2.0 MiB
bloodfin.benchmarks.bench_futures_margin                10.82        14.35   2.0 MiB
bloodfin.benchmarks.bench_gbm_step                      44.07        45.02   2.0 MiB
bloodfin.benchmarks.bench_golden_minimum                247.1        247.1   2.0 MiB
bloodfin.benchmarks.bench_gregorian_ordinal             44.16        44.22   2.0 MiB
bloodfin.benchmarks.bench_heston_mc                    250927       256144   2.0 MiB
bloodfin.benchmarks.bench_historical_es                137335       137364   2.1 MiB
bloodfin.benchmarks.bench_implied_volatility           4161.9       4163.3   2.0 MiB
bloodfin.benchmarks.bench_interpolate                    5.93         6.04   2.0 MiB
bloodfin.benchmarks.bench_lu_3x3                        136.0        136.1   1.9 MiB
bloodfin.benchmarks.bench_matrix_3x3                    107.6        108.5   1.9 MiB
bloodfin.benchmarks.bench_mc_asian_control             663663       668632   2.0 MiB
bloodfin.benchmarks.bench_mc_european                   97356        97419   2.0 MiB
bloodfin.benchmarks.bench_normal_quantile              3241.1       3241.1   2.0 MiB
bloodfin.benchmarks.bench_normal_tail                   34.73        34.77   2.0 MiB
bloodfin.benchmarks.bench_numerical_greeks              723.8        728.3   2.0 MiB
bloodfin.benchmarks.bench_ols_4x1                       827.6        834.6   2.0 MiB
bloodfin.benchmarks.bench_option_stress                 234.6        234.9   1.9 MiB
bloodfin.benchmarks.bench_portfolio_optimize            22346        22375   2.0 MiB
bloodfin.benchmarks.bench_qr_4x2                        263.8        264.1   2.0 MiB
bloodfin.benchmarks.bench_quantile_in_place_8           29.36        29.49   1.9 MiB
bloodfin.benchmarks.bench_random_normal                 19.22        19.28   2.0 MiB
bloodfin.benchmarks.bench_rolling_window_64             18.50        18.55   2.0 MiB
bloodfin.benchmarks.bench_root_bisection                298.8        299.9   2.0 MiB
bloodfin.benchmarks.bench_root_newton                   760.1        760.1   2.0 MiB
bloodfin.benchmarks.bench_root_secant                   888.1        905.8   2.0 MiB
bloodfin.benchmarks.bench_running_moments_8             51.68        52.55   2.0 MiB
bloodfin.benchmarks.bench_scaled_norm                    8.73         8.75   1.9 MiB
bloodfin.benchmarks.bench_simpson_128                  1585.7       1760.7   2.0 MiB
bloodfin.benchmarks.bench_small_log_return               8.12         8.18   2.0 MiB
bloodfin.benchmarks.bench_tree_american                156448       197087   2.0 MiB
bloodfin.benchmarks.bench_tree_european                 11155        11367   2.0 MiB
bloodfin.benchmarks.bench_volatility_surface            21.96        21.98   2.0 MiB
bloodfin.benchmarks.bench_wls_4x1                       796.9        797.8   2.0 MiB
bench: 49 benchmarks (-O3)
```

