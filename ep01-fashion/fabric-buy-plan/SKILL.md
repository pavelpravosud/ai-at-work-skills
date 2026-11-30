---
name: fabric-buy-plan
description: Work out how many metres of each fabric to buy for a production run, replacing a flat "just in case" buffer with one based on marker efficiency, defect, shrinkage and cutting-loss data, and show the money saved. Use when someone plans fabric orders, asks about fabric buffers or over-ordering, or wants to cut fabric waste.
---

# Fabric buy plan

## Inputs
- Cut plan or order: style, fabric, units per size.
- Consumption per garment (from the marker or tech pack), marker efficiency %.
- History per fabric: defect rejection %, shrinkage %, end-of-roll and cutting loss %, supplier fill rate.
- Price per metre and the buffer used today (often a flat 3-5%).

## Steps
1. Net metres = units x consumption per garment / marker efficiency.
2. Buffer per fabric, built from its own data: defect rejection + shrinkage + cutting loss + a safety term of 1.65 x the standard deviation of past overruns (about 95% cover). If history is thin, say so and fall back to the flat buffer for that fabric only.
3. Gross metres = net x (1 + buffer). Round up to whole rolls when roll length is known.
4. Compare with today's flat buffer: metres and money saved per fabric and in total. Show negative savings honestly where the data says the old buffer was too low.
5. Do every sum in code and show the table that produced it.

## Output
- Table: fabric, net metres, buffer % (with its parts), gross metres, rolls, cost, saving vs flat buffer.
- Total saving and the 3 fabrics where the data is weakest.

## Sign-off
End with: "Draft buy plan. The buyer approves before the order is sent."

© 2026 Pavel Pravosud. Part of the Stravenford Academy "AI at Work" skill pack.
