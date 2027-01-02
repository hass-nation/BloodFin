# Synthetic research consumer
This independent workspace member declares BloodFin as a local package dependency. It prices a synthetic European call and put, parses three synthetic OHLCV bars, then runs a next-open backtest with integer cash and fees. No real market data, accounts or network calls.

From the root workspace:
- blood check examples/research
- blood test --engine vm -k "separate consumer"
- cd examples/research; blood run (native linker and SDK required)

The consumer VM test checks the analytic call value and independently calculated final equity (1086 tick-lot units, two fills). The executable has not been run locally with the missing Windows native SDK.
