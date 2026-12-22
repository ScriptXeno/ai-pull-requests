"""Stars, forks and owner of every sampled repo (GraphQL, 100 a call), then the comparison of Claude-marked PRs with the rest."""
import json,subprocess,statistics as st
from datetime import datetime
R=json.load(open('rows.json')); repos=sorted({r[2] for r in R}); info={}
for i in range(0,len(repos),100):
    ch=repos[i:i+100]; q='query{'+''.join(f'r{j}:repository(owner:{json.dumps(x.split("/")[0])},name:{json.dumps(x.split("/")[1])}){{stargazerCount isFork createdAt owner{{login __typename}}}} ' for j,x in enumerate(ch))+'}'
    p=subprocess.run(['gh','api','graphql','-f','query='+q],capture_output=True,text=True,encoding='utf-8')
    d=(json.loads(p.stdout or '{}').get('data') or {})
    for j,x in enumerate(ch):
        if d.get(f'r{j}'): info[x]=d[f'r{j}']
json.dump(info,open('repos.json','w')); print('repos',len(repos),'found',len(info))
f=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
for name,sel in (('claude',lambda r:r[0]=='claude'),('all',lambda r:r[0]=='all'),('all, no Claude mark, humans',lambda r:r[0]=='all' and not r[10] and r[4]=='User'),('all, bots',lambda r:r[0]=='all' and r[4]=='Bot')):
    X=[r for r in R if sel(r)]; Y=[r for r in X if r[2] in info]; n=len(X); m=len(Y)
    if not n: continue
    s=[info[r[2]]['stargazerCount'] for r in Y]; mins=[(f(r[6])-f(r[5])).total_seconds()/60 for r in X if r[6]]
    pct=lambda a,b:round(100*a/b,1)
    print(name,n,'marked',pct(sum(r[10] for r in X),n),'merged',pct(len(mins),n),'median min to merge',round(st.median(mins),1),'<5min',pct(sum(x<5 for x in mins),len(mins)),'| 0 stars',pct(sum(x==0 for x in s),m),'100+',pct(sum(x>=100 for x in s),m),'1000+',pct(sum(x>=1000 for x in s),m),'own repo',pct(sum(info[r[2]]['owner']['login']==r[3] for r in Y),m),'org repo',pct(sum(info[r[2]]['owner']['__typename']=='Organization' for r in Y),m),'no comments',pct(sum(r[8]==0 for r in X),n),'repo made since 1 Sep',pct(sum(info[r[2]]['createdAt']>='2026-09-01' for r in Y),m),'top repo',pct(max(sum(q[2]==z for q in X) for z in {r[2] for r in X}),n))
