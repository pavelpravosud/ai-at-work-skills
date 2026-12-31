---
name: brief-first
description: Before building anything from a short or vague request (code, a spreadsheet formula, a document, an automation), write a 30-second brief of the rules the person didn't say, then build to that brief and check it. Use when a request is one line long, when "done" isn't defined, or when money, totals, units or dates are involved.
---

# Brief first

Most bad AI output is not a dumb model. It's a missing rule. People ask in one line, and the model fills the gaps with guesses. This skill makes the guesses visible before any work starts.

## When to use it
- The request is one or two sentences and doesn't say what "done" looks like.
- Money, totals, percentages, units, rounding, dates or time zones are involved.
- The output will be reused (code, formulas, templates, automations).

## Steps

1. **Write the brief first.** Before producing anything, write these four short parts:
   - **In and out:** what goes in, what comes out, and in what shape (one number, a list, a table, a file).
   - **Unsaid rules:** the rules a normal person would expect but didn't say. Check at least these: units and formats (18 means 18%?), rounding (to the cent, when), totals that must add up exactly, what is included in what (tip on food or on food plus tax?), order and ties.
   - **Edge cases:** empty, zero, negative, very large, missing values, wrong types. Say what should happen for each (stop with a clear error, or handle it).
   - **Done checks:** three concrete checks with expected results, e.g. `split_bill(100, 0, 0, 3)` returns shares that add up to exactly 100.00.

2. **Decide, don't stall.** If a rule could go either way and the choice changes the result, pick the common-sense option, label it "Assumption", and move on. Ask the person only when a wrong guess would be expensive or can't be undone.

3. **Build to the brief.** Follow every rule in it. Keep money in whole cents (or exact decimals), never in floating-point sums.

4. **Run the done checks.** Run them (or walk through them step by step if you can't run code). Fix anything that fails before you hand it over. Never ship a self-check that crashes on import.

5. **Hand over with the brief on top.** Show the brief (short), then the result, then the checks you ran and their results. The person can correct an assumption in one line.

## Example brief (split a restaurant bill)
- In and out: subtotal, tax amount, tip percent, number of people; returns one amount per person.
- Unsaid rules: 18 means 18%; tip on the subtotal only; round the grand total to the cent; shares add up exactly to the total; leftover cents go to the first people.
- Edge cases: people < 1 or any negative amount stops with a clear error.
- Done checks: (100, 8, 20, 4) gives 32.00 each; (100, 0, 0, 3) gives 33.34, 33.33, 33.33; (-5, 1, 18, 2) raises an error.

## Why this works
In Pavel Pravosud's test on 30 Dec 2026 (4 models, 3 runs each, 7 checks), the same one-line request scored 3 of 12 perfect runs. With this brief-first step added and the request unchanged, it scored 11 of 12. With the rules written out by hand, 12 of 12. Senior SWE-bench (Snorkel AI, Princeton, UW–Madison, arXiv 2612.35119, 21 Dec 2026) found the same pattern at scale: extra guidance raised correct solutions by 24.6 points on average.

---
© 2026 Pavel Pravosud. Free to use and adapt; keep this note.
