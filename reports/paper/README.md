# Paper trading report

Updated 2027-01-01 20:59 New York time by `paper_report.py` (rebuilt from Alpaca every weekday after the close).
Files: `<account>_trades.csv` (closed trades), `<account>_open.csv` (open positions), `<account>_equity.csv` (account value per day vs SPY).

## Breakout bot (stocks + crypto)

| | |
|---|---|
| Account value | $100,836.27 (+0.0% today) |
| Since 12 Oct 2026 | +0.8% (SPY -6.7%) |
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
| Account value | $93,828.74 (+0.0% today) |
| Since 15 Oct 2026 | -6.2% (SPY -6.0%) |
| Worst drop from a high | -8.8% |
| Closed trades | 72, win 31%, avg -0.19R, profit factor 0.51, $-9,634.16 |
| Open positions | 14 ($+1,334.22 not yet realised, 78% invested) |

**Open positions**

| Symbol | Opened by | Since | Entry | Now | Stop | P/L | R |
|---|---|---|---|---|---|---|---|
| ABBV | deck Descending triangle up | 2026-12-28 | 294.47 | 290.78 | 288.81 | $-128.99 (-1.2%) | -0.65 |
| ABT | deck Inverse head shoulders up | 2026-12-31 | 111.11 | 110.01 | 108.92 | $-21.93 (-1.0%) | -0.50 |
| ANET | deck Rectangle up | 2026-12-18 | 219.90 | 228.02 | 206.22 | $+186.66 (+3.7%) | +0.59 |
| BRK.B | deck Piercing line up | 2026-12-18 | 568.38 | 587.01 | 549.59 | $+149.04 (+3.3%) | +0.99 |
| CMCSA | deck Harami up | 2026-11-05 | 25.09 | 27.27 | 23.10 | $+441.37 (+8.7%) | +1.10 |
| DHR | deck Triple bottom up | 2026-12-22 | 240.45 | 236.33 | 233.14 | $-82.41 (-1.7%) | -0.56 |
| GD | deck Inverse head shoulders up | 2026-12-28 | 383.77 | 380.81 | 376.71 | $-76.96 (-0.8%) | -0.42 |
| GM | deck Triple bottom up | 2026-12-22 | 91.48 | 90.31 | 85.74 | $-3.50 (-1.3%) | -0.20 |
| LMT | deck Symmetrical triangle up | 2026-12-24 | 620.09 | 628.87 | 615.51 | $+140.44 (+1.4%) | +1.92 |
| PANW | deck Gap up up | 2026-12-04 | 470.70 | 514.17 | 386.45 | $+347.76 (+9.2%) | +0.52 |
| SBUX | deck Bullish engulfing up | 2026-12-21 | 104.57 | 105.71 | 100.11 | $+55.77 (+1.1%) | +0.26 |
| T | deck Triple bottom up | 2026-12-21 | 23.65 | 24.27 | 22.68 | $+135.16 (+2.6%) | +0.64 |
| TMUS | deck Bullish engulfing up | 2026-12-21 | 167.23 | 168.81 | 152.37 | $+9.53 (+0.9%) | +0.11 |
| TSLA | deck Harami up | 2026-11-10 | 374.80 | 389.99 | 338.15 | $+182.28 (+4.0%) | +0.41 |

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
| deck Falling wedge up | 2 | 0% | -0.93 | $-465.36 |
| deck Gap down down | 1 | 100% |  | $+1,135.72 |
| deck Gap up up | 13 | 23% | -0.57 | $-4,097.45 |
| deck Harami up | 7 | 43% | -0.17 | $-2,358.68 |
| deck Inverse head shoulders up | 3 | 0% | -0.97 | $-752.94 |
| deck Piercing line up | 1 | 0% | -0.27 | $-17.29 |
| deck Rectangle up | 1 | 100% | +1.65 | $+1,395.05 |
| deck Rising wedge up | 2 | 0% | -0.51 | $-22.78 |
| deck Symmetrical triangle down | 2 | 100% |  | $+1,899.28 |
| deck Symmetrical triangle up | 12 | 25% | +1.08 | $-3,001.74 |
| deck Triple bottom up | 10 | 20% | -0.68 | $-2,393.83 |

**Last closed trades**

| Symbol | Opened by | In | Out | Entry | Exit | P/L | R |
|---|---|---|---|---|---|---|---|
| TXN | deck Inverse head shoulders up | 2026-12-21 | 2026-12-31 | 297.73 | 283.40 | $-444.19 (-4.8%) | -0.88 |
| MA | deck Triple bottom up | 2026-12-28 | 2026-12-31 | 684.84 | 674.27 | $-21.14 (-1.5%) | -0.86 |
| PEP | deck Falling wedge up | 2026-12-24 | 2026-12-31 | 140.17 | 138.90 | $-171.48 (-0.9%) | -0.84 |
| AMT | deck Triple bottom up | 2026-12-21 | 2026-12-31 | 197.99 | 196.46 | $-71.94 (-0.8%) | -0.82 |
| UPS | deck Harami up | 2026-11-25 | 2026-12-30 | 110.64 | 116.80 | $+12.32 (+5.6%) | +1.24 |
| GEV | deck Symmetrical triangle up | 2026-12-28 | 2026-12-30 | 809.12 | 801.54 | $-174.34 (-0.9%) | -1.11 |
| SCHW | deck Triple bottom up | 2026-12-28 | 2026-12-30 | 95.34 | 94.66 | $-2.03 (-0.7%) | -1.17 |
| PEP | deck Inverse head shoulders up | 2026-12-21 | 2026-12-21 | 138.62 | 136.63 | $-133.33 (-1.4%) | -1.00 |
| RTX | deck Symmetrical triangle up | 2026-12-01 | 2026-12-16 | 199.48 | 199.54 | $+6.08 (+0.0%) | +0.02 |
| LLY | deck Gap up up | 2026-11-10 | 2026-12-16 | 1412.55 | 1358.24 | $-705.99 (-3.8%) | -0.68 |
