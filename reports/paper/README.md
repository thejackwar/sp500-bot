# Paper trading report

Updated 2026-12-16 04:30 New York time by `paper_report.py` (rebuilt from Alpaca every weekday after the close).
Files: `<account>_trades.csv` (closed trades), `<account>_open.csv` (open positions), `<account>_equity.csv` (account value per day vs SPY).

## Breakout bot (stocks + crypto)

| | |
|---|---|
| Account value | $100,836.27 (+0.0% today) |
| Since 12 Oct 2026 | +0.8% (SPY -11.5%) |
| Worst drop from a high | -2.5% |
| Closed trades | 29, win 66%, avg +0.21R, profit factor 1.23, $+844.92 |
| Open positions | 0 ($+0.00 not yet realised, 0% invested) |

**Closed trades by what opened them**

| Opened by | Trades | Win | Avg R | P/L |
|---|---|---|---|---|
| breakout (15-min) | 8 | 50% | -0.11 | $-1,875.06 |
| breakout (daily) | 8 | 62% | +0.25 | $+1,947.25 |
| unknown | 13 | 77% | +0.42 | $+772.73 |

**Last closed trades**

| Symbol | Opened by | In | Out | Entry | Exit | P/L | R |
|---|---|---|---|---|---|---|---|
| ADBE | breakout (daily) | 2026-10-16 | 2026-10-23 | 254.73 | 268.79 | $+857.57 (+5.5%) | +0.89 |
| WFC | breakout (15-min) | 2026-10-16 | 2026-10-23 | 84.43 | 81.78 | $-526.63 (-3.1%) | -0.64 |
| COP | breakout (15-min) | 2026-10-16 | 2026-10-23 | 143.67 | 147.70 | $+563.98 (+2.8%) | +0.66 |
| CRM | breakout (daily) | 2026-10-16 | 2026-10-23 | 250.13 | 248.30 | $-111.41 (-0.7%) | -0.12 |
| XOM | breakout (daily) | 2026-10-20 | 2026-10-23 | 179.82 | 179.34 | $-40.94 (-0.3%) | -0.07 |
| RTX | breakout (daily) | 2026-10-20 | 2026-10-23 | 195.52 | 192.15 | $-47.18 (-1.7%) | -0.40 |
| LIN | breakout (15-min) | 2026-10-16 | 2026-10-23 | 499.74 | 510.94 | $+11.20 (+2.2%) | +0.71 |
| NOW | breakout (daily) | 2026-10-15 | 2026-10-23 | 148.66 | 157.55 | $+755.65 (+6.0%) | +0.75 |
| SBUX | breakout (daily) | 2026-10-20 | 2026-10-23 | 100.00 | 101.66 | $+1.66 (+1.7%) | +0.34 |
| DIS | breakout (15-min) | 2026-10-16 | 2026-10-23 | 112.10 | 111.24 | $-2.58 (-0.8%) | -0.21 |

## Pattern trader (selected chart patterns)

| | |
|---|---|
| Account value | $92,001.30 (+0.3% today) |
| Since 15 Oct 2026 | -8.0% (SPY -10.8%) |
| Worst drop from a high | -10.6% |
| Closed trades | 61, win 33%, avg -0.09R, profit factor 0.56, $-7,594.08 |
| Open positions | 7 ($-647.05 not yet realised, 58% invested) |

**Open positions**

| Symbol | Opened by | Since | Entry | Now | Stop | P/L | R |
|---|---|---|---|---|---|---|---|
| CMCSA | deck Harami up | 2026-11-05 | 25.08 | 25.83 | 23.10 | $+275.34 (+3.0%) | +0.38 |
| LLY | deck Gap up up | 2026-11-10 | 1412.90 | 1349.02 | 1333.22 | $-319.41 (-4.5%) | -0.80 |
| MCD | deck Triple bottom up | 2026-12-15 | 288.39 | 282.00 | 282.62 | $-204.44 (-2.2%) | -1.11 |
| PANW | deck Gap up up | 2026-12-04 | 470.70 | 451.41 | 386.45 | $-289.35 (-4.1%) | -0.23 |
| RTX | deck Symmetrical triangle up | 2026-12-01 | 199.52 | 198.50 | 196.25 | $-64.44 (-0.5%) | -0.31 |
| TSLA | deck Harami up | 2026-11-10 | 374.80 | 373.00 | 338.15 | $-41.40 (-0.5%) | -0.05 |
| UPS | deck Harami up | 2026-11-25 | 110.52 | 107.17 | 105.67 | $-3.35 (-3.0%) | -0.69 |

**Closed trades by what opened them**

| Opened by | Trades | Win | Avg R | P/L |
|---|---|---|---|---|
| ABCD | 1 | 100% |  | $+273.08 |
| Falling wedge | 1 | 100% | +0.37 | $+346.21 |
| Triple bottom | 1 | 100% | +0.72 | $+679.68 |
| deck Ascending triangle up | 2 | 0% | -1.04 | $-1,639.82 |
| deck Bull flag up | 4 | 25% | -0.26 | $-26.31 |
| deck Bull pennant up | 3 | 33% | -0.32 | $-608.11 |
| deck Bullish engulfing up | 2 | 50% | -0.02 | $-43.92 |
| deck Descending triangle up | 4 | 25% | -1.04 | $+65.05 |
| deck Falling wedge up | 1 | 0% | -1.01 | $-293.88 |
| deck Gap down down | 1 | 100% |  | $+1,135.72 |
| deck Gap up up | 12 | 25% | -0.56 | $-3,391.46 |
| deck Harami up | 6 | 33% | -0.40 | $-2,371.00 |
| deck Inverse head shoulders up | 1 | 0% | -1.03 | $-175.42 |
| deck Piercing line up | 1 | 0% | -0.27 | $-17.29 |
| deck Rectangle up | 1 | 100% | +1.65 | $+1,395.05 |
| deck Rising wedge up | 2 | 0% | -0.51 | $-22.78 |
| deck Symmetrical triangle down | 2 | 100% |  | $+1,899.28 |
| deck Symmetrical triangle up | 10 | 20% | +1.41 | $-2,833.48 |
| deck Triple bottom up | 6 | 33% | -0.36 | $-1,964.68 |

**Last closed trades**

| Symbol | Opened by | In | Out | Entry | Exit | P/L | R |
|---|---|---|---|---|---|---|---|
| GM | deck Symmetrical triangle up | 2026-12-14 | 2026-12-15 | 84.14 | 81.00 | $-345.34 (-3.7%) | -1.01 |
| ACN | deck Symmetrical triangle up | 2026-12-04 | 2026-12-15 | 256.38 | 237.99 | $-1,434.48 (-7.2%) | -0.66 |
| BKNG | deck Descending triangle up | 2026-12-14 | 2026-12-14 | 155.71 | 152.71 | $-180.49 (-1.9%) | -1.06 |
| WMT | deck Gap up up | 2026-11-10 | 2026-12-14 | 126.04 | 124.96 | $-166.85 (-0.9%) | -0.36 |
| COST | deck Gap up up | 2026-11-05 | 2026-12-14 | 1066.76 | 1072.73 | $+113.49 (+0.6%) | +0.11 |
| MDLZ | deck Gap up up | 2026-11-10 | 2026-12-11 | 66.34 | 65.35 | $-293.06 (-1.5%) | -0.60 |
| AAPL | deck Gap up up | 2026-11-12 | 2026-12-11 | 357.03 | 344.46 | $-113.11 (-3.5%) | -0.66 |
| BRK.B | deck Gap up up | 2026-11-11 | 2026-12-10 | 578.73 | 570.56 | $-269.70 (-1.4%) | -0.43 |
| DHR | deck Descending triangle up | 2026-12-07 | 2026-12-10 | 231.54 | 226.91 | $-50.95 (-2.0%) | -1.04 |
| ABT | deck Symmetrical triangle up | 2026-12-08 | 2026-12-10 | 106.74 | 104.00 | $-8.22 (-2.6%) | -1.12 |
