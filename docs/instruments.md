# Prospective swaps, forwards, FRAs and futures

Swap valuation uses two explicit curves with matching as-of dates: one for discounting payment dates and the other for projecting floating coupons. Either may be the same curve. Each leg supplies its own contiguous coupon schedule with contractual accrual factors. Both legs must span the same start and end dates. Historical fixings, already-started periods, principal exchanges and collateral adjustments are outside this model.

For each floating coupon at accrual start a, end b and payment p, its projected cashflow per unit notional equals D_proj(a)/D_proj(b) - 1 + spread*accrual. The discount-weighted sum is the floating leg value per notional. The fixed leg is fixed_rate * sum(accrual * D_disc(p)); the latter sum is the annuity. Dividing floating per-unit PV by the annuity gives the par fixed rate. Pay-fixed PV is notional times the difference of legs, receive-fixed reverses it. Fixed DV01 is the signed PV change for a one basis point change in the contractual coupon with curves held fixed (not curve DV01). Negative projected or fixed rates are valid.

For an asset forward with spot S, funding factor D and dividend factor Q, prepaid value is S*Q and fair delivery price is S*Q/D. Long position PV is quantity*(S*Q - delivery*D); short reverses the sign. This assumes deterministic carry and continuous proportional dividends, not discrete dividend cashflows.

A prospective FRA uses the ratio of projection factors to compute the simple rate on contractual accrual; the projected end-date payoff is discounted by the funding factor. The separate fixing_cash field computes the hypothetical fixing-date cash settlement using that same projected fixing. It is not a stochastic expectation of fixing-date settlement.

Futures margin tracks signed contract count times multiplier times successive quote changes. The cumulative variation margin is a compensated sum. Quotes may be negative. This is a settlement-accounting model, not a stochastic futures-versus-forward convexity adjustment or clearing margin simulator.

The verification fixtures are direct arithmetic: two-pillar dual-curve swap par value and payer/receiver symmetry, single-curve telescoping with mismatched payment frequencies, hand-calculated forward and FRA, and daily futures margin including negative prices.
