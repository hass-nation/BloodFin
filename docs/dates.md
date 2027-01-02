# Financial dates, conventions and schedules - v0.10.0 development draft

Proleptic Gregorian dates over years 1..9999 with private validated year/month/day. Zero-based ordinal is 365(y-1)+floor((y-1)/4)-floor((y-1)/100)+floor((y-1)/400) plus preceding month lengths and day-1. Gregorian leap rule: divisible by 4 except centuries not divisible by 400. Ordinal conversion binary-searches year and subtracts month lengths. Weekday uses ordinal mod 7 with Monday=0. Checked signed day/month offsets prevent integer overflow. Month shifts are anchored to original day, clamp when missing, optionally preserve end-of-month.

Calendars use Saturday/Sunday weekends and explicit sorted unique holiday dates supplied by the caller; binary search membership. No market closure data or geographic coverage implied. Following, preceding, modified following/preceding (fallback opposite direction if original direction crosses original calendar month or date boundary), and unadjusted. Search bounded by representable date range.

Day-count contracts:
- ACT/360 and ACT/365F: actual signed calendar day differences divided by 360 and 365.
- ACT/ACT ISDA-style year splitting: count actual days in each calendar year and divide by days in that year; full intervening years count as 1. Date interval is start-inclusive, end-exclusive.
- 30E/360: clamp each day number at 30; 360*year difference + 30*month difference + adjusted day difference.
- 30US/360: explicit end-February variant: if start is last day of February set d1=30, if both dates are last day of February set d2=30, convert start day 31 to 30 and end day 31 to 30 when adjusted start day >=30. Other market variants are not asserted. Reverse interval defined as negative of ordered calculation.

Schedules have positive month tenor 1..1200, cap 12,000 periods, and NoStub, ShortBack (forward from start), ShortFront (back from maturity). All regular boundaries independently anchor to original start/maturity, preventing successive February clamp drift. NoStub rejects incomplete final period. Return ascending periods with unadjusted start/end, adjusted payment date and accrual using chosen unadjusted day-count convention. Reject duplicate or unordered adjusted payment dates; calendar conventions may place payment before accrual end. No implicit fixing lag, ex-coupon rules, long stub, settlement lag, exchange holiday data or timezone assumption. Bond cashflow amounts come in next milestone.

Validation: Gregorian 1900/2000 leap rules, ordinal 1970-01-01=719162 and upper bound, sampled roundtrips across a 400-year cycle, day/month overflow, leap-boundary ACT/ACT, February 30/360 variants, weekend/holiday and modified adjustments, anchored end-of-month, front/back stub and separate accrual/payment dates. Twelve dedicated tests. Two benchmark workloads for ordinal conversion and ten-year coupon schedule. Native timings pending SDK.

References for conventions: original Gregorian calendar arithmetic and explicit rules documented above; consult instrument term sheets and relevant market documentation before selecting day-count or calendar conventions. No third-party implementation copied.
