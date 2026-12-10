---
name: cooling-savings-report
description: Log the cooling change that went live and work out what it saved: cooling kWh, PUE before and after, and money, against a fair baseline. Use when someone wants to measure or report data centre or server room cooling savings, calculate PUE, or show the value of an energy optimisation to a manager, client or board.
---

# Cooling savings report

## Inputs
- Meter data for the period before and after the change: IT energy, cooling energy (chillers, pumps, fans, towers) and other overhead (lighting, losses), in kWh or MWh.
- The change log: what was changed, when, who approved it (from safety-gate or the user's own log).
- Energy price per kWh (the site's own tariff). Optional: carbon factor per kWh.

## Steps
1. Use the same length of period before and after, and say if IT load or weather differed by more than 10%. If they did, scale the baseline cooling by IT load (cooling per MWh of IT) and say so; never compare raw totals silently.
2. PUE = (IT + cooling + other overhead) / IT, for before and after.
3. Cooling saved = baseline cooling - actual cooling. Saving % = cooling saved / baseline cooling.
4. Money saved = cooling saved (kWh) x price. Carbon saved = cooling saved x carbon factor, only if the user gave a factor.
5. Do every sum in code and show the table that produced it. Round down, never up. Label every assumption.

## Output
- Table: period, IT, cooling, other, total, PUE, cooling per MWh of IT.
- Savings: kWh, %, money, carbon (if given), and the yearly figure only as "if the same rate held for 12 months" (an estimate).
- Change log with approvals, plus one paragraph for a manager.

## Example (example numbers, not a real site)
| Month | IT (MWh) | Cooling (MWh) | Other (MWh) | PUE |
|---|---|---|---|---|
| Before | 1,000 | 300 | 60 | 1.36 |
| After | 1,000 | 210 | 60 | 1.27 |
Cooling saved 90 MWh (30%). At an example price of $0.10 per kWh: $9,000 a month.

## Sign-off
End with: "Draft savings report. The site manager checks the meter data and the baseline before the report is shared or used for billing."

(c) 2026 Pavel Pravosud
