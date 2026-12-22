"""Random moments in the week of 30 Nov 2026: 100 PRs each, Claude-marked and all; saves PR rows for the repo lookup."""
import json,random,subprocess,time
from datetime import datetime,timedelta
random.seed(20261223); s0=datetime(2026,11,30); C='"Generated with Claude Code" in:body'; out=[]
T=[s0+timedelta(seconds=random.randrange(7*86400-600)) for _ in range(24)]
def q(s):
    for _ in range(4):
        r=subprocess.run(['gh','api','-X','GET','search/issues','-f','q='+s,'-f','per_page=100','-f','sort=created','-f','order=asc'],capture_output=True,text=True,encoding='utf-8')
        if r.returncode==0: return json.loads(r.stdout)['items']
        time.sleep(10)
    return []
for t in T:
    a=t.strftime('%Y-%m-%dT%H:%M:%SZ')
    for k,extra,span in (('claude',C,120),('all','',20)):
        b=(t+timedelta(seconds=span)).strftime('%Y-%m-%dT%H:%M:%SZ')
        for i in q(f'is:pr {extra} created:{a}..{b}'):
            pr=i.get('pull_request') or {}
            out.append([k,a,i['repository_url'][29:],i['user']['login'],i['user']['type'],i['created_at'],pr.get('merged_at'),i['closed_at'],i['comments'],i.get('author_association'),'Generated with [Claude Code]' in (i['body'] or '') or 'Generated with Claude Code' in (i['body'] or '')])
        time.sleep(2.2)
json.dump(out,open('rows.json','w')); print(len(out),{k:sum(r[0]==k for r in out) for k in ('claude','all')})
