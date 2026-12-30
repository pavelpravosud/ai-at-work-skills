---
name: root-cause-reasoner
description: Turns defect classes and wafer-map leads into ranked root-cause hypotheses, tests each one against the data, and narrows them to the most likely cause with a proposed fix and the check that would confirm it. Use when a yield or quality team asks why a defect happened, wants an 8D or root-cause write-up, or needs the next test to run.
---

# Root cause reasoner

Agent 3 of the AI at Work EP10 chip-yield loop: ROOT CAUSE. Free starter skill of the pack.

## Inputs
- `triage.csv` (defect classes) and `links.csv` (patterns, top factors, equipment events). A plain description of the problem also works.
- Optional: process notes, recipe changes, past root causes for the same tool or class.

## Steps
1. State the problem in one line: what defect, where on the wafer, which lots, since when, how many (numbers from the data, computed in code).
2. List 3 to 6 hypotheses. For each: the mechanism in plain words (for example "particles from a worn chamber part fall on the wafer during etch"), the evidence for it, the evidence against it, and what we would expect to see if it were true.
3. Test each hypothesis against the data you have: does the pattern, the timing and the tool match? Mark each one supported, weakened or ruled out, with the reason.
4. Rank what is left. Give the most likely cause, a confidence (high, medium, low) and the single cheapest check that would confirm it (a test wafer, a chamber inspection, a split lot).
5. Propose a fix and a containment step (which lots to hold, which tool to watch) and hand both to the lot-hold-planner.
6. Write `root_cause.md`: problem, hypotheses table, ranking, the check, the fix, open questions.

## Rules
- Hypotheses, not verdicts. Nothing here changes a tool, a recipe or a lot by itself.
- Every number comes from the input and is computed in code. Never invent tool names, part numbers or past incidents.
- Say plainly when the data is too thin to rank causes, and ask for the missing data.

## Sign-off
End with: "Sign-off needed: the responsible process or yield engineer approves the most likely cause and the confirming check before any fix is applied."

(c) 2026 Pavel Pravosud
