---
name: rebalance-planner
description: Plan stock transfers between stores: move units from stores with too much cover to stores that will run short, inside minimum lots and store groups, and show weeks of cover before and after. Use for store rebalancing, inventory transfers, allocation fixes, overstock clearance between locations or any "move stock to where it sells" task.
---

# Rebalance planner

## Inputs
- A stock table: store, product, units on hand, weekly forecast (from demand-forecast, or your own).
- Cover limits: give stock above N weeks (default 6), receive below M weeks (default 2).
- Transfer rules: minimum lot (default 10 units), store groups that may trade with each other (default: all), optional cost per transfer.

## Steps
1. Load the table in code. Weeks of cover = units on hand / weekly forecast.
2. Givers: stores above N weeks. Units a giver can release = on hand - (N x weekly forecast), rounded down to the minimum lot.
3. Receivers: stores below M weeks. Room a receiver has = (N x weekly forecast) - on hand, rounded down to the minimum lot.
4. Match the receiver with the lowest cover first to the giver with the most to release, inside the same store group. Move the smaller of the giver's release and the receiver's room. Never take a giver below N weeks or push a receiver above N weeks.
5. Recompute weeks of cover after the transfers. List receivers still short and givers still over, with the reason (no giver in group, lot too small).
6. If a cost per transfer is given, drop transfers where the units moved are worth less than the cost, and list them.

## Output
- Transfer plan: from store, to store, product, units.
- Before and after table: store, on hand, weekly forecast, cover before, cover after.
- Lines it could not fix, with the reason.

## Example (EXAMPLE numbers, one product, limits 6 and 2 weeks)
| Store | On hand | Weekly forecast | Cover before | Transfer | Cover after |
|---|---|---|---|---|---|
| A | 900 | 100 | 9.0 | gives 300 | 6.0 |
| B | 60 | 80 | 0.75 | receives 300 | 4.5 |
| C | 200 | 100 | 2.0 | none | 2.0 |

Plan: move 300 units from Store A to Store B. Store C stays as it is (EXAMPLE data).

## Sign-off
End with: "Draft transfer plan. A planner approves every transfer before any truck moves."

(c) 2026 Pavel Pravosud
