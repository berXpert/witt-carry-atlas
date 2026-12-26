"""Can the third arithmetic register decide vulnerability on its own seed family?"""
from collections import defaultdict
from state import endpoints,words,state

def registers(w):
    seed,beta,h=state(w)
    assert seed=='2101'
    c=0
    for i in range(4,len(w),2):
        g=state(w[:i+2])[1]
        c=(c-int(w[i+1])*g*g)%3
    return beta,h,c

for n,k in [(12,990),(14,2970),(16,8892),(16,8910),(18,26784)]:
    E=endpoints(n,k)
    cases=defaultdict(dict)
    for w in words(n):
        if w[:4]=='2101':
            cases[registers(w)].setdefault(w in E,w)
    mixed=[s for s,v in cases.items() if len(v)==2]
    s=mixed[0]
    print(n,k,'mixed',len(mixed),'of',len(cases),'examples',s,cases[s][True],cases[s][False])
