---
name: spot-spray-plan
description: Decide, zone by zone, whether to spot spray or broadcast spray, pick the detection sensitivity, and show the herbicide and money saved against spraying the whole field. Use when someone plans a post-emergence herbicide pass, compares targeted (see and spray style) spraying with broadcast, or asks how much herbicide a camera sprayer could save on their farm.
---

# Spot spray plan

## Inputs
- Weed map per zone (from field-scout or the user's own table): acres, weeds per m2 or pressure class.
- Product and label rate per acre (or per hectare), carrier volume (gallons or litres per acre) and price per gallon or litre of product.
- Today's practice: broadcast over the whole field, or the user's own plan.
- Optional: the sprayer's spot-spray settings and the share of area it actually sprayed on past passes.

## Steps
1. Sprayed share per zone. If the user has as-applied data from past passes, use it. If not, use the user's own assumption and label it "assumption"; never invent a share. A simple starting rule the user can change: low pressure 10-20%, medium 30-50%, high: broadcast.
2. Decide per zone: spot spray when the sprayed share is under 60%, broadcast when it is higher or when the weeds are too tall for the label.
3. Product used = acres x label rate x sprayed share. Herbicide mix used = acres x carrier volume x sprayed share.
4. Compare with broadcast on every zone: product and mix saved, cost saved per zone and in total, and the saving as a percentage.
5. Show negative or zero savings honestly (high-pressure zones save little).
6. Do every sum in code and show the table that produced it. Never round a saving up.

## Output
- Table: zone, acres, pressure, decision (spot or broadcast), sprayed share and its source (data or assumption), product used, mix used, cost, saving vs broadcast.
- Totals: product saved, mix saved, money saved, saving %.
- What would change the answer most (usually the sprayed share in medium zones).

## Example (example numbers, not a real farm)
| Zone | Acres | Pressure | Sprayed share | Product (gal) | Broadcast (gal) | Saved |
|---|---|---|---|---|---|---|
| A | 120 | low | 15% | 4.5 | 30.0 | 25.5 |
| B | 80 | medium | 40% | 8.0 | 20.0 | 12.0 |
| C | 40 | high | 100% | 10.0 | 10.0 | 0.0 |
Rate 0.25 gal/acre. Total saved 37.5 of 60 gal, 62.5%.

## Sign-off
End with: "Draft spray plan. The licensed applicator checks the label, the weather and the drift rules, and approves before anyone sprays."

(c) 2026 Pavel Pravosud
