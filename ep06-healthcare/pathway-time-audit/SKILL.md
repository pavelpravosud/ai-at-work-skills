---
name: pathway-time-audit
description: Measure every step of a stroke (or any time-critical) care pathway from a timestamp export: door to scan, scan to AI result, scan to decision, door in to door out, arrival at the specialist centre. Gives medians, the share of cases within target and a before and after comparison. Use for stroke audit work, SSNAP-style timings, door-in-door-out analysis, quality improvement or checking whether a new tool saved minutes.
---

# Pathway time audit

## Inputs
- A timestamp export (CSV or Excel), one row per case: case id (de-identified), period label (for example "before" and "after"), arrival, scan, AI result, decision, departure, arrival at the specialist centre. Blank cells are allowed.
- Targets in minutes from the user's own standards (for example door to scan 20, door in to door out 60). Never invent a target; if none is given, report times only.
- Refuse names, NHS numbers or dates of birth: ask for a de-identified file.

## Steps
1. Parse every time in code. Flag rows where a later step is earlier than an earlier one, and leave them out of the sums (list them).
2. Intervals per case, in minutes:
   - door to scan = scan - arrival
   - scan to AI result = AI result - scan
   - scan to decision = decision - scan
   - door in to door out (DIDO) = departure - arrival
3. For each interval and period: number of cases, median, 25th and 75th percentile, share within target. Use medians, not means: a few long waits skew a mean.
4. Before and after: difference in medians, and say plainly that a before and after comparison shows an association, not proof that the tool caused it.
5. List the five longest DIDO cases with the step that took longest.
6. Do every sum in code and show the table that produced it.

## Output
- Interval table per case.
- Summary table per period: interval, n, median, IQR, within target.
- Before and after table.
- Longest cases with their slowest step.
- A short note on data gaps.

## Example (EXAMPLE numbers, not real patients)

| Case | Period | Arrival | Scan | Decision | Departure | Door to scan | DIDO |
|---|---|---|---|---|---|---|---|
| E-01 | before | 08:00 | 08:24 | 09:20 | 10:30 | 24 | 150 |
| E-02 | before | 13:10 | 13:31 | 14:05 | 15:20 | 21 | 130 |
| E-03 | before | 19:40 | 20:02 | 20:55 | 21:58 | 22 | 138 |
| E-04 | after | 07:50 | 08:08 | 08:31 | 09:12 | 18 | 82 |
| E-05 | after | 12:05 | 12:22 | 12:41 | 13:20 | 17 | 75 |
| E-06 | after | 22:15 | 22:35 | 22:59 | 23:44 | 20 | 89 |

Median DIDO: before 138 min, after 82 min, a difference of 56 min (EXAMPLE data; an association, not proof of cause).
With an EXAMPLE DIDO target of 90 min: before 0 of 3 within target, after 3 of 3.

## Sign-off
End with: "Draft audit. The stroke lead or audit lead checks the data and the method before any figure is shared or used for decisions."

(c) 2026 Pavel Pravosud
