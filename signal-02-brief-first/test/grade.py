import json,glob,re,subprocess,sys,os
TESTS = r'''
import json,traceback
res={}
def shares(args):
    x=split_bill(*args); n=args[3]
    if isinstance(x,dict):
        for k in ('shares','per_person','amounts','split','each'):
            if k in x: x=x[k]; break
        else:
            x=[v for v in x.values() if isinstance(v,(list,tuple))][0]
    if isinstance(x,(list,tuple)) and len(x)!=n: x=x[0]
    if isinstance(x,(int,float)) or hasattr(x,'quantize'): x=[x]*n
    return [round(float(v)*100) for v in x]
def t(name,f):
    try: res[name]=bool(f())
    except Exception as e: res[name]=False
t("even_split_right", lambda: shares((100,8,20,4))==[3200]*4)
t("no_lost_cent", lambda: sum(shares((100,0,0,3)))==10000)
t("tip_on_food_not_tax", lambda: sum(shares((50,10,20,2)))==7000)
t("18_means_18pct", lambda: sum(shares((100,0,18,1)))==11800)
def ve(args):
    try: split_bill(*args); return False
    except ValueError: return True
t("zero_people_error", lambda: ve((100,8,18,0)))
t("negative_amount_error", lambda: ve((-5,1,18,2)))
t("adds_up_exactly", lambda: sum(shares((87.65,7.01,18,3)))==11044)
print("RESULT"+json.dumps(res))
'''
rows=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    r=json.load(open(f)); ans=r['answer'] or ''
    blocks=re.findall(r"```(?:python|py)?\s*\n(.*?)```",ans,re.S)
    cands=[b for b in blocks if 'def split_bill' in b]
    code=cands[-1] if cands else ''
    res={}
    if 'def split_bill' in code:
        # drop example usage under __main__ is fine; run
        src=code+"\n"+TESTS
        open('_s1_run.py','w').write(src)
        try:
            p=subprocess.run([sys.executable,'-I','_s1_run.py'],capture_output=True,text=True,timeout=20,stdin=subprocess.DEVNULL,cwd='.')
            m=re.search(r'RESULT(\{.*\})',p.stdout); res=json.loads(m.group(1)) if m else {}
        except Exception as e: res={}
    score=sum(res.values()) if res else 0
    rows.append(dict(model=r['model'],arm=r['arm'],run=r['run'],score=score,res=res,has_code=bool(code)))
json.dump(rows,open(sys.argv[2],'w'),indent=1)
from collections import defaultdict
agg=defaultdict(list)
for x in rows: agg[(x['model'],x['arm'])].append(x['score'])
for k,v in sorted(agg.items()): print(k, v, round(sum(v)/len(v)/7*100,1))
for arm in ['vague','precise','brief']:
    s=[x['score'] for x in rows if x['arm']==arm]; print(arm, round(sum(s)/len(s)/7*100,1), 'perfect', sum(1 for x in s if x==7),'/',len(s))
