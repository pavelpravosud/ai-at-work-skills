---
name: weather-demand-forecast
description: Turn a weather forecast into a sales volume forecast for weather-sensitive products (ice cream, drinks, salads, BBQ, frozen food). Measures how each product's daily sales move with temperature in your own history, applies the next 14 days of forecast temperatures, backtests on the last 4 weeks and flags low confidence lines. Use for demand planning, production planning, summer peaks or any "how much will we sell if it gets hotter" question.
---

# Weather demand forecast

## Inputs
- Sales history: date, region (or store), product, units. At least one full season; two years is better.
- Temperature history: date, region, daily maximum temperature (°C). Same regions and dates as the sales.
- Weather forecast: date, region, forecast daily maximum temperature for the next 7 to 14 days.
- Optional: promotions, holidays and price changes with dates.

## Steps
1. Load all files in code (Python or spreadsheet formulas), never by reading numbers by eye. Join sales and temperature on date and region. List missing days, duplicate rows and regions that appear in one file only.
2. Build a baseline per line without weather: average units for the same weekday over the last 8 weeks, with promotion and holiday days removed.
3. Fit the weather effect per line: regress daily units divided by baseline on maximum temperature, in bands (below 15°C, 15 to 20, 20 to 25, 25 to 30, above 30). Report units per extra degree inside each band. Use a band only when it has at least 10 days of history; otherwise merge it with its neighbour and say so.
4. Backtest: hold out the last 28 days, forecast them from actual temperatures with the fitted bands, and report the error (MAPE, or mean absolute error when daily sales are small). Compare with the baseline alone, so the planner sees what the weather adds.
5. Forecast: baseline x weather factor for each forecast day. Round to whole units or cases.
6. Flag a line LOW CONFIDENCE when the backtest error is above 35%, the forecast temperature is outside the range seen in the history, or the line has fewer than 60 days of sales.

## Output
- Forecast table: date, region, product, baseline units, forecast temperature, weather factor, forecast units, confidence.
- Weather effect table: product, units per extra degree in each band.
- Backtest: error with weather vs baseline only.
- Data issues from step 1 and every assumption used.

## Example (EXAMPLE numbers)
Region North, product Vanilla tub 500 ml: baseline 400 units a day. History says each extra degree between 20 and 25°C adds 6% to the baseline. Forecast for Saturday: 24°C, 4 degrees above 20, factor 1.24. Forecast: 400 x 1.24 = 496 units. Backtest error with weather 9%, baseline only 17%. Confidence: OK.

## Sign-off
End with: "Draft forecast. A demand planner reviews the LOW CONFIDENCE lines and the weather bands, and approves the volumes before they drive production or orders."

(c) 2026 Pavel Pravosud
