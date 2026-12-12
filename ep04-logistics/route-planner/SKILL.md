---
name: route-planner
description: Build a shorter stop sequence for one delivery vehicle with a nearest-neighbour start and 2-opt improvement, explained step by step, and compare the total miles with the current route. Use when someone wants to optimise a delivery or pickup route, reorder a driver's stops, cut miles or fuel, or check how much shorter a route could be.
---

# Route planner

## Inputs
- A clean stop table for one vehicle (from stop-loader or the user's own file): stop ID, lat, lon, and time window if any.
- The depot (start and end point) and the current route order, so the new route can be compared fairly.
- Distances: a road-distance matrix from the user's own mapping tool if they have one. If not, use straight-line distance and label every total "straight-line estimate"; real road miles are longer.

## Steps
1. Build the distance matrix in code: miles from every stop to every other stop and the depot.
2. Nearest-neighbour start: begin at the depot, always drive to the closest stop not yet visited, then return to the depot. Show each step and its miles.
3. 2-opt improvement: take two legs of the route, reverse the stops between them, and keep the change only if the total gets shorter. Repeat until no swap saves any miles. Show every swap that was kept, with the total before and after.
4. Compare with the current route: total miles current, total miles new, miles saved and saving %. If the new route is not shorter, say so and keep the current one.
5. Keep time windows visible: mark any stop whose window the new order may miss, and pass the route to route-rules-check. This skill shortens the route; it does not approve it.
6. Do every sum in code and show the table that produced it. Round a saving down, never up.

## Output
- New stop sequence with leg miles and running total.
- Working: the nearest-neighbour steps and each kept 2-opt swap.
- Comparison table: current vs new, total miles, miles saved, saving %, distance source (road or straight-line estimate).
- Hand-off line: pass the new route to route-rules-check.

## Example (EXAMPLE numbers, not a real route)
EXAMPLE: depot D at (0, 0) and five stops on a grid in miles: A (2, 1), B (5, 1), C (6, 4), E (1, 5), F (3, 3). Straight-line miles.

Nearest-neighbour start (EXAMPLE):
| Step | From | Closest unvisited | Leg miles |
|---|---|---|---|
| 1 | D | A | 2.2 |
| 2 | A | F | 2.2 |
| 3 | F | E | 2.8 |
| 4 | E | C | 5.1 |
| 5 | C | B | 3.2 |
| 6 | B | D (back to depot) | 5.1 |
Route D-A-F-E-C-B-D: 20.7 miles.

2-opt swaps kept (EXAMPLE):
| Swap | Reverse | New route | Total miles |
|---|---|---|---|
| start | - | D-A-F-E-C-B-D | 20.7 |
| 1 | F-E | D-A-E-F-C-B-D | 20.6 |
| 2 | E-F-C-B | D-A-B-C-F-E-D | 19.5 |
No further swap saves miles.

Comparison (EXAMPLE):
| Route | Order | Total miles |
|---|---|---|
| Current | D-E-F-A-C-B-D | 23.4 |
| New | D-A-B-C-F-E-D | 19.5 |
Miles saved: 3.9 (16.7%), straight-line estimate.

## Sign-off
End with: "Draft route. The dispatcher checks the new order, the time windows and any local road knowledge before the route goes to route-rules-check and before anything is sent to drivers or customers."

(c) 2026 Pavel Pravosud
