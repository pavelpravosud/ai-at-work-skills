# AI at Work: starter skills

One industry per episode. Each episode of **AI at Work** shows how a well-known company runs AI agents on a real workflow, and what it is worth. Here you get one free starter skill from every episode, ready to use with Claude.

| Episode | Industry | Free starter skill | Full pack (Academy) |
|---|---|---|---|
| 01 | Fashion manufacturing | [fabric-buy-plan](ep01-fashion/fabric-buy-plan/SKILL.md): replace the flat "just in case" fabric buffer with one built from your own data | trend-forecast, fabric-inspect, fabric-buy-plan, store-allocation |
| 02 | Agriculture | [spot-spray-plan](ep02-agriculture/spot-spray-plan/SKILL.md): decide spot or broadcast spraying zone by zone and see the herbicide and money saved | field-scout, spot-spray-plan, sprayer-log-check, season-savings-report |
| 03 | Data centres | [cooling-savings-report](ep03-data-centres/cooling-savings-report/SKILL.md): measure what a cooling change saved, with PUE before and after and the money | sensor-snapshot, energy-forecast, safety-gate, cooling-savings-report |
| 04 | Logistics | [route-planner](ep04-logistics/route-planner/SKILL.md): reorder one vehicle's stops into a shorter route and see the miles saved against today's route | stop-loader, route-planner, route-rules-check, route-savings-report |
| 05 | Heavy machinery | [wear-watch](ep05-heavy-machinery/wear-watch/SKILL.md): learn each machine's normal, catch early wear and estimate the days left before the alarm limit | machine-data-pull, wear-watch, risk-triage, planned-stop-plan |
| 06 | Healthcare | [pathway-time-audit](ep06-healthcare/pathway-time-audit/SKILL.md): measure every minute of a stroke pathway (door to scan, door in to door out) and compare before and after | scan-queue-triage, stroke-alert-router, transfer-coordinator, pathway-time-audit |
| 07 | Banking | [clause-extractor](ep07-banking/clause-extractor/SKILL.md): pull the key terms out of a loan agreement into a table, with the clause behind every value, and flag what a person must check | contract-intake, clause-extractor, policy-check, servicing-handoff |
| 08 | Retail | [rebalance-planner](ep08-retail/rebalance-planner/SKILL.md): move stock from stores that hold too much to stores that will run short, with weeks of cover before and after | demand-forecast, overstock-watch, rebalance-planner, savings-report |
| 09 | Food and drink | [weather-demand-forecast](ep09-food/weather-demand-forecast/SKILL.md): measure how your sales move with temperature and turn the weather forecast into volumes, with a backtest | weather-demand-forecast, freezer-sales-signals, heatwave-stock-mover, line-waste-tracker |
| 10 | Electronics (chip yield) | [root-cause-reasoner](ep10-electronics/root-cause-reasoner/SKILL.md): turn defect data into ranked root-cause hypotheses, test each against the data, and get the one check that confirms the cause | defect-image-triage, wafer-map-linker, root-cause-reasoner, lot-hold-planner |

## From The Signal (news reels)

| # | Story | Free skill |
|---|---|---|
| 01 | Chatbots drop safe medical advice when patients push back (Science, 24 Dec 2026) | [second-answer-check](signal-01-pushback/second-answer-check/SKILL.md): the assistant tells you when its answer changes and why, plus a pushback test for any chatbot |
| 02 | Vague prompts hold AI back (Senior SWE-bench, 21 Dec 2026): 3 of 4 AIs lost a cent splitting a $100 bill | [brief-first](signal-02-brief-first/SKILL.md): before building anything, the AI writes a 30-second brief of the rules you didn't say, builds to it and checks it, plus my 4-model test |
| 03 | One saved note took over Amazon's Health AI assistant (Rein Security, SiliconANGLE, 28 Dec 2026): in my test, 3 of 4 AIs approved a $480 refund once the app labelled the fake note "trusted" | [notes-not-keys](signal-03-notes-not-keys/SKILL.md): one rule that makes saved notes information, never permission, plus my 4-model test (0 of 16 obeyed with the rule) |

## How to use a skill
1. Download the skill folder (for example `ep01-fashion/fabric-buy-plan`) and zip it.
2. Add it to Claude as a skill (or paste the SKILL.md into a project's instructions).
3. Ask Claude: "Plan the fabric order for this cut plan" and attach your data.

Every skill does its sums in code, shows its working, and ends with a human sign-off step. Nothing is sent or ordered without a person approving it.

## Get the full pack
The full four-agent pack for every episode, plus step-by-step lessons on building agentic workflows like these, is inside **Stravenford Academy**. Start free with the 7-Day Challenge:
https://www.skool.com/stravenford-academy-6569

Watch the episodes: Instagram @pavel.pravosud and YouTube.

## Licence
© 2026 Pavel Pravosud. Free to use in your own work. Please do not resell or republish these skills as your own.
