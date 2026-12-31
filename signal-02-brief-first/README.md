# Signal 02: brief-first

**The problem:** you ask AI in one line, it fills the gaps with guesses, and the result looks right but isn't. In my test, 3 of 4 top models split a $100 bill between 3 friends as 3 × $33.33 = $99.99. A cent vanished, and two of them happily split a bill of minus five dollars.

**The fix:** before your AI builds anything, it writes a 30-second brief of the rules you didn't say, builds to it, and checks it.

## What's here
| File | What it is |
|---|---|
| `SKILL.md` | The Claude skill. Add it to Claude (or paste it into any assistant's custom instructions). |
| `test/run_test.py` | My exact test: 4 models × 3 prompts (vague, vague + brief-first, 6 written rules) × 3 runs via OpenRouter. |
| `test/grade.py` | The 7 checks a real person cares about (shares add up to the bill, tip on food not tax, 18 = 18%, bad input stops). |
| `test/results.md` | My results, 30 Dec 2026. |

## My results (30 Dec 2026, OpenRouter, reasoning effort low, default temperature)
| Model | Vague prompt | Vague + brief-first | 6 written rules |
|---|---|---|---|
| Claude Opus 5.6 | 3/3 perfect | 3/3 | 3/3 |
| GPT-6.3 Astra | 0/3 (4 of 7 checks) | 3/3 | 3/3 |
| Gemini Helium | 0/3 (4 of 7) | 3/3 | 3/3 |
| DeepSeek V4.1 Flash | 0/3 (5 of 7) | 2/3 | 3/3 |
| **Perfect runs** | **3/12** | **11/12** | **12/12** |

Honest notes: 12 runs per prompt is not a study, and this is one small job. Two DeepSeek brief-first runs hit my 4,000-token cap and were re-run with a 12,000 cap; one of its runs still failed because its own self-check crashed on import. Total cost about $0.43.

## Run it yourself
```
# needs only Python 3 (no extra packages)
export OPENROUTER_API_KEY=...   # never paste keys into code
python test/run_test.py 3        # 3 runs per model and prompt
python test/grade.py raw grades.json
```

Source: Senior SWE-bench, Ehrenberg, Chen et al., Snorkel AI, Princeton, UW–Madison, arXiv 2612.35119 (21 Dec 2026), https://arxiv.org/abs/2612.35119

© 2026 Pavel Pravosud
