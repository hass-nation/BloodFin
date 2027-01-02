# Independent correctness audit

The audit supplements earlier module tests with five cross-module or adversarial cases:
1. CSV overflow classification in every field, excess-column early rejection, and CRLF handling. The CSV byte cap is derived from maximum canonical row width and one million records; the parser now pre-rejects excess separators and preserves overflow errors rather than converting them to generic syntax errors.
2. Binary OHLCV encode/decode, next-open backtest and separate FIFO ledger; reconcile ending inventory, cash, equity and fees using recorded fills.
3. Independently planned displayed-depth sweep and deterministic price-time matching agree on notional and remaining depth.
4. European PDE call/put parity and zero-intensity jump mixture consistency against analytic European pricing.
5. Extreme-scale chart geometry remains finite and valid.

The walk-forward work cap bounds aggregate candidate training and test evaluation; independent fold evaluation remains synthetic and not a continuously funded portfolio. Existing module tests include analytical and explicit arithmetic references, deterministic seeds, error paths, invariants and independent enumeration where relevant. All five focused audit tests passed in the Windows Blood VM; full integration results are recorded in DEVELOPMENT_STATUS.md, not inferred from these isolated tests.

These are numerical and software consistency checks, not regulatory validation or evidence of trading profitability. Models retain discretisation, sampling, calibration, liquidity and floating-point limitations documented in each module. The native-only storage test, graphical application and platform CI have separate verification requirements.

Additional focused tests (all 3/3 passed in isolated Blood VM):
- European pricing grid: 108 parameter combinations, call/put pricing bounds, monotonic volatility, discounted parity, implied-volatility inversion checked by repricing.
- 128 mixed limit requests with GTC/IOC/FOK and explicit cancels: every request quantity reconciles; total submitted quantity equals twice the matched quantity plus cancelled and resting quantity, uncrossed best bid/ask and sorted aggregated levels reconcile after each event.
- 200 synthetic bars with changing prices, volume, targets and a 25% participation cap: independent shadow cash, inventory, equity, fee and per-fill participation accounting matches the report at every bar.
These are deterministic test cases, not evidence of production trading performance.
