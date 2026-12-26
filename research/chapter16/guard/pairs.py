from itertools import combinations,groupby
from pathlib import Path
import sys
def load(folder):
    R=Path(folder)
    rows=(R/'w22').read_bytes().splitlines()
    labels=[]
    for line in (R/'atlas11').read_text().splitlines():
        d,e,p,q=map(int,line.split())
        labels.append((p!=q,abs(p-q),(p>q)-(p<q),(p,q),len(labels)))
    assert len(rows)==len(labels)==3**11 and all(len(x)==1022 for x in rows)
    return rows,labels

def near(rows):
    # Equal in at least one interleaved half for distance at most one.
    for b in range(2):
        keys=[r[b:756:2] for r in rows]
        for _,g in groupby(sorted(range(len(rows)),key=keys.__getitem__),key=keys.__getitem__):
            for i,j in combinations(g,2):
                s=rows[i][1-b:756:2]
                t=rows[j][1-b:756:2]
                if s==t:
                    if not b:yield i,j,0
                else:
                    k=next(k for k,(a,c) in enumerate(zip(s,t)) if a!=c)
                    if s[k+1:]==t[k+1:]:yield i,j,1
if __name__=='__main__':
    rows,labels=load(sys.argv[1])
    pairs=list(near(rows))
    for t in range(5):
        for h in [0,1]:
            q=[(i,j) for i,j,d in pairs if d==h and labels[i][t]!=labels[j][t]]
            print(t,h,len(q),min((sum(a!=b for a,b in zip(rows[i][756:],rows[j][756:])) for i,j in q),default=0))
