"""One full week a month (the week holding the 1st Monday on/after the 5th): all PRs, any marker (union), each family alone."""
import json,subprocess,time,sys
from datetime import date,timedelta
C='"Generated with Claude Code" in:body'
F={'claude':f'({C} OR head:claude/)','codex':'(head:codex/ OR "chatgpt.com/codex" in:body)','copilot':'(author:app/copilot-swe-agent OR head:copilot/)','cursor':'(author:app/cursor OR head:cursor/)','devin':'author:app/devin-ai-integration','jules':'author:app/google-labs-jules'}
F['any']='('+' OR '.join(x.strip('()') for x in F.values())+')'
F={'all':'',**F}
def q(s):
    for k in range(6):
        r=subprocess.run(['gh','api','-X','GET','search/issues','-f','q='+s,'-f','per_page=1','-f','advanced_search=true'],capture_output=True,text=True,encoding='utf-8')
        if r.returncode==0:
            j=json.loads(r.stdout)
            if not j['incomplete_results']: return j['total_count']
        time.sleep(20*(k+1))
    return None
try: D=json.load(open('monthly.json'))
except Exception: D={}
weeks=[]
for m in range(24):
    d=date(2025+m//12,m%12+1,5); weeks.append(d+timedelta(days=(7-d.weekday())%7))
weeks.append(date(2026,12,14))
for d in sorted(set(weeks),reverse=True):
    row=D.setdefault(str(d),{})
    for k,x in F.items():
        if row.get(k) is None: row[k]=q(f'is:pr created:{d}..{d+timedelta(days=6)} {x}'.strip()); json.dump(D,open('monthly.json','w')); time.sleep(3)
    print(d,row,f"{100*row['any']/row['all']:.1f}%" if row['any'] and row['all'] else '',flush=True)
