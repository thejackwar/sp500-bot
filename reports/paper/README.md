# Paper trading report

Updated 2026-12-29 20:53 New York time by `paper_report.py` (rebuilt from Alpaca every weekday after the close).
Files: `<account>_trades.csv` (closed trades), `<account>_open.csv` (open positions), `<account>_equity.csv` (account value per day vs SPY).

## Breakout bot (stocks + crypto)

| | |
|---|---|
| Account value | $100,836.27 (+0.0% today) |
| Since 12 Oct 2026 | +0.8% (SPY -5.1%) |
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
| Account value | $95,414.51 (+0.0% today) |
| Since 15 Oct 2026 | -4.6% (SPY -4.3%) |
| Worst drop from a high | -7.3% |
| Closed trades | 65, win 32%, avg -0.14R, profit factor 0.53, $-8,761.36 |
| Open positions | 20 ($+3,552.16 not yet realised, 200% invested) |

**Open positions**

| Symbol | Opened by | Since | Entry | Now | Stop | P/L | R |
|---|---|---|---|---|---|---|---|
| ABBV | deck Descending triangle up | 2026-12-28 | 294.48 | 295.25 | 288.81 | $+49.96 (+0.3%) | +0.14 |
| AMT | deck Triple bottom up | 2026-12-21 | 197.99 | 200.89 | 196.12 | $+136.30 (+1.5%) | +1.55 |
| ANET | deck Rectangle up | 2026-12-18 | 219.85 | 232.14 | 206.22 | $+516.06 (+5.6%) | +0.90 |
| BRK.B | deck Piercing line up | 2026-12-18 | 568.38 | 590.54 | 549.59 | $+354.56 (+3.9%) | +1.18 |
| CMCSA | deck Harami up | 2026-11-05 | 25.08 | 27.57 | 23.10 | $+913.92 (+9.9%) | +1.26 |
| DHR | deck Triple bottom up | 2026-12-22 | 240.58 | 239.68 | 233.14 | $-33.26 (-0.4%) | -0.12 |
| GD | deck Inverse head shoulders up | 2026-12-28 | 383.77 | 380.47 | 376.71 | $-161.70 (-0.9%) | -0.47 |
| GEV | deck Symmetrical triangle up | 2026-12-28 | 809.12 | 807.73 | 802.28 | $-32.08 (-0.2%) | -0.20 |
| GM | deck Triple bottom up | 2026-12-22 | 91.51 | 90.81 | 85.74 | $-4.21 (-0.8%) | -0.12 |
| LMT | deck Symmetrical triangle up | 2026-12-24 | 620.59 | 627.32 | 615.51 | $+201.98 (+1.1%) | +1.33 |
| MA | deck Triple bottom up | 2026-12-28 | 684.84 | 683.76 | 672.60 | $-2.16 (-0.2%) | -0.09 |
| PANW | deck Gap up up | 2026-12-04 | 470.70 | 511.50 | 386.45 | $+612.00 (+8.7%) | +0.48 |
| PEP | deck Falling wedge up | 2026-12-24 | 140.17 | 142.06 | 138.66 | $+254.79 (+1.4%) | +1.25 |
| SBUX | deck Bullish engulfing up | 2026-12-21 | 104.59 | 107.90 | 100.11 | $+294.68 (+3.2%) | +0.74 |
| SCHW | deck Triple bottom up | 2026-12-28 | 95.34 | 94.92 | 94.76 | $-1.26 (-0.4%) | -0.72 |
| T | deck Triple bottom up | 2026-12-21 | 23.65 | 24.40 | 22.68 | $+298.31 (+3.2%) | +0.77 |
| TMUS | deck Bullish engulfing up | 2026-12-21 | 167.23 | 171.72 | 152.37 | $+49.41 (+2.7%) | +0.30 |
| TSLA | deck Harami up | 2026-11-10 | 374.80 | 385.50 | 338.15 | $+246.10 (+2.9%) | +0.29 |
| TXN | deck Inverse head shoulders up | 2026-12-21 | 297.73 | 293.00 | 281.38 | $-146.58 (-1.6%) | -0.29 |
| UPS | deck Harami up | 2026-11-25 | 110.52 | 115.86 | 105.67 | $+5.34 (+4.8%) | +1.10 |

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
| deck Gap up up | 13 | 23% | -0.57 | $-4,097.45 |
| deck Harami up | 6 | 33% | -0.40 | $-2,371.00 |
| deck Inverse head shoulders up | 2 | 0% | -1.02 | $-308.75 |
| deck Piercing line up | 1 | 0% | -0.27 | $-17.29 |
| deck Rectangle up | 1 | 100% | +1.65 | $+1,395.05 |
| deck Rising wedge up | 2 | 0% | -0.51 | $-22.78 |
| deck Symmetrical triangle down | 2 | 100% |  | $+1,899.28 |
| deck Symmetrical triangle up | 11 | 27% | +1.28 | $-2,827.40 |
| deck Triple bottom up | 7 | 29% | -0.57 | $-2,298.72 |

**Last closed trades**

| Symbol | Opened by | In | Out | Entry | Exit | P/L | R |
|---|---|---|---|---|---|---|---|
| PEP | deck Inverse head shoulders up | 2026-12-21 | 2026-12-21 | 138.62 | 136.63 | $-133.33 (-1.4%) | -1.00 |
| RTX | deck Symmetrical triangle up | 2026-12-01 | 2026-12-16 | 199.48 | 199.54 | $+6.08 (+0.0%) | +0.02 |
| LLY | deck Gap up up | 2026-11-10 | 2026-12-16 | 1412.55 | 1358.24 | $-705.99 (-3.8%) | -0.68 |
| MCD | deck Triple bottom up | 2026-12-15 | 2026-12-16 | 288.39 | 277.95 | $-334.04 (-3.6%) | -1.81 |
| GM | deck Symmetrical triangle up | 2026-12-14 | 2026-12-15 | 84.14 | 81.00 | $-345.34 (-3.7%) | -1.01 |
| ACN | deck Symmetrical triangle up | 2026-12-04 | 2026-12-15 | 256.38 | 237.99 | $-1,434.48 (-7.2%) | -0.66 |
| BKNG | deck Descending triangle up | 2026-12-14 | 2026-12-14 | 155.71 | 152.71 | $-180.49 (-1.9%) | -1.06 |
| WMT | deck Gap up up | 2026-11-10 | 2026-12-14 | 126.04 | 124.96 | $-166.85 (-0.9%) | -0.36 |
| COST | deck Gap up up | 2026-11-05 | 2026-12-14 | 1066.76 | 1072.73 | $+113.49 (+0.6%) | +0.11 |
| MDLZ | deck Gap up up | 2026-11-10 | 2026-12-11 | 66.34 | 65.35 | $-293.06 (-1.5%) | -0.60 |
