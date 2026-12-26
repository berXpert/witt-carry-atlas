"""Test whether longer windows can require more states to recognize fewer endpoints."""
from pathlib import Path
import sys
from collections import defaultdict,Counter
from state import signatures,state,words,endpoints,machine
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'localization'))
from predict import family

def scan(n,K,rows):
    data=[row.split() for row in open(f'pred{n}-{K}')]
    last=len(next(iter(rows.values())))-1
    events=defaultdict(list)
    for x,y,t in data:
        dist=len(t.split(','))
        for i in range(K+1,last+1):
            if rows[x][i]!=rows[y][i]:
                dist+=1
                if dist==4:
                    events[i].append((x,y))
                    break
    degree=Counter(w for x,y,_ in data for w in (x,y))
    layers={j:list((u,state(u)) for u in words(j)) for j in range(4,n+1,2)}
    lifetime={}
    for k in [K]+sorted(events):
        for x,y in events[k]:
            degree.subtract([x,y])
        E={w for w,count in degree.items() if count}
        for w in E:lifetime[w]=k
        T=signatures(n,E)
        widths=[]
        for j in layers:
            groups=defaultdict(set)
            for w,v in layers[j]:groups[v].add(T[j][w])
            widths.append(max(map(len,groups.values())))
        print(n,k,sum(degree.values())//2,len(E),max(widths),*widths)
        if n==16 and k==8910:assert E==endpoints(16,8910)

    assert not E
    # Last event at which a word is still vulnerable encodes its full threshold history.
    tables={n:defaultdict(int,lifetime)}
    for j in range(n-2,3,-2):
        tables[j]={w:tuple(tables[j+2][w+q] for q in ('11','12','21','22')) for w in words(j)}
    widths,_,predict=machine(n,lifetime,tables)
    assert all(predict(w)==lifetime.get(w,0) for w in words(n))
    print('all windows',n,widths)

if __name__=='__main__':
    for n,k in [(12,990),(14,2970)]:
        scan(n,k,{w:'00'+s for w,g,h,s in map(str.split,open(f'f{n}'))})
    scan(16,8892,{w:s for w,g,s in family(10,16)})
