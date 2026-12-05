# Paper trading report

Updated 2026-12-04 21:55 New York time by `paper_report.py` (rebuilt from Alpaca every weekday after the close).
Files: `<account>_trades.csv` (closed trades), `<account>_open.csv` (open positions), `<account>_equity.csv` (account value per day vs SPY).

## Breakout bot (stocks + crypto)

| | |
|---|---|
| Account value | $100,836.27 (+0.0% today) |
| Since 12 Oct 2026 | +0.8% (SPY -6.4%) |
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
| Account value | $96,909.24 (-0.2% today) |
| Since 15 Oct 2026 | -3.1% (SPY -5.7%) |
| Worst drop from a high | -5.9% |
| Closed trades | 49, win 39%, avg +0.08R, profit factor 0.67, $-4,770.28 |
| Open positions | 13 ($+1,219.90 not yet realised, 97% invested) |

**Open positions**

| Symbol | Opened by | Since | Entry | Now | Stop | P/L | R |
|---|---|---|---|---|---|---|---|
| AAPL | deck Gap up up | 2026-11-12 | 357.07 | 344.86 | 338.04 | $-36.62 (-3.4%) | -0.64 |
| ACN | deck Symmetrical triangle up | 2026-12-04 | 256.38 | 255.88 | 228.38 | $-25.50 (-0.2%) | -0.02 |
| BRK.B | deck Gap up up | 2026-11-11 | 578.64 | 583.06 | 559.61 | $+61.94 (+0.8%) | +0.23 |
| CMCSA | deck Harami up | 2026-11-05 | 25.06 | 24.46 | 23.10 | $-218.66 (-2.4%) | -0.30 |
| COST | deck Gap up up | 2026-11-05 | 1067.22 | 1107.55 | 1014.34 | $+282.30 (+3.8%) | +0.76 |
| GILD | deck Triple bottom up | 2026-11-25 | 177.81 | 175.77 | 170.16 | $-14.24 (-1.1%) | -0.27 |
| LLY | deck Gap up up | 2026-11-10 | 1412.69 | 1424.39 | 1333.22 | $+58.53 (+0.8%) | +0.15 |
| MDLZ | deck Gap up up | 2026-11-10 | 66.35 | 66.20 | 64.69 | $-19.15 (-0.2%) | -0.09 |
| PANW | deck Gap up up | 2026-12-04 | 470.70 | 465.94 | 386.45 | $-71.40 (-1.0%) | -0.06 |
| RTX | deck Symmetrical triangle up | 2026-12-01 | 199.48 | 206.26 | 196.25 | $+427.37 (+3.4%) | +2.10 |
| TSLA | deck Harami up | 2026-11-10 | 374.80 | 405.32 | 338.15 | $+701.96 (+8.1%) | +0.83 |
| UPS | deck Harami up | 2026-11-25 | 110.64 | 118.72 | 105.67 | $+8.09 (+7.3%) | +1.63 |
| WMT | deck Gap up up | 2026-11-10 | 126.04 | 127.00 | 123.03 | $+65.28 (+0.8%) | +0.32 |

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
| deck Descending triangle up | 1 | 100% |  | $+301.44 |
| deck Falling wedge up | 1 | 0% | -1.01 | $-293.88 |
| deck Gap down down | 1 | 100% |  | $+1,135.72 |
| deck Gap up up | 7 | 29% | -0.68 | $-2,662.23 |
| deck Harami up | 6 | 33% | -0.40 | $-2,371.00 |
| deck Inverse head shoulders up | 1 | 0% | -1.03 | $-175.42 |
| deck Piercing line up | 1 | 0% | -0.27 | $-17.29 |
| deck Rectangle up | 1 | 100% | +1.65 | $+1,395.05 |
| deck Rising wedge up | 2 | 0% | -0.51 | $-22.78 |
| deck Symmetrical triangle down | 2 | 100% |  | $+1,899.28 |
| deck Symmetrical triangle up | 7 | 29% | +2.41 | $-1,045.44 |
| deck Triple bottom up | 5 | 40% | -0.29 | $-1,894.54 |

**Last closed trades**

| Symbol | Opened by | In | Out | Entry | Exit | P/L | R |
|---|---|---|---|---|---|---|---|
| GM | deck Harami up | 2026-11-27 | 2026-12-04 | 85.51 | 84.09 | $-1.42 (-1.7%) | -0.20 |
| MO | deck Gap up up | 2026-11-12 | 2026-11-19 | 78.34 | 74.60 | $-14.94 (-4.8%) | -1.06 |
| MCD | deck Gap up up | 2026-11-10 | 2026-11-19 | 282.55 | 268.90 | $-928.49 (-4.8%) | -1.02 |
| KO | deck Rising wedge up | 2026-11-16 | 2026-11-18 | 100.36 | 97.59 | $-11.08 (-2.8%) | -1.01 |
| LOW | deck Gap up up | 2026-11-10 | 2026-11-17 | 231.10 | 220.29 | $-907.60 (-4.7%) | -1.00 |
| TMO | deck Ascending triangle up | 2026-11-10 | 2026-11-17 | 716.03 | 686.37 | $-800.85 (-4.1%) | -1.05 |
| BMY | deck Ascending triangle up | 2026-11-05 | 2026-11-06 | 64.46 | 61.83 | $-838.97 (-4.1%) | -1.03 |
| MO | deck Gap up up | 2026-11-05 | 2026-11-06 | 78.09 | 75.11 | $-783.07 (-3.8%) | -1.26 |
| MDLZ | deck Gap up up | 2026-11-05 | 2026-11-06 | 67.96 | 64.90 | $-927.18 (-4.5%) | -1.04 |
| GM | deck Triple bottom up | 2026-11-05 | 2026-11-05 | 93.19 | 88.71 | $-985.60 (-4.8%) | -1.00 |
