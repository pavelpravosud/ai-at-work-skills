---
name: wear-watch
description: Learn each machine's normal from a healthy period, then flag drift and early wear with z-scores and a trend line, and estimate how many days are left before the alarm limit. Use when someone wants predictive maintenance, condition monitoring, early warning of bearing or motor wear, anomaly detection on vibration or temperature, or a check of whether a machine is getting worse.
---

# Wear watch

## Inputs
- A clean readings table (from machine-data-pull or the user's own file): asset, signal, unit, time, value.
- A healthy baseline period for each asset (for example the 14 days after the last overhaul). If the user has none, use the first 20% of the data and say so.
- The alarm limit for each signal, from the user's own limits or the maker's manual. Never invent a limit; if none is given, report z-scores and trend only.

## Steps
1. Baseline: for each asset and signal, compute the mean and standard deviation of the healthy period in code.
2. Score every later reading: z = (value - baseline mean) / baseline standard deviation. Show the formula once.
3. Trend: fit a straight line to the last 7 daily values; the slope is the change per day.
4. Flag an asset when any of these holds, and say which one fired:
   - 3 or more readings in a row with z above 3;
   - the trend rises for 7 days and the latest value is above z 2;
   - the value is already at or above the alarm limit.
5. Days to limit (estimate): (alarm limit - latest value) / slope per day, only when the slope is above zero. Label it "straight-line estimate"; real wear often speeds up.
6. Do every sum in code and show the table that produced it. Round days to limit down, never up.

## Output
- Baseline table: asset, signal, mean, standard deviation, period used.
- Scored readings for the flagged assets: date, value, z.
- Flag list: asset, signal, rule that fired, latest value, slope per day, days to limit (estimate).
- Hand-off line: pass the flag list to risk-triage.

## Example (EXAMPLE numbers, not a real machine)
EXAMPLE: pump P-12, bearing vibration in mm/s, one reading a day. Healthy baseline days 1 to 14: 2.1, 2.0, 2.2, 2.1, 2.3, 2.0, 2.1, 2.2, 2.1, 2.0, 2.2, 2.1, 2.3, 2.1.
Baseline mean 2.13, standard deviation 0.10.

| Day | Vibration (mm/s) | z = (value - 2.13) / 0.10 |
|---|---|---|
| 15 | 2.2 | 0.7 |
| 16 | 2.3 | 1.7 |
| 17 | 2.4 | 2.7 |
| 18 | 2.6 | 4.7 |
| 19 | 2.7 | 5.7 |
| 20 | 2.9 | 7.8 |
| 21 | 3.1 | 9.8 |

Flag: 4 readings in a row above z 3 (days 18 to 21), and a 7-day rise.
Trend over days 15 to 21: +0.15 mm/s per day.
EXAMPLE alarm limit set by the user: 4.5 mm/s. Days to limit: (4.5 - 3.1) / 0.15 = 9.3, so about 9 days (straight-line estimate).

## Sign-off
End with: "Draft wear check. A maintenance engineer confirms the flags on the machine (listen, feel, check the reading) before anything is planned or the machine is stopped."

(c) 2026 Pavel Pravosud
