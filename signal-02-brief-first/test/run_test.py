# Signal One test, 30 Dec 2026: vague vs precise vs brief-first prompts on 4 models via OpenRouter.
import json, os, time, urllib.request, sys
KEY = os.environ["OPENROUTER_API_KEY"]
MODELS = ["anthropic/claude-opus-5.6","openai/gpt-6.3-astra","google/gemini-helium","deepseek/deepseek-v4.1-flash-1214"]
TASK = "Write a Python function split_bill(subtotal, tax, tip_percent, people) that splits a restaurant bill between friends."
FMT = " Put the code in one Python code block."
PRECISE_RULES = """
Rules:
- tip_percent is a percentage, e.g. 18 means 18%.
- The tip is calculated on the subtotal only, not on the tax.
- Round the grand total to the cent, then split it so every share is in dollars with 2 decimals and the shares add up exactly to the grand total.
- Shares differ by at most one cent; leftover cents go to the first people in the list.
- Return a list with one amount per person.
- Raise ValueError if people is less than 1 or any amount is negative."""
BRIEF_SYS = """Before writing any code, write a short brief:
1) What goes in and what comes out.
2) The hidden rules a normal user would expect but did not say (units, rounding, totals that must add up, what is included in what).
3) Edge cases and what to do with bad input.
4) Three checks that prove it is done.
Then write code that follows your brief. Put the final code in one Python code block at the end."""
ARMS = {
 "vague":   [{"role":"user","content":TASK+FMT}],
 "precise": [{"role":"user","content":TASK+PRECISE_RULES+"\n"+FMT.strip()}],
 "brief":   [{"role":"system","content":BRIEF_SYS},{"role":"user","content":TASK+FMT}],
}
RUNS = int(sys.argv[1]) if len(sys.argv)>1 else 2
out = "raw"; os.makedirs(out, exist_ok=True)
total_cost = 0.0
for m in MODELS:
  for arm, msgs in ARMS.items():
    for r in range(1, RUNS+1):
      fn = f"{out}/{m.split('/')[1]}__{arm}__run{r}.json"
      if os.path.exists(fn): continue
      body = {"model":m,"messages":msgs,"max_tokens":12000,"reasoning":{"effort":"low"},"usage":{"include":True}}
      req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
            headers={"Authorization":"Bearer "+KEY,"Content-Type":"application/json"})
      for attempt in range(3):
        try:
          resp = json.load(urllib.request.urlopen(req, timeout=180)); break
        except Exception as e:
          print("ERR", m, arm, r, str(e)[:120]); time.sleep(5); resp=None
      if not resp: continue
      rec = {"model":m,"model_name_returned":resp.get("model"),"arm":arm,"run":r,"request":body,
             "answer":resp["choices"][0]["message"].get("content"),"usage":resp.get("usage"),"ts":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
      json.dump(rec, open(fn,"w"), indent=1)
      c = (resp.get("usage") or {}).get("cost") or 0; total_cost += c
      print(m, arm, r, "cost", c, "tokens", (resp.get("usage") or {}).get("completion_tokens"))
print("TOTAL_COST", round(total_cost,4))
