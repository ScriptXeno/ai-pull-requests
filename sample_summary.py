"""Merge rate and time to merge by repository stars, and by who owns the repo, for Claude-marked PRs and unmarked PRs from personal accounts."""
import json,statistics as st
from datetime import datetime
from math import sqrt
R=json.load(open('rows.json')); I=json.load(open('repos.json')); f=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
def ci(k,n):
    z=1.96; p=k/n; d=1+z*z/n; c=(p+z*z/2/n)/d; h=z*sqrt(p*(1-p)/n+z*z/4/n/n)/d; return f'{100*p:.1f} ({100*(c-h):.0f}-{100*(c+h):.0f})'
G={'claude':[r for r in R if r[0]=='claude' and r[4]=='User'],'people':[r for r in R if r[0]=='all' and not r[10] and r[4]=='User']}
for g,X in G.items():
    print(g,len(X),'distinct repos',len({r[2] for r in X}),'authors',len({r[3] for r in X}))
    for lab,t in (('0 stars',lambda s:s==0),('1-9',lambda s:0<s<10),('10-99',lambda s:9<s<100),('100+',lambda s:s>=100),('1000+',lambda s:s>=1000)):
        Y=[r for r in X if t(I[r[2]]['stargazerCount'])]; m=[(f(r[6])-f(r[5])).total_seconds()/60 for r in Y if r[6]]
        print('  ',lab,'n',len(Y),f'{100*len(Y)/len(X):.1f}%','merged',ci(len(m),len(Y)),'median min',round(st.median(m)),'<5m',ci(sum(x<5 for x in m),len(m)))
    for lab,t in (('own repo',lambda r:I[r[2]]['owner']['login']==r[3]),('someone else',lambda r:I[r[2]]['owner']['login']!=r[3]),('outsider (CONTRIBUTOR/NONE)',lambda r:r[9] in('NONE','CONTRIBUTOR','FIRST_TIME_CONTRIBUTOR','FIRST_TIMER'))):
        Y=[r for r in X if t(r)]; m=[(f(r[6])-f(r[5])).total_seconds()/60 for r in Y if r[6]]
        print('  ',lab,'n',len(Y),f'{100*len(Y)/len(X):.1f}%','merged',ci(len(m),len(Y)),'median min',round(st.median(m)))
    print('   still open',ci(sum(not r[7] for r in X),len(X)),'closed unmerged',ci(sum(bool(r[7]) and not r[6] for r in X),len(X)))
