# Public API reference

Generated from the Blood compiler map of the BloodFin development candidate. This reference describes public names and signatures, not a guarantee of API stability. See the linked module design notes in the README for conventions and failure modes.

## adaptive.blood

~~~blood
pub struct bloodfin.numerics.AdaptiveConfig
pub struct bloodfin.numerics.AdaptiveReport
pub enum bloodfin.numerics.AdaptiveStatus
pub struct bloodfin.numerics.MinConfig
pub struct bloodfin.numerics.MinReport
pub enum bloodfin.numerics.SearchStatus
pub fn bloodfin.numerics.adaptive_integrate(a0:f64,b0:f64,cfg:AdaptiveConfig,f:f64->Option<f64>)->Result<AdaptiveReport,NumericError>
pub fn bloodfin.numerics.minimize(lo0:f64,hi0:f64,cfg:MinConfig,f:f64->Option<f64>)->Result<MinReport,NumericError>
~~~

## allocation.blood

~~~blood
pub enum bloodfin.allocation.AllocationError
pub struct bloodfin.allocation.Contributions
pub struct bloodfin.allocation.RiskBudgetConfig
pub struct bloodfin.allocation.RiskBudgetReport
pub enum bloodfin.allocation.Status
pub fn bloodfin.allocation.condition_covariance(c:bloodfin.linalg.Matrix,shrinkage:f64,ridge:f64)->Result<bloodfin.linalg.Matrix,AllocationError>
pub fn bloodfin.allocation.risk_budget(c:bloodfin.linalg.Matrix,budgets:[f64],cfg:RiskBudgetConfig)->Result<RiskBudgetReport,AllocationError>
pub fn bloodfin.allocation.risk_contributions(c:bloodfin.linalg.Matrix,w:[f64])->Result<Contributions,AllocationError>
~~~

## backtest.blood

~~~blood
pub enum bloodfin.backtest.BacktestError
pub struct bloodfin.backtest.Config
pub struct bloodfin.backtest.Fill
pub struct bloodfin.backtest.Point
pub struct bloodfin.backtest.Report
pub enum bloodfin.backtest.Side
pub fn bloodfin.backtest.run(bars:[bloodfin.marketdata.Bar],targets:[Option<u64>],cfg:Config)->Result<Report,BacktestError>
pub fn bloodfin.backtest.sma_targets(bars:[bloodfin.marketdata.Bar],fast:u64,slow:u64,quantity:u64)->Result<Vec<Option<u64>>,BacktestError>
~~~

## bonds.blood

~~~blood
pub struct bloodfin.fixedincome.Bond
pub fn bloodfin.fixedincome.Bond.accrued(b:Bond,s:bloodfin.time.Date)->Result<f64,BondError>
pub fn bloodfin.fixedincome.Bond.cashflows(b:Bond)->Vec<Cashflow>
pub fn bloodfin.fixedincome.Bond.metrics(b:Bond,settle:bloodfin.time.Date,y:f64)->Result<BondMetrics,BondError>
pub fn bloodfin.fixedincome.Bond.periods(b:Bond)->Vec<bloodfin.time.CouponPeriod>
pub fn bloodfin.fixedincome.Bond.terms(b:Bond)->BondTerms
pub fn bloodfin.fixedincome.Bond.yield_from_clean(b:Bond,s:bloodfin.time.Date,target:f64,lo:f64,hi:f64,tol:f64)->Result<YieldReport,BondError>
pub fn bloodfin.fixedincome.Bond.yield_from_dirty(b:Bond,s:bloodfin.time.Date,target:f64,lo:f64,hi:f64,tol:f64)->Result<YieldReport,BondError>
pub enum bloodfin.fixedincome.BondError
pub struct bloodfin.fixedincome.BondMetrics
pub struct bloodfin.fixedincome.BondTerms
pub struct bloodfin.fixedincome.Cashflow
pub struct bloodfin.fixedincome.YieldReport
pub fn bloodfin.fixedincome.discount_factor(y:f64,frequency:u64,t:f64)->Result<f64,BondError>
pub fn bloodfin.fixedincome.fixed_rate(terms:BondTerms,c:bloodfin.time.Calendar)->Result<Bond,BondError>
~~~

## book.blood

~~~blood
pub struct bloodfin.book.Book
pub fn bloodfin.book.Book.active(b:Book)->Vec<Resting>
pub fn bloodfin.book.Book.best(b:Book,side:Side)->Option<Resting>
pub fn bloodfin.book.Book.cancel(mut b:Book,id:u64)->Result<u64,BookError>
pub fn bloodfin.book.Book.levels(b:Book,side:Side)->Result<Vec<Level>,BookError>
pub fn bloodfin.book.Book.new(limit:u64)->Result<Book,BookError>
pub fn bloodfin.book.Book.order(b:Book,id:u64)->Option<Resting>
pub fn bloodfin.book.Book.reduce(mut b:Book,id:u64,quantity:u64)->Result<u64,BookError>
pub fn bloodfin.book.Book.submit(mut b:Book,q:Request)->Result<Execution,BookError>
pub enum bloodfin.book.BookError
pub struct bloodfin.book.Execution
pub struct bloodfin.book.Fill
pub enum bloodfin.book.Kind
pub struct bloodfin.book.Level
pub struct bloodfin.book.Request
pub struct bloodfin.book.Resting
pub enum bloodfin.book.Side
pub enum bloodfin.book.TimeInForce
~~~

## calibration.blood

~~~blood
pub enum bloodfin.calibration.CalibrationError
pub struct bloodfin.calibration.Config
pub struct bloodfin.calibration.Quote
pub struct bloodfin.calibration.Report
pub struct bloodfin.calibration.Residual
pub fn bloodfin.calibration.fit_flat_vol(quotes:[Quote],cfg:Config)->Result<Report,CalibrationError>
~~~

## charts.blood

~~~blood
pub struct bloodfin.charts.Axis
pub enum bloodfin.charts.ChartError
pub struct bloodfin.charts.Frame
pub struct bloodfin.charts.Pixel
pub struct bloodfin.charts.Plot
pub struct bloodfin.charts.Sample
pub struct bloodfin.charts.Tick
pub fn bloodfin.charts.envelope(samples:[Sample],buckets:u64)->Result<Vec<Sample>,ChartError>
pub fn bloodfin.charts.line(samples:[Sample],frame:Frame,tick_count:u64)->Result<Plot,ChartError>
~~~

## curves.blood

~~~blood
pub struct bloodfin.curves.BootstrapConfig
pub struct bloodfin.curves.BootstrapResult
pub struct bloodfin.curves.CalibrationInstrument
pub fn bloodfin.curves.CalibrationInstrument.new(maturity:bloodfin.time.Date,price:f64,flows:[bloodfin.fixedincome.Cashflow])->Result<CalibrationInstrument,CurveError>
pub struct bloodfin.curves.CalibrationPoint
pub struct bloodfin.curves.Curve
pub fn bloodfin.curves.Curve.as_of(c:Curve)->bloodfin.time.Date
pub fn bloodfin.curves.Curve.discount(c:Curve,d:bloodfin.time.Date,policy:Extrapolation)->Result<f64,CurveError>
pub fn bloodfin.curves.Curve.discount_factors(c:Curve)->Vec<f64>
pub fn bloodfin.curves.Curve.discount_time(c:Curve,t:f64,policy:Extrapolation)->Result<f64,CurveError>
pub fn bloodfin.curves.Curve.forward_rate(c:Curve,a:bloodfin.time.Date,b:bloodfin.time.Date,convention:ForwardConvention,policy:Extrapolation)->Result<f64,CurveError>
pub fn bloodfin.curves.Curve.new(asof:bloodfin.time.Date,dc:bloodfin.time.DayCount,dates:[bloodfin.time.Date],dfs:[f64])->Result<Curve,CurveError>
pub fn bloodfin.curves.Curve.pillar_count(c:Curve)->u64
pub fn bloodfin.curves.Curve.pillar_dates(c:Curve)->Vec<bloodfin.time.Date>
pub fn bloodfin.curves.Curve.present_value(c:Curve,flows:[bloodfin.fixedincome.Cashflow],policy:Extrapolation)->Result<f64,CurveError>
pub fn bloodfin.curves.Curve.zero_rate(c:Curve,d:bloodfin.time.Date,policy:Extrapolation)->Result<f64,CurveError>
pub enum bloodfin.curves.CurveError
pub enum bloodfin.curves.Extrapolation
pub enum bloodfin.curves.ForwardConvention
pub fn bloodfin.curves.bootstrap(asof:bloodfin.time.Date,dc:bloodfin.time.DayCount,instruments:[CalibrationInstrument],cfg:BootstrapConfig)->Result<BootstrapResult,CurveError>
~~~

## dates.blood

~~~blood
pub enum bloodfin.time.BusinessConvention
pub struct bloodfin.time.Calendar
pub fn bloodfin.time.Calendar.adjust(c:Calendar,a:Date,convention:BusinessConvention)->Result<Date,DateError>
pub fn bloodfin.time.Calendar.is_business_day(c:Calendar,a:Date)->bool
pub fn bloodfin.time.Calendar.new(holidays:[Date])->Result<Calendar,DateError>
pub fn bloodfin.time.Calendar.weekends_only()->Calendar
pub struct bloodfin.time.CouponPeriod
pub struct bloodfin.time.Date
pub fn bloodfin.time.Date.add_days(a:Date,delta:i64)->Result<Date,DateError>
pub fn bloodfin.time.Date.add_months(a:Date,delta:i64,preserve_eom:bool)->Result<Date,DateError>
pub fn bloodfin.time.Date.day(a:Date)->u64
pub fn bloodfin.time.Date.from_ordinal(day:u64)->Result<Date,DateError>
pub fn bloodfin.time.Date.is_end_of_month(a:Date)->bool
pub fn bloodfin.time.Date.month(a:Date)->u64
pub fn bloodfin.time.Date.new(y:u64,m:u64,d:u64)->Result<Date,DateError>
pub fn bloodfin.time.Date.ordinal(a:Date)->u64
pub fn bloodfin.time.Date.weekday(a:Date)->u64
pub fn bloodfin.time.Date.year(a:Date)->u64
pub enum bloodfin.time.DateError
pub enum bloodfin.time.DayCount
pub struct bloodfin.time.ScheduleConfig
pub enum bloodfin.time.StubPolicy
pub fn bloodfin.time.coupon_schedule(start:Date,end:Date,c:Calendar,cfg:ScheduleConfig)->Result<Vec<CouponPeriod>,DateError>
pub fn bloodfin.time.days_between(a:Date,b:Date)->i64
pub fn bloodfin.time.days_in_month(y:u64,m:u64)->Option<u64>
pub fn bloodfin.time.leap_year(y:u64)->bool
pub fn bloodfin.time.year_fraction(a0:Date,b0:Date,dc:DayCount)->f64
~~~

## econometrics.blood

~~~blood
pub struct bloodfin.econometrics.ARMA
pub enum bloodfin.econometrics.EconError
pub struct bloodfin.econometrics.Evaluation
pub struct bloodfin.econometrics.FitConfig
pub struct bloodfin.econometrics.FitReport
pub struct bloodfin.econometrics.Forecast
pub fn bloodfin.econometrics.acf(y:[f64],max_lag:u64)->Result<Vec<f64>,EconError>
pub fn bloodfin.econometrics.conditional_residuals(m:ARMA,y:[f64])->Result<Evaluation,EconError>
pub fn bloodfin.econometrics.fit_ar(y:[f64],order:u64,tol:f64)->Result<FitReport,EconError>
pub fn bloodfin.econometrics.fit_arma(y:[f64],p:u64,q:u64,c:FitConfig)->Result<FitReport,EconError>
pub fn bloodfin.econometrics.forecast(m:ARMA,y:[f64],horizon:u64)->Result<Forecast,EconError>
pub fn bloodfin.econometrics.ljung_box(y:[f64],lags:u64)->Result<f64,EconError>
~~~

## economics.blood

~~~blood
pub enum bloodfin.economics.BellmanError
pub struct bloodfin.economics.HorizonReport
pub struct bloodfin.economics.MDP
pub fn bloodfin.economics.MDP.bellman(m:MDP,v:[f64])->Result<(Vec<f64>,Vec<u64>),BellmanError>
pub fn bloodfin.economics.MDP.evaluate_policy(m:MDP,policy:[u64],tol:f64)->Result<Vec<f64>,BellmanError>
pub fn bloodfin.economics.MDP.finite_horizon(m:MDP,terminal:[f64],horizon:u64)->Result<HorizonReport,BellmanError>
pub fn bloodfin.economics.MDP.new(n:u64,a:u64,rewards:[f64],p:[f64],allowed:[bool],discount:f64)->Result<MDP,BellmanError>
pub fn bloodfin.economics.MDP.policy_iteration(m:MDP,initial:[u64],tol:f64,max_iter:u64)->Result<Report,BellmanError>
pub fn bloodfin.economics.MDP.value_iteration(m:MDP,initial:[f64],tolerance:f64,max_iter:u64)->Result<Report,BellmanError>
pub struct bloodfin.economics.Report
~~~

## factorizations.blood

~~~blood
pub struct bloodfin.linalg.CholeskyFactor
pub fn bloodfin.linalg.CholeskyFactor.lower(f: CholeskyFactor) -> Matrix
pub fn bloodfin.linalg.CholeskyFactor.solve(f: CholeskyFactor, b: [f64]) -> Result<Vec<f64>, LinearError>
pub struct bloodfin.linalg.LuFactor
pub fn bloodfin.linalg.LuFactor.lower(f: LuFactor) -> Matrix
pub fn bloodfin.linalg.LuFactor.permutation(f: LuFactor) -> Vec<u64>
pub fn bloodfin.linalg.LuFactor.slogdet(f: LuFactor) -> Result<(i64, f64), LinearError>
pub fn bloodfin.linalg.LuFactor.solve(f: LuFactor, b: [f64]) -> Result<Vec<f64>, LinearError>
pub fn bloodfin.linalg.LuFactor.upper(f: LuFactor) -> Matrix
pub struct bloodfin.linalg.QrFactor
pub fn bloodfin.linalg.QrFactor.q(f: QrFactor) -> Matrix
pub fn bloodfin.linalg.QrFactor.r(f: QrFactor) -> Matrix
pub fn bloodfin.linalg.QrFactor.solve_least_squares(f: QrFactor, b: [f64]) -> Result<Vec<f64>, LinearError>
pub fn bloodfin.linalg.cholesky(a: Matrix, tol: f64) -> Result<CholeskyFactor, LinearError>
pub fn bloodfin.linalg.lu_factor(a: Matrix, tol: f64) -> Result<LuFactor, LinearError>
pub fn bloodfin.linalg.qr_factor(a: Matrix, tol: f64) -> Result<QrFactor, LinearError>
~~~

## inspector.blood

~~~blood
pub struct bloodfin.inspector.BacktestView
pub struct bloodfin.inspector.BookView
pub enum bloodfin.inspector.Command
pub struct bloodfin.inspector.Cursor
pub fn bloodfin.inspector.Cursor.new(length:u64)->Result<Cursor,InspectError>
pub fn bloodfin.inspector.Cursor.step(c:Cursor,action:Command)->Result<Cursor,InspectError>
pub enum bloodfin.inspector.InspectError
pub fn bloodfin.inspector.backtest_at(r:bloodfin.backtest.Report,c:Cursor)->Result<BacktestView,InspectError>
pub fn bloodfin.inspector.book_at(r:bloodfin.replay.Report,c:Cursor)->Result<BookView,InspectError>
pub fn bloodfin.inspector.seek_book(r:bloodfin.replay.Report,time:u64)->Result<u64,InspectError>
~~~

## instruments.blood

~~~blood
pub struct bloodfin.instruments.FRAReport
pub struct bloodfin.instruments.ForwardReport
pub struct bloodfin.instruments.FuturesReport
pub enum bloodfin.instruments.InstrumentError
pub enum bloodfin.instruments.Position
pub enum bloodfin.instruments.SwapDirection
pub struct bloodfin.instruments.SwapReport
pub struct bloodfin.instruments.SwapTerms
pub fn bloodfin.instruments.asset_forward(spot:f64,funding_df:f64,dividend_df:f64,delivery:f64,quantity:f64,position:Position)->Result<ForwardReport,InstrumentError>
pub fn bloodfin.instruments.asset_forward_curves(spot:f64,funding:bloodfin.curves.Curve,dividends:bloodfin.curves.Curve,maturity:bloodfin.time.Date,delivery:f64,quantity:f64,position:Position,policy:bloodfin.curves.Extrapolation)->Result<ForwardReport,InstrumentError>
pub fn bloodfin.instruments.fra(notional:f64,strike:f64,accrual:f64,projection_start:f64,projection_end:f64,discount_end:f64,position:Position)->Result<FRAReport,InstrumentError>
pub fn bloodfin.instruments.futures_margin(initial_quote:f64,settlements:[f64],multiplier:f64,contracts:u64,position:Position)->Result<FuturesReport,InstrumentError>
pub fn bloodfin.instruments.interest_rate_swap(discount:bloodfin.curves.Curve,projection:bloodfin.curves.Curve,fixed:[bloodfin.time.CouponPeriod],floating:[bloodfin.time.CouponPeriod],terms:SwapTerms,policy:bloodfin.curves.Extrapolation)->Result<SwapReport,InstrumentError>
~~~

## jumps.blood

~~~blood
pub struct bloodfin.jumps.Config
pub enum bloodfin.jumps.JumpError
pub struct bloodfin.jumps.MixtureReport
pub struct bloodfin.jumps.Model
pub struct bloodfin.jumps.PathContract
pub enum bloodfin.jumps.PathPayoff
pub struct bloodfin.jumps.Report
pub fn bloodfin.jumps.european_mixture(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,m:Model,max_terms:u64)->Result<MixtureReport,JumpError>
pub fn bloodfin.jumps.path_value(c:PathContract,path:[f64])->Result<f64,JumpError>
pub fn bloodfin.jumps.poisson(mut rng:bloodfin.stochastic.Random,mean:f64)->Result<u64,JumpError>
pub fn bloodfin.jumps.simulate(c:PathContract,m:Model,cfg:Config)->Result<Report,JumpError>
~~~

## ledger.blood

~~~blood
pub struct bloodfin.ledger.Account
pub struct bloodfin.ledger.Ledger
pub fn bloodfin.ledger.Ledger.account(l:Ledger,marks:[Mark])->Result<Account,LedgerError>
pub fn bloodfin.ledger.Ledger.apply(mut l:Ledger,t:Trade)->Result<u64,LedgerError>
pub fn bloodfin.ledger.Ledger.cash(l:Ledger)->u64
pub fn bloodfin.ledger.Ledger.new(cash:u64)->Ledger
pub fn bloodfin.ledger.Ledger.position(l:Ledger,instrument:u64)->Result<u64,LedgerError>
pub enum bloodfin.ledger.LedgerError
pub struct bloodfin.ledger.Lot
pub struct bloodfin.ledger.Mark
pub enum bloodfin.ledger.Side
pub struct bloodfin.ledger.Sweep
pub struct bloodfin.ledger.SweepFill
pub struct bloodfin.ledger.Trade
pub fn bloodfin.ledger.sweep(side:Side,levels:[bloodfin.book.Level],quantity:u64,limit:Option<u64>,cash:u64,fee:u64)->Result<Sweep,LedgerError>
~~~

## marketdata.blood

~~~blood
pub struct bloodfin.marketdata.Bar
pub fn bloodfin.marketdata.Bar.valid(b:Bar)->bool
pub enum bloodfin.marketdata.DataError
pub struct bloodfin.marketdata.Quote
pub fn bloodfin.marketdata.Quote.valid(q:Quote)->bool
pub struct bloodfin.marketdata.Trade
pub fn bloodfin.marketdata.Trade.valid(t:Trade)->bool
pub fn bloodfin.marketdata.decode_bars(d:[u8])->Result<Vec<Bar>,DataError>
pub fn bloodfin.marketdata.encode_bars(bars:[Bar])->Result<Vec<u8>,DataError>
pub fn bloodfin.marketdata.from_csv(d:[u8])->Result<Vec<Bar>,DataError>
pub fn bloodfin.marketdata.load_bars(path:str)->Result<Vec<Bar>,DataError> needs {std.sys.Fs} fails {std.sys.IoError}
pub fn bloodfin.marketdata.save_bars(path:str,bars:[Bar])->Result<u64,DataError> needs {std.sys.Fs} fails {std.sys.IoError}
pub fn bloodfin.marketdata.to_csv(bars:[Bar])->Result<Vec<u8>,DataError>
pub fn bloodfin.marketdata.validate_bars(bars:[Bar])->Result<u64,DataError>
~~~

## matrix.blood

~~~blood
pub enum bloodfin.linalg.ElementOp
pub enum bloodfin.linalg.LinearError
pub struct bloodfin.linalg.Matrix
pub fn bloodfin.linalg.Matrix.cols(m: Matrix) -> u64
pub fn bloodfin.linalg.Matrix.frobenius(m: Matrix) -> Result<f64, LinearError>
pub fn bloodfin.linalg.Matrix.from_row_major(rows: u64, cols: u64, xs: [f64]) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.Matrix.get(m: Matrix, row: u64, col: u64) -> Result<f64, LinearError>
pub fn bloodfin.linalg.Matrix.identity(n: u64) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.Matrix.rows(m: Matrix) -> u64
pub fn bloodfin.linalg.Matrix.scale(a: Matrix, k: f64) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.Matrix.set(mut m: Matrix, row: u64, col: u64, x: f64) -> Result<f64, LinearError>
pub fn bloodfin.linalg.Matrix.to_row_major(m: Matrix) -> Vec<f64>
pub fn bloodfin.linalg.Matrix.trace(m: Matrix) -> Result<f64, LinearError>
pub fn bloodfin.linalg.Matrix.transpose(m: Matrix) -> Matrix
pub fn bloodfin.linalg.Matrix.zeros(rows: u64, cols: u64) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.dot(xs: [f64], ys: [f64]) -> Result<f64, LinearError>
pub fn bloodfin.linalg.elementwise(a: Matrix, b: Matrix, op: ElementOp) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.matmul(a: Matrix, b: Matrix) -> Result<Matrix, LinearError>
pub fn bloodfin.linalg.matvec(a: Matrix, x: [f64]) -> Result<Vec<f64>, LinearError>
pub fn bloodfin.linalg.norm2(xs: [f64]) -> Result<f64, LinearError>
pub fn bloodfin.linalg.outer(xs: [f64], ys: [f64]) -> Result<Matrix, LinearError>
~~~

## models.blood

~~~blood
pub struct bloodfin.models.CIR
pub fn bloodfin.models.CIR.conditional_mean(p:CIR,r:f64,t:f64)->Result<f64,ModelError>
pub fn bloodfin.models.CIR.conditional_variance(p:CIR,r:f64,t:f64)->Result<f64,ModelError>
pub fn bloodfin.models.CIR.feller(p:CIR)->Result<bool,ModelError>
pub fn bloodfin.models.CIR.projected_step(p:CIR,v:f64,dt:f64,z:f64)->Result<CIRStep,ModelError>
pub fn bloodfin.models.CIR.zero_price(p:CIR,r:f64,t:f64)->Result<f64,ModelError>
pub struct bloodfin.models.CIRStep
pub struct bloodfin.models.Heston
pub fn bloodfin.models.Heston.european_mc(p:Heston,initial:HestonState,strike:f64,years:f64,side:bloodfin.pricing.Side,paths:u64,steps:u64,seed:u64)->Result<HestonReport,ModelError>
pub fn bloodfin.models.Heston.step(p:Heston,s:HestonState,dt:f64,z_spot:f64,z_independent:f64)->Result<HestonStep,ModelError>
pub struct bloodfin.models.HestonReport
pub struct bloodfin.models.HestonState
pub struct bloodfin.models.HestonStep
pub enum bloodfin.models.ModelError
pub struct bloodfin.models.Vasicek
pub fn bloodfin.models.Vasicek.step(p:Vasicek,r:f64,dt:f64,z:f64)->Result<f64,ModelError>
pub fn bloodfin.models.Vasicek.zero_price(p:Vasicek,r:f64,t:f64)->Result<f64,ModelError>
~~~

## montecarlo.blood

~~~blood
pub struct bloodfin.montecarlo.Config
pub enum bloodfin.montecarlo.MonteError
pub enum bloodfin.montecarlo.Payoff
pub struct bloodfin.montecarlo.Report
pub enum bloodfin.montecarlo.VarianceReduction
pub fn bloodfin.montecarlo.price(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,payoff:Payoff,cfg:Config)->Result<Report,MonteError>
~~~

## numerics.blood

~~~blood
pub enum bloodfin.numerics.Boundary
pub enum bloodfin.numerics.IntegralMethod
pub struct bloodfin.numerics.IntegralReport
pub enum bloodfin.numerics.NumericError
pub struct bloodfin.numerics.RootConfig
pub enum bloodfin.numerics.RootMethod
pub struct bloodfin.numerics.RootReport
pub fn bloodfin.numerics.RootReport.residual_met(r: RootReport) -> bool
pub enum bloodfin.numerics.RootStatus
pub struct bloodfin.numerics.Sum
pub fn bloodfin.numerics.Sum.add(mut s: Sum, x: f64) -> bool
pub fn bloodfin.numerics.Sum.new() -> Sum
pub fn bloodfin.numerics.Sum.value(s: Sum) -> Result<f64, NumericError>
pub fn bloodfin.numerics.bracketed(lo: f64, hi: f64, cfg: RootConfig, f: f64 -> Option<f64>) -> Result<RootReport, NumericError>
pub fn bloodfin.numerics.compensated_sum(xs: [f64]) -> Result<f64, NumericError>
pub fn bloodfin.numerics.integrate(a: f64, b: f64, panels: u64, method: IntegralMethod, f: f64 -> Option<f64>) -> Result<IntegralReport, NumericError>
pub fn bloodfin.numerics.interpolate(xs: [f64], ys: [f64], x: f64, boundary: Boundary) -> Result<f64, NumericError>
pub fn bloodfin.numerics.solve(lo0: f64, hi0: f64, cfg: RootConfig, f: f64 -> Option<f64>, derivative: f64 -> Option<f64>) -> Result<RootReport, NumericError>
~~~

## pde.blood

~~~blood
pub struct bloodfin.pde.Config
pub enum bloodfin.pde.Exercise
pub enum bloodfin.pde.PDEError
pub struct bloodfin.pde.Report
pub enum bloodfin.pde.Scheme
pub fn bloodfin.pde.price(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,cfg:Config)->Result<Report,PDEError>
~~~

## portfolio.blood

~~~blood
pub struct bloodfin.portfolio.Config
pub enum bloodfin.portfolio.PortfolioError
pub struct bloodfin.portfolio.Solution
pub enum bloodfin.portfolio.SolveStatus
pub fn bloodfin.portfolio.efficient_frontier(cov:bloodfin.linalg.Matrix,mu:[f64],lo:[f64],hi:[f64],aversions:[f64],tol:f64,max_iterations:u64)->Result<Vec<Solution>,PortfolioError>
pub fn bloodfin.portfolio.optimize(cov:bloodfin.linalg.Matrix,mu:[f64],lo:[f64],hi:[f64],cfg:Config)->Result<Solution,PortfolioError>
pub fn bloodfin.portfolio.project(z:[f64],lo:[f64],hi:[f64])->Result<Vec<f64>,PortfolioError>
~~~

## pricing.blood

~~~blood
pub struct bloodfin.pricing.European
pub struct bloodfin.pricing.Greeks
pub enum bloodfin.pricing.Side
pub fn bloodfin.pricing.greeks(side: Side, p: European) -> Option<Greeks>
pub fn bloodfin.pricing.implied_volatility(side: Side, p: European, target: f64, max_vol: f64, price_tol: f64) -> Option<f64>
pub fn bloodfin.pricing.normal_cdf(x: f64) -> f64
pub fn bloodfin.pricing.normal_pdf(x: f64) -> f64
pub fn bloodfin.pricing.price(side: Side, p: European) -> Option<f64>
~~~

## probability.blood

~~~blood
pub struct bloodfin.probability.Bernoulli
pub struct bloodfin.probability.Exponential
pub struct bloodfin.probability.LogNormal
pub struct bloodfin.probability.Normal
pub enum bloodfin.probability.ProbabilityError
pub struct bloodfin.probability.Uniform
pub fn bloodfin.probability.bernoulli_cdf(b: Bernoulli, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.bernoulli_pmf(b: Bernoulli, x: u64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.bernoulli_quantile(b: Bernoulli, p: f64) -> Result<u64, ProbabilityError>
pub fn bloodfin.probability.exponential_cdf(e: Exponential, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.exponential_pdf(e: Exponential, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.exponential_quantile(e: Exponential, p: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.exponential_survival(e: Exponential, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.lognormal_cdf(l: LogNormal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.lognormal_pdf(l: LogNormal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.lognormal_quantile(l: LogNormal, p: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.lognormal_survival(l: LogNormal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.normal_cdf(n: Normal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.normal_pdf(n: Normal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.normal_quantile(n: Normal, p: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.normal_survival(n: Normal, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.uniform_cdf(u: Uniform, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.uniform_pdf(u: Uniform, x: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.uniform_quantile(u: Uniform, p: f64) -> Result<f64, ProbabilityError>
pub fn bloodfin.probability.uniform_survival(u: Uniform, x: f64) -> Result<f64, ProbabilityError>
~~~

## regimes.blood

~~~blood
pub struct bloodfin.regimes.Chain
pub fn bloodfin.regimes.Chain.new(n:u64,p:[f64],tol:f64)->Result<Chain,RegimeError>
pub fn bloodfin.regimes.Chain.propagate(c:Chain,initial:[f64],steps:u64)->Result<Vec<f64>,RegimeError>
pub fn bloodfin.regimes.Chain.simulate(c:Chain,start:u64,steps:u64,seed:u64)->Result<Vec<u64>,RegimeError>
pub fn bloodfin.regimes.Chain.states(c:Chain)->u64
pub fn bloodfin.regimes.Chain.stationary(c:Chain,initial:[f64],tol:f64,max_iter:u64)->Result<StationaryReport,RegimeError>
pub fn bloodfin.regimes.Chain.transition(c:Chain,i:u64,j:u64)->Option<f64>
pub struct bloodfin.regimes.FilterReport
pub enum bloodfin.regimes.RegimeError
pub struct bloodfin.regimes.StationaryReport
pub fn bloodfin.regimes.gaussian_filter(c:Chain,initial:[f64],means:[f64],sds:[f64],obs:[f64])->Result<FilterReport,RegimeError>
~~~

## regression.blood

~~~blood
pub struct bloodfin.regression.Fit
pub fn bloodfin.regression.Fit.coefficients(f: Fit) -> Vec<f64>
pub fn bloodfin.regression.Fit.fitted_values(f: Fit) -> Vec<f64>
pub fn bloodfin.regression.Fit.leverages(f: Fit) -> Vec<f64>
pub fn bloodfin.regression.Fit.metrics(f: Fit) -> FitMetrics
pub fn bloodfin.regression.Fit.predict(f: Fit, x: bloodfin.linalg.Matrix) -> Result<Vec<f64>, RegressionError>
pub fn bloodfin.regression.Fit.residual_values(f: Fit) -> Vec<f64>
pub fn bloodfin.regression.Fit.standard_errors(f: Fit) -> Option<Vec<f64>>
pub struct bloodfin.regression.FitMetrics
pub enum bloodfin.regression.RegressionError
pub fn bloodfin.regression.fit_ols(x: bloodfin.linalg.Matrix, y: [f64], intercept: bool, tol: f64) -> Result<Fit,RegressionError>
pub fn bloodfin.regression.fit_wls(x: bloodfin.linalg.Matrix, y: [f64], weights: [f64], intercept: bool, tol: f64) -> Result<Fit,RegressionError>
~~~

## replay.blood

~~~blood
pub enum bloodfin.replay.Action
pub struct bloodfin.replay.Event
pub enum bloodfin.replay.ReplayError
pub struct bloodfin.replay.Report
pub struct bloodfin.replay.Snapshot
pub struct bloodfin.replay.TimedFill
pub fn bloodfin.replay.run(events:[Event],capacity:u64)->Result<Report,ReplayError>
pub fn bloodfin.replay.snapshot(b:bloodfin.book.Book,time:u64,ordinal:u64)->Result<Snapshot,ReplayError>
~~~

## risk.blood

~~~blood
pub struct bloodfin.risk.DrawdownReport
pub struct bloodfin.risk.HistoricalRisk
pub enum bloodfin.risk.RiskError
pub fn bloodfin.risk.drawdown(equity:[f64])->Result<DrawdownReport,RiskError>
pub fn bloodfin.risk.from_returns(returns:[f64],confidence:f64)->Result<HistoricalRisk,RiskError>
pub fn bloodfin.risk.historical(losses:[f64],confidence:f64)->Result<HistoricalRisk,RiskError>
pub fn bloodfin.risk.weighted_historical(losses:[f64],weights:[f64],confidence:f64)->Result<HistoricalRisk,RiskError>
~~~

## robust.blood

~~~blood
pub struct bloodfin.robust.Config
pub struct bloodfin.robust.Report
pub enum bloodfin.robust.RobustError
pub enum bloodfin.robust.Status
pub struct bloodfin.robust.TailConfig
pub struct bloodfin.robust.TailReport
pub fn bloodfin.robust.mean_variance(cov:bloodfin.linalg.Matrix,mu:[f64],radius:[f64],prior:[f64],lo:[f64],hi:[f64],cfg:Config)->Result<Report,RobustError>
pub fn bloodfin.robust.tail_optimize(returns:bloodfin.linalg.Matrix,mu:[f64],prior:[f64],lo:[f64],hi:[f64],cfg:TailConfig)->Result<TailReport,RobustError>
pub fn bloodfin.robust.turnover_prox(z:[f64],prior:[f64],lo:[f64],hi:[f64],tau:f64)->Result<Vec<f64>,RobustError>
~~~

## stats.blood

~~~blood
pub struct bloodfin.stats.Moments
pub fn bloodfin.stats.annualized_volatility(returns: [f64], periods_per_year: f64) -> Option<f64>
pub fn bloodfin.stats.log_return(previous: f64, current: f64) -> Option<f64>
pub fn bloodfin.stats.moments(xs: [f64]) -> Option<Moments>
~~~

## stochastic.blood

~~~blood
pub struct bloodfin.stochastic.Brownian
pub fn bloodfin.stochastic.Brownian.step(p:Brownian,x:f64,dt:f64,z:f64)->Result<f64,ProcessError>
pub struct bloodfin.stochastic.GBM
pub fn bloodfin.stochastic.GBM.step(p:GBM,x:f64,dt:f64,z:f64)->Result<f64,ProcessError>
pub struct bloodfin.stochastic.OU
pub fn bloodfin.stochastic.OU.step(p:OU,x:f64,dt:f64,z:f64)->Result<f64,ProcessError>
pub enum bloodfin.stochastic.ProcessError
pub struct bloodfin.stochastic.Random
pub fn bloodfin.stochastic.Random.below(mut r:Random,bound:u64)->Option<u64>
pub fn bloodfin.stochastic.Random.next_u64(mut r:Random)->u64
pub fn bloodfin.stochastic.Random.normal(mut r:Random)->f64
pub fn bloodfin.stochastic.Random.seed(seed:u64)->Random
pub fn bloodfin.stochastic.Random.uniform_open(mut r:Random)->f64
pub fn bloodfin.stochastic.correlated_pair(z1:f64,z2:f64,rho:f64)->Result<(f64,f64),ProcessError>
pub fn bloodfin.stochastic.gbm_path(p:GBM,initial:f64,dt:f64,shocks:[f64])->Result<Vec<f64>,ProcessError>
~~~

## streaming.blood

~~~blood
pub struct bloodfin.stats.Covariance
pub struct bloodfin.stats.RunningCovariance
pub fn bloodfin.stats.RunningCovariance.merge(mut a: RunningCovariance, b: RunningCovariance) -> Result<u64, StatsError>
pub fn bloodfin.stats.RunningCovariance.new() -> RunningCovariance
pub fn bloodfin.stats.RunningCovariance.push(mut s: RunningCovariance, x: f64, y: f64) -> Result<u64, StatsError>
pub fn bloodfin.stats.RunningCovariance.summary(s: RunningCovariance) -> Result<Covariance, StatsError>
pub struct bloodfin.stats.RunningMoments
pub fn bloodfin.stats.RunningMoments.count(s: RunningMoments) -> u64
pub fn bloodfin.stats.RunningMoments.extrema(s: RunningMoments) -> Result<(f64, f64), StatsError>
pub fn bloodfin.stats.RunningMoments.merge(mut a: RunningMoments, b: RunningMoments) -> Result<u64, StatsError>
pub fn bloodfin.stats.RunningMoments.new() -> RunningMoments
pub fn bloodfin.stats.RunningMoments.push(mut s: RunningMoments, x: f64) -> Result<u64, StatsError>
pub fn bloodfin.stats.RunningMoments.summary(s: RunningMoments) -> Result<Moments, StatsError>
pub enum bloodfin.stats.StatsError
pub fn bloodfin.stats.covariance(xs: [f64], ys: [f64]) -> Result<Covariance, StatsError>
pub fn bloodfin.stats.quantile_in_place(mut xs: [f64], p: f64) -> Result<f64, StatsError>
pub fn bloodfin.stats.quantile_sorted(xs: [f64], p: f64) -> Result<f64, StatsError>
pub fn bloodfin.stats.running_moments(xs: [f64]) -> Result<RunningMoments, StatsError>
pub fn bloodfin.stats.weighted_mean(xs: [f64], weights: [f64]) -> Result<f64, StatsError>
~~~

## stress.blood

~~~blood
pub struct bloodfin.stress.FactorReport
pub struct bloodfin.stress.OptionShock
pub struct bloodfin.stress.OptionStress
pub struct bloodfin.stress.ScenarioReport
pub fn bloodfin.stress.ScenarioReport.tail(r:ScenarioReport,probabilities:[f64],confidence:f64)->Result<bloodfin.risk.HistoricalRisk,StressError>
pub enum bloodfin.stress.StressError
pub fn bloodfin.stress.factor_variance(delta:bloodfin.linalg.Matrix,quantities:[f64],cov:bloodfin.linalg.Matrix,tolerance:f64)->Result<FactorReport,StressError>
pub fn bloodfin.stress.option_stress(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,quantity:f64,shock:OptionShock)->Result<OptionStress,StressError>
pub fn bloodfin.stress.scenarios(delta:bloodfin.linalg.Matrix,gamma:bloodfin.linalg.Matrix,quantities:[f64],shocks:bloodfin.linalg.Matrix)->Result<ScenarioReport,StressError>
~~~

## timeseries.blood

~~~blood
pub enum bloodfin.timeseries.ReturnKind
pub struct bloodfin.timeseries.RollingWindow
pub fn bloodfin.timeseries.RollingWindow.capacity(w: RollingWindow) -> u64
pub fn bloodfin.timeseries.RollingWindow.len(w: RollingWindow) -> u64
pub fn bloodfin.timeseries.RollingWindow.new(cap: u64) -> Result<RollingWindow,SeriesError>
pub fn bloodfin.timeseries.RollingWindow.push(mut w: RollingWindow,x: f64) -> Result<WindowPoint,SeriesError>
pub fn bloodfin.timeseries.RollingWindow.summary(w: RollingWindow) -> Result<WindowPoint,SeriesError>
pub enum bloodfin.timeseries.SeriesError
pub struct bloodfin.timeseries.VolatilityPoint
pub struct bloodfin.timeseries.WindowPoint
pub fn bloodfin.timeseries.exponential_moving_average(xs:[f64],alpha:f64) -> Result<Vec<f64>,SeriesError>
pub fn bloodfin.timeseries.price_return(previous: f64,current: f64,kind: ReturnKind) -> Result<f64,SeriesError>
pub fn bloodfin.timeseries.returns(prices: [f64],kind: ReturnKind) -> Result<Vec<f64>,SeriesError>
pub fn bloodfin.timeseries.rolling_moments(xs: [f64],window: u64) -> Result<Vec<WindowPoint>,SeriesError>
pub fn bloodfin.timeseries.rolling_volatility(rs:[f64],window:u64,periods_per_year:f64) -> Result<Vec<VolatilityPoint>,SeriesError>
pub fn bloodfin.timeseries.validate_regular_grid(timestamps:[u64],count:u64,step:u64) -> Result<u64,SeriesError>
~~~

## trees.blood

~~~blood
pub enum bloodfin.derivatives.Exercise
pub struct bloodfin.derivatives.TreeConvergence
pub enum bloodfin.derivatives.TreeError
pub struct bloodfin.derivatives.TreeReport
pub fn bloodfin.derivatives.tree_convergence(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,exercise:Exercise,steps:u64)->Result<TreeConvergence,TreeError>
pub fn bloodfin.derivatives.tree_price(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,exercise:Exercise,steps:u64)->Result<TreeReport,TreeError>
~~~

## volatility.blood

~~~blood
pub struct bloodfin.volatility.Bumps
pub enum bloodfin.volatility.GreekError
pub enum bloodfin.volatility.GreekModel
pub struct bloodfin.volatility.Surface
pub fn bloodfin.volatility.Surface.at_strike(s:Surface,t:f64,strike:f64,forward:f64)->Result<f64,SurfaceError>
pub fn bloodfin.volatility.Surface.implied_vol(s:Surface,t:f64,k:f64)->Result<f64,SurfaceError>
pub fn bloodfin.volatility.Surface.new(times:[f64],log_moneyness:[f64],vols:[f64])->Result<Surface,SurfaceError>
pub fn bloodfin.volatility.Surface.shape(s:Surface)->(u64,u64)
pub fn bloodfin.volatility.Surface.total_variance(s:Surface,t:f64,k:f64)->Result<f64,SurfaceError>
pub enum bloodfin.volatility.SurfaceError
pub fn bloodfin.volatility.numerical_greeks(model:GreekModel,side:bloodfin.pricing.Side,p:bloodfin.pricing.European,h:Bumps)->Result<bloodfin.pricing.Greeks,GreekError>
~~~

## walkforward.blood

~~~blood
pub struct bloodfin.walkforward.Candidate
pub struct bloodfin.walkforward.Config
pub enum bloodfin.walkforward.EvaluationError
pub struct bloodfin.walkforward.Fold
pub struct bloodfin.walkforward.Metrics
pub struct bloodfin.walkforward.Report
pub fn bloodfin.walkforward.metrics(r:bloodfin.backtest.Report)->Result<Metrics,EvaluationError>
pub fn bloodfin.walkforward.run(bars:[bloodfin.marketdata.Bar],candidates:[Candidate],cfg:Config)->Result<Report,EvaluationError>
~~~

## workspaces.blood

~~~blood
pub struct bloodfin.workspaces.CurveView
pub struct bloodfin.workspaces.FrontierView
pub struct bloodfin.workspaces.PricingView
pub struct bloodfin.workspaces.RiskView
pub enum bloodfin.workspaces.WorkspaceError
pub fn bloodfin.workspaces.curve_view(c:bloodfin.curves.Curve,times:[f64])->Result<CurveView,WorkspaceError>
pub fn bloodfin.workspaces.frontier_view(cov:bloodfin.linalg.Matrix,mu:[f64],lo:[f64],hi:[f64],aversions:[f64],tol:f64,max_iterations:u64)->Result<FrontierView,WorkspaceError>
pub fn bloodfin.workspaces.pricing_view(side:bloodfin.pricing.Side,p:bloodfin.pricing.European,spots:[f64],observed_price:Option<f64>,max_vol:f64,tolerance:f64)->Result<PricingView,WorkspaceError>
pub fn bloodfin.workspaces.risk_view(losses:[f64],equity:[f64],confidence:f64)->Result<RiskView,WorkspaceError>
~~~


# Public type definitions

The following declarations are extracted from the original package source. Structs with private storage are intentionally listed as opaque; their methods form the public interface. Public structs and enum variants show field names and actual types. Namespace names identify the module of each declaration.

## bloodfin.numerics — adaptive.blood

~~~blood
pub enum SearchStatus { Converged, IterationLimit, Stalled }
pub struct MinConfig { pub x_tol:f64, pub max_iter:u64 }
pub struct MinReport {
    pub x:f64,pub value:f64,pub lo:f64,pub hi:f64,
    pub iterations:u64,pub evaluations:u64,pub status:SearchStatus,
}
pub struct AdaptiveConfig{
    pub abs_tol:f64,pub rel_tol:f64,pub max_evaluations:u64,pub max_depth:u64,
}
pub enum AdaptiveStatus{EstimatedConvergence,EvaluationLimit,DepthLimit,Stalled}
pub struct AdaptiveReport{
    pub value:f64,pub estimated_error:Option<f64>,pub evaluations:u64,
    pub accepted_panels:u64,pub unresolved_panels:u64,pub status:AdaptiveStatus,
}
~~~

## bloodfin.allocation — allocation.blood

~~~blood
pub enum AllocationError{InvalidShape,InvalidBudget,InvalidCovariance,InvalidConfig,NonFinite}
pub enum Status{Converged,IterationLimit}
pub struct Contributions{
    pub variance:f64,pub volatility:f64,pub marginal_volatility:Vec<f64>,pub variance_contributions:Vec<f64>,pub vol_contributions:Vec<f64>,pub fractions:Vec<f64>,
}
pub struct RiskBudgetReport{pub weights:Vec<f64>,pub contributions:Contributions,pub max_budget_error:f64,pub sweeps:u64,pub status:Status}
pub struct RiskBudgetConfig{pub tolerance:f64,pub max_sweeps:u64}
~~~

## bloodfin.backtest — backtest.blood

~~~blood
pub enum BacktestError{InvalidData,InvalidConfig,InvalidSignals,Overflow,InsufficientProceeds}
pub enum Side{Buy,Sell}
pub struct Config{pub initial_cash:u64,pub fee:u64,pub slippage_ticks:u64,pub participation_bps:u64}
pub struct Fill{pub timestamp:u64,pub signal_index:u64,pub side:Side,pub quantity:u64,pub price:u64,pub fee:u64}
pub struct Point{pub time:u64,pub cash:u64,pub position:u64,pub equity:u64}
pub struct Report{pub points:Vec<Point>,pub fills:Vec<Fill>,pub ending_cash:u64,pub ending_position:u64,pub total_fees:u64}
~~~

## bloodfin.fixedincome — bonds.blood

~~~blood
pub enum BondError{InvalidTerms,InvalidSettlement,InvalidYield,InvalidPrice,InvalidBracket,ScheduleFailure,NonFinite,NoFutureFlows,NonConvergence}
pub struct BondTerms{
    pub face:f64,
    pub annual_coupon:f64,
    pub issue:bloodfin.time.Date,
    pub maturity:bloodfin.time.Date,
    pub frequency:u64,
    pub day_count:bloodfin.time.DayCount,
    pub stub:bloodfin.time.StubPolicy,
    pub preserve_eom:bool,
    pub convention:bloodfin.time.BusinessConvention,
}
pub struct Cashflow{
    pub payment:bloodfin.time.Date,
    pub amount:f64,
}
pub struct BondMetrics{
    pub dirty:f64,
    pub clean:f64,
    pub accrued:f64,
    pub macaulay:f64,
    pub modified:f64,
    pub convexity:f64,
}
pub struct Bond { /* opaque private storage */ }
pub struct YieldReport{pub yield_value:f64,pub price_residual:f64,pub iterations:u64,pub evaluations:u64}
~~~

## bloodfin.book — book.blood

~~~blood
pub enum Side{Buy,Sell}
pub enum Kind{Limit,Market}
pub enum TimeInForce{GTC,IOC,FOK}
pub enum BookError{InvalidOrder,DuplicateId,UnknownOrder,InvalidAmend,Capacity,Overflow}
pub struct Request{pub id:u64,pub side:Side,pub kind:Kind,pub tif:TimeInForce,pub price:u64,pub quantity:u64}
pub struct Resting{pub id:u64,pub side:Side,pub price:u64,pub remaining:u64,pub sequence:u64}
pub struct Fill{pub maker:u64,pub taker:u64,pub price:u64,pub quantity:u64,pub sequence:u64}
pub struct Execution{pub fills:Vec<Fill>,pub filled:u64,pub resting:u64,pub cancelled:u64}
pub struct Level{pub price:u64,pub quantity:u64,pub orders:u64}
pub struct Book { /* opaque private storage */ }
~~~

## bloodfin.calibration — calibration.blood

~~~blood
pub enum CalibrationError{InvalidInput,InvalidQuote,InvalidConfig,NonFinite,SearchFailure}
pub struct Quote{pub side:bloodfin.pricing.Side,pub contract:bloodfin.pricing.European,pub market_price:f64,pub weight:f64}
pub struct Config{pub min_vol:f64,pub max_vol:f64,pub grid_intervals:u64,pub vol_tolerance:f64,pub max_iterations:u64,pub rmse_tolerance:f64}
pub struct Residual{pub market_price:f64,pub model_price:f64,pub error:f64,pub weight:f64}
pub struct Report{
    pub volatility:f64,pub rmse:f64,pub max_abs_error:f64,pub residuals:Vec<Residual>,
    pub search_status:bloodfin.numerics.SearchStatus,pub residual_met:bool,pub at_boundary:bool,pub evaluations:u64,
}
~~~

## bloodfin.charts — charts.blood

~~~blood
pub enum ChartError{InvalidData,NonFinite,InvalidViewport,Limit}
pub struct Sample{pub x:f64,pub y:f64}
pub struct Pixel{pub x:f64,pub y:f64}
pub struct Axis{pub low:f64,pub high:f64}
pub struct Frame{pub width:f64,pub height:f64,pub padding:f64}
pub struct Tick{pub value:f64,pub pixel:f64}
pub struct Plot{pub points:Vec<Pixel>,pub x_axis:Axis,pub y_axis:Axis,pub x_ticks:Vec<Tick>,pub y_ticks:Vec<Tick>}
~~~

## bloodfin.curves — curves.blood

~~~blood
pub enum CurveError{InvalidGrid,NonFinite,OutOfDomain,InvalidInstrument,InvalidCalibration,Unbracketed,NonConvergence}
pub enum Extrapolation{Reject,LogLinear}
pub struct Curve { /* opaque private storage */ }
pub enum ForwardConvention{Continuous,Simple}
pub struct CalibrationInstrument { /* opaque private storage */ }
pub struct BootstrapConfig{pub min_logdf:f64,pub max_logdf:f64,pub price_tol:f64}
pub struct CalibrationPoint{
    pub maturity:bloodfin.time.Date,pub discount:f64,pub price_residual:f64,pub iterations:u64,pub evaluations:u64,
}
pub struct BootstrapResult{pub curve:Curve,pub reports:Vec<CalibrationPoint>}
~~~

## bloodfin.time — dates.blood

~~~blood
pub enum DateError { InvalidDate, OutOfRange, InvalidCalendar, InvalidTenor, InvalidSchedule, Unadjustable, NonFinite }
pub struct Date { /* opaque private storage */ }
pub struct Calendar { /* opaque private storage */ }
pub enum BusinessConvention{Unadjusted,Following,ModifiedFollowing,Preceding,ModifiedPreceding}
pub enum DayCount{Act360,Act365Fixed,ActActISDA,ThirtyE360,ThirtyUS360}
pub enum StubPolicy{NoStub,ShortBack,ShortFront}
pub struct ScheduleConfig{
    pub tenor_months:u64,
    pub preserve_eom:bool,
    pub stub:StubPolicy,
    pub adjustment:BusinessConvention,
    pub day_count:DayCount,
}
pub struct CouponPeriod{
    pub start:Date,pub end:Date,pub payment:Date,pub accrual:f64,
}
~~~

## bloodfin.econometrics — econometrics.blood

~~~blood
pub enum EconError{InvalidInput,InvalidOrder,NonFinite,RegressionFailure,Limit}
pub struct ARMA{pub intercept:f64,pub ar:Vec<f64>,pub ma:Vec<f64>}
pub struct Evaluation{pub residuals:Vec<f64>,pub rss:f64,pub observations:u64,pub innovation_variance:f64,pub aic:Option<f64>,pub bic:Option<f64>}
pub struct FitReport{pub model:ARMA,pub evaluation:Evaluation,pub iterations:u64,pub converged:bool,pub final_step:f64}
pub struct FitConfig{pub tolerance:f64,pub max_iterations:u64,pub initial_step:f64}
pub struct Forecast{pub mean:Vec<f64>,pub standard_error:Vec<f64>}
~~~

## bloodfin.economics — economics.blood

~~~blood
pub enum BellmanError{InvalidShape,InvalidProbability,InvalidParameter,NoAction,NonFinite,Limit,LinearFailure}
pub struct MDP { /* opaque private storage */ }
pub struct Report{pub values:Vec<f64>,pub policy:Vec<u64>,pub residual:f64,pub value_error_bound:f64,pub iterations:u64,pub converged:bool}
pub struct HorizonReport{pub values:Vec<f64>,pub policies:Vec<u64>,pub states:u64,pub horizon:u64}
~~~

## bloodfin.linalg — factorizations.blood

~~~blood
pub struct LuFactor { /* opaque private storage */ }
pub struct CholeskyFactor { /* opaque private storage */ }
pub struct QrFactor { /* opaque private storage */ }
~~~

## bloodfin.inspector — inspector.blood

~~~blood
pub enum InspectError{Empty,OutOfRange,InvalidInput,Overflow}
pub enum Command{Next,Previous,First,Last,Seek(u64),Play,Pause,SetStride(u64),Tick}
pub struct Cursor{pub index:u64,pub length:u64,pub playing:bool,pub stride:u64}
pub struct BacktestView{pub point:bloodfin.backtest.Point,pub fills:Vec<bloodfin.backtest.Fill>,pub equity:Vec<bloodfin.charts.Sample>,pub drawdown:Vec<bloodfin.charts.Sample>}
pub struct BookView{pub snapshot:bloodfin.replay.Snapshot,pub fills:Vec<bloodfin.replay.TimedFill>,pub spread:Vec<bloodfin.charts.Sample>,pub imbalance:Vec<bloodfin.charts.Sample>,pub microprice:Vec<bloodfin.charts.Sample>}
~~~

## bloodfin.instruments — instruments.blood

~~~blood
pub enum InstrumentError{InvalidInput,InvalidSchedule,CurveFailure,NonFinite}
pub enum SwapDirection{PayFixed,ReceiveFixed}
pub struct SwapReport{pub pv:f64,pub fixed_pv:f64,pub floating_pv:f64,pub annuity:f64,pub par_rate:f64,pub fixed_dv01:f64}
pub struct SwapTerms{pub notional:f64,pub fixed_rate:f64,pub spread:f64,pub direction:SwapDirection}
pub enum Position{Long,Short}
pub struct ForwardReport{pub fair_delivery:f64,pub prepaid:f64,pub pv:f64}
pub struct FRAReport{pub forward_rate:f64,pub end_pv:f64,pub fixing_cash:f64}
pub struct FuturesReport{pub variation:f64,pub cumulative:f64,pub final_settlement:f64}
~~~

## bloodfin.jumps — jumps.blood

~~~blood
pub enum JumpError{InvalidContract,InvalidModel,InvalidConfig,InvalidPath,NonFinite,TermLimit}
pub struct Model{pub intensity:f64,pub log_mean:f64,pub log_sd:f64}
pub struct MixtureReport{pub price:f64,pub omitted_probability:f64,pub tail_value_bound:f64,pub terms:u64}
pub enum PathPayoff{European,AsianArithmetic,AsianGeometric,FixedLookback,FloatingLookback,UpAndOut,DownAndOut}
pub struct PathContract{pub option:bloodfin.pricing.European,pub side:bloodfin.pricing.Side,pub payoff:PathPayoff,pub barrier:f64}
pub struct Config{pub observations:u64,pub steps:u64,pub seed:u64}
pub struct Report{pub price:f64,pub standard_error:f64,pub ci_low:f64,pub ci_high:f64,pub observations:u64,pub mean_jumps:f64}
~~~

## bloodfin.ledger — ledger.blood

~~~blood
pub enum LedgerError{InvalidInput,InsufficientCash,InsufficientPosition,Overflow,InvalidMarks,Capacity}
pub enum Side{Buy,Sell}
pub struct Trade{pub instrument:u64,pub side:Side,pub quantity:u64,pub price:u64,pub fee:u64}
pub struct Lot{pub instrument:u64,pub quantity:u64,pub price:u64}
pub struct Mark{pub instrument:u64,pub price:u64}
pub struct Account{pub cash:u64,pub market_value:u64,pub equity:u64,pub cost_basis:u64,pub realized_gain:u64,pub realized_loss:u64,pub fees:u64}
pub struct Ledger { /* opaque private storage */ }
pub struct SweepFill{pub price:u64,pub quantity:u64}
pub struct Sweep{pub fills:Vec<SweepFill>,pub quantity:u64,pub remaining:u64,pub notional:u64,pub fee:u64}
~~~

## bloodfin.marketdata — marketdata.blood

~~~blood
pub enum DataError{InvalidRecord,InvalidOrder,InvalidFormat,Overflow,Limit,Checksum}
pub struct Bar{pub time:u64,pub instrument:u64,pub open:u64,pub high:u64,pub low:u64,pub close:u64,pub volume:u64}
pub struct Quote{pub time:u64,pub instrument:u64,pub bid:u64,pub ask:u64,pub bid_size:u64,pub ask_size:u64}
pub struct Trade{pub time:u64,pub instrument:u64,pub price:u64,pub size:u64}
~~~

## bloodfin.linalg — matrix.blood

~~~blood
pub enum LinearError { InvalidShape, SizeLimit, DimensionMismatch, Bounds, NonFinite, Empty, Singular, NotPositiveDefinite, RankDeficient, InvalidTolerance, NotSymmetric }
pub struct Matrix { /* opaque private storage */ }
pub enum ElementOp { Add, Subtract, Multiply }
~~~

## bloodfin.models — models.blood

~~~blood
pub enum ModelError{InvalidParameters,InvalidState,InvalidTime,InvalidShock,NonFinite}
pub struct Vasicek{pub speed:f64,pub level:f64,pub volatility:f64}
pub struct CIR{pub speed:f64,pub level:f64,pub volatility:f64}
pub struct Heston{pub rate:f64,pub dividend:f64,pub speed:f64,pub level:f64,pub vol_of_variance:f64,pub rho:f64}
pub struct HestonState{pub spot:f64,pub variance:f64}
pub struct CIRStep{pub variance:f64,pub clipped:bool}
pub struct HestonStep{pub state:HestonState,pub clipped:bool}
pub struct HestonReport{pub price:f64,pub standard_error:f64,pub paths:u64,pub steps:u64,pub clipped_steps:u64}
~~~

## bloodfin.montecarlo — montecarlo.blood

~~~blood
pub enum Payoff{European,ArithmeticAsian}
pub enum VarianceReduction{Plain,Antithetic,Control,AntitheticControl}
pub enum MonteError{InvalidContract,InvalidConfig,NonFinite,DegenerateControl}
pub struct Config{
    pub seed:u64,pub observations:u64,pub steps:u64,pub pilot:u64,pub method:VarianceReduction,
}
pub struct Report{
    pub price:f64,pub standard_error:f64,pub ci_low:f64,pub ci_high:f64,
    pub raw_price:f64,pub raw_standard_error:f64,pub beta:f64,pub observations:u64,pub simulated_paths:u64,pub pilot_paths:u64,
}
~~~

## bloodfin.numerics — numerics.blood

~~~blood
pub enum NumericError {
    InvalidInterval, InvalidTolerance, InvalidLimit, Unbracketed,
    UndefinedValue, NonFinite, InvalidPanels, InvalidGrid, OutOfDomain
}
pub enum RootMethod { Bisection, Secant, Newton }
pub enum RootStatus { Residual, Bracket, IterationLimit, Stalled }
pub struct RootConfig {
    pub x_tol: f64,
    pub f_tol: f64,
    pub max_iter: u64,
    pub method: RootMethod,
}
pub struct RootReport {
    pub root: f64,
    pub residual: f64,
    pub lo: f64,
    pub hi: f64,
    pub iterations: u64,
    pub evaluations: u64,
    pub derivative_evaluations: u64,
    pub status: RootStatus,
}
pub struct Sum { /* opaque private storage */ }
pub enum IntegralMethod { Trapezoid, Simpson }
pub struct IntegralReport {
    pub value: f64,
    pub evaluations: u64,
}
pub enum Boundary { Reject, Clamp, Linear }
~~~

## bloodfin.pde — pde.blood

~~~blood
pub enum Scheme{Implicit,CrankNicolson}
pub enum Exercise{European,American}
pub enum PDEError{InvalidInput,InvalidGrid,UnstableGrid,Singular,NonFinite,NonConvergence}
pub struct Config{pub spot_max:f64,pub space_steps:u64,pub time_steps:u64,pub scheme:Scheme,pub exercise:Exercise,pub sor_omega:f64,pub sor_tolerance:f64,pub sor_max_iterations:u64}
pub struct Report{pub value:f64,pub min_grid_value:f64,pub max_grid_value:f64,pub space_steps:u64,pub time_steps:u64,pub sor_iterations:u64,pub max_residual:f64}
~~~

## bloodfin.portfolio — portfolio.blood

~~~blood
pub enum PortfolioError{InvalidShape,InvalidConfig,Infeasible,InvalidCovariance,NonFinite}
pub enum SolveStatus{Converged,IterationLimit}
pub struct Config{pub risk_aversion:f64,pub tolerance:f64,pub max_iterations:u64}
pub struct Solution{
    pub weights:Vec<f64>,pub expected_return:f64,pub variance:f64,pub objective:f64,
    pub stationarity:f64,pub iterations:u64,pub status:SolveStatus,
}
~~~

## bloodfin.pricing — pricing.blood

~~~blood
pub enum Side { Call, Put }
pub struct European {
    pub spot: f64,
    pub strike: f64,
    pub years: f64,
    pub rate: f64,
    pub dividend: f64,
    pub volatility: f64,
}
pub struct Greeks {
    pub delta: f64,
    pub gamma: f64,
    pub vega: f64,
    pub theta: f64,
    pub rho: f64,
}
~~~

## bloodfin.probability — probability.blood

~~~blood
pub enum ProbabilityError { InvalidParameters, InvalidObservation, InvalidProbability, NonFinite, PrecisionLimit }
pub struct Normal { pub mean: f64, pub sd: f64 }
pub struct Exponential { pub rate: f64 }
pub struct LogNormal { pub log_mean: f64, pub log_sd: f64 }
pub struct Uniform { pub lo: f64, pub hi: f64 }
pub struct Bernoulli { pub success: f64 }
~~~

## bloodfin.regimes — regimes.blood

~~~blood
pub enum RegimeError{InvalidShape,InvalidProbability,InvalidParameter,NonFinite,Limit}
pub struct Chain { /* opaque private storage */ }
pub struct StationaryReport{pub distribution:Vec<f64>,pub residual:f64,pub iterations:u64,pub converged:bool}
pub struct FilterReport{pub filtered:bloodfin.linalg.Matrix,pub predicted:bloodfin.linalg.Matrix,pub smoothed:bloodfin.linalg.Matrix,pub log_likelihood:f64,pub last:Vec<f64>}
~~~

## bloodfin.regression — regression.blood

~~~blood
pub enum RegressionError { InvalidDesign, InvalidWeights, LengthMismatch, NonFinite, RankDeficient, NumericalFailure }
pub struct FitMetrics {
    pub observations: u64,
    pub positive_weight_count: u64,
    pub parameters: u64,
    pub residual_df: u64,
    pub weight_scale: f64,
    pub normalized_weight_sum: f64,
    pub rss: f64,
    pub tss: f64,
    pub rmse: f64,
    pub r_squared: Option<f64>,
    pub adjusted_r_squared: Option<f64>,
    pub residual_variance: Option<f64>,
}
pub struct Fit { /* opaque private storage */ }
~~~

## bloodfin.replay — replay.blood

~~~blood
pub enum Action{Submit(bloodfin.book.Request),Cancel(u64),Reduce(u64,u64)}
pub struct Event{pub timestamp:u64,pub action:Action}
pub enum ReplayError{InvalidOrder,Capacity,BookFailure,Overflow,NonFinite}
pub struct Snapshot{pub timestamp:u64,pub ordinal:u64,pub bid:Option<bloodfin.book.Level>,pub ask:Option<bloodfin.book.Level>,pub spread:Option<u64>,pub midpoint:Option<f64>,pub imbalance:Option<f64>,pub microprice:Option<f64>}
pub struct TimedFill{pub time:u64,pub ordinal:u64,pub fill:bloodfin.book.Fill}
pub struct Report{pub snapshots:Vec<Snapshot>,pub fills:Vec<TimedFill>,pub total_volume:u64,pub vwap:Option<f64>,pub live_orders:Vec<bloodfin.book.Resting>}
~~~

## bloodfin.risk — risk.blood

~~~blood
pub enum RiskError{Empty,InvalidConfidence,InvalidWeight,InvalidEquity,NonFinite,InvalidLength}
pub struct HistoricalRisk{pub confidence:f64,pub var:f64,pub expected_shortfall:f64,pub observations:u64,pub tail_weight:f64}
pub struct DrawdownReport{
    pub max_drawdown:f64,pub peak_index:u64,pub trough_index:u64,
    pub recovery_index:Option<u64>,pub longest_underwater:u64,pub current_drawdown:f64,
}
~~~

## bloodfin.robust — robust.blood

~~~blood
pub enum RobustError{InvalidInput,InvalidShape,InvalidCovariance,NonFinite,Infeasible}
pub enum Status{Converged,IterationLimit}
pub struct Config{pub risk_aversion:f64,pub turnover_penalty:f64,pub tolerance:f64,pub max_iterations:u64}
pub struct Report{pub weights:Vec<f64>,pub objective:f64,pub nominal_return:f64,pub worst_return:f64,pub variance:f64,pub turnover:f64,pub stationarity:f64,pub iterations:u64,pub status:Status}
pub struct TailConfig{pub confidence:f64,pub return_reward:f64,pub turnover_penalty:f64,pub initial_step:f64,pub tolerance:f64,pub max_iterations:u64}
pub struct TailReport{pub weights:Vec<f64>,pub expected_shortfall:f64,pub expected_return:f64,pub turnover:f64,pub objective:f64,pub lower_bound:f64,pub gap:f64,pub iterations:u64,pub status:Status}
~~~

## bloodfin.stats — stats.blood

~~~blood
pub struct Moments {
    pub count: u64,
    pub mean: f64,
    pub population_variance: f64,
    pub sample_variance: Option<f64>,
}
~~~

## bloodfin.stochastic — stochastic.blood

~~~blood
pub enum ProcessError{InvalidParameters,InvalidShock,InvalidGrid,NonFinite}
pub struct Random { /* opaque private storage */ }
pub struct Brownian{pub drift:f64,pub diffusion:f64}
pub struct GBM{pub drift:f64,pub volatility:f64}
pub struct OU{pub speed:f64,pub mean:f64,pub diffusion:f64}
~~~

## bloodfin.stats — streaming.blood

~~~blood
pub enum StatsError { Empty, NonFinite, CountLimit, LengthMismatch, InvalidWeight, InvalidProbability, Unsorted, Degenerate }
pub struct RunningMoments { /* opaque private storage */ }
pub struct RunningCovariance { /* opaque private storage */ }
pub struct Covariance {
    pub count: u64,
    pub mean_x: f64,
    pub mean_y: f64,
    pub population_covariance: f64,
    pub sample_covariance: Option<f64>,
    pub correlation: Option<f64>,
}
~~~

## bloodfin.stress — stress.blood

~~~blood
pub enum StressError{InvalidShape,InvalidInput,NonFinite,PricingFailure,RiskFailure}
pub struct ScenarioReport{
    pub scenario_pnl:Vec<f64>,pub instrument_pnl:bloodfin.linalg.Matrix,
    pub worst_index:u64,pub worst_pnl:f64,pub best_index:u64,pub best_pnl:f64,
}
pub struct FactorReport{pub exposures:Vec<f64>,pub marginal_variance:Vec<f64>,pub variance_contributions:Vec<f64>,pub variance:f64}
pub struct OptionShock{pub spot:f64,pub volatility:f64,pub rate:f64,pub dividend:f64,pub years:f64}
pub struct OptionStress{pub baseline:f64,pub shocked:f64,pub pnl:f64,pub delta_gamma_pnl:Option<f64>}
~~~

## bloodfin.timeseries — timeseries.blood

~~~blood
pub enum SeriesError { InvalidWindow, InsufficientData, NonFinite, NonPositivePrice, InvalidAnnualization, InvalidAlpha, LengthMismatch, IrregularGrid }
pub enum ReturnKind { Simple, Log }
pub struct WindowPoint {
    pub end_index: u64,
    pub count: u64,
    pub mean: f64,
    pub population_variance: f64,
    pub sample_variance: Option<f64>,
}
pub struct VolatilityPoint { pub end_index: u64, pub annualized: f64 }
pub struct RollingWindow { /* opaque private storage */ }
~~~

## bloodfin.derivatives — trees.blood

~~~blood
pub enum Exercise{European,American}
pub enum TreeError{InvalidContract,InvalidSteps,InvalidProbability,NonFinite}
pub struct TreeReport{
    pub value:f64,pub steps:u64,pub probability:Option<f64>,pub early_exercise_nodes:u64,
}
pub struct TreeConvergence{
    pub coarse:TreeReport,pub fine:TreeReport,pub absolute_difference:f64,
}
~~~

## bloodfin.volatility — volatility.blood

~~~blood
pub enum SurfaceError{InvalidGrid,InvalidVolatility,CalendarViolation,OutOfDomain,NonFinite}
pub struct Surface { /* opaque private storage */ }
pub enum GreekModel{Analytic,EuropeanTree(u64),AmericanTree(u64)}
pub enum GreekError{InvalidBump,PricingFailure,NonFinite}
pub struct Bumps{pub spot:f64,pub years:f64,pub rate:f64,pub volatility:f64}
~~~

## bloodfin.walkforward — walkforward.blood

~~~blood
pub enum EvaluationError{InvalidConfig,InvalidData,InsufficientHistory,BacktestFailure,NonFinite}
pub struct Candidate{pub fast:u64,pub slow:u64,pub quantity:u64}
pub struct Config{pub train:u64,pub test_size:u64,pub expanding:bool,pub max_folds:u64,pub execution:bloodfin.backtest.Config}
pub struct Metrics{pub total_return:f64,pub max_drawdown:f64,pub mean_return:f64,pub return_sd:f64,pub sharpe_unannualized:Option<f64>,pub trades:u64}
pub struct Fold{pub train_start:u64,pub test_start:u64,pub test_end:u64,pub selected:u64,pub training_return:f64,pub testing:Metrics}
pub struct Report{pub folds:Vec<Fold>,pub compounded_independent_return:f64,pub positive_folds:u64,pub evaluated_bars:u64}
~~~

## bloodfin.workspaces — workspaces.blood

~~~blood
pub enum WorkspaceError{InvalidGrid,InvalidInput,ModelFailure,Limit}
pub struct PricingView{pub base_price:f64,pub greeks:Option<bloodfin.pricing.Greeks>,pub implied_vol:Option<f64>,pub prices:Vec<bloodfin.charts.Sample>,pub deltas:Vec<bloodfin.charts.Sample>}
pub struct CurveView{pub discounts:Vec<bloodfin.charts.Sample>,pub zero_rates:Vec<bloodfin.charts.Sample>}
pub struct FrontierView{pub solutions:Vec<bloodfin.portfolio.Solution>,pub risk_return:Vec<bloodfin.charts.Sample>}
pub struct RiskView{pub tail:bloodfin.risk.HistoricalRisk,pub drawdown:bloodfin.risk.DrawdownReport,pub equity:Vec<bloodfin.charts.Sample>,pub underwater:Vec<bloodfin.charts.Sample>}
~~~

