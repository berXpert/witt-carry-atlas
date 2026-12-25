"""Score pairs once in lexicographic order. No fitting."""
from array import array
from collections import Counter
from itertools import product
from pathlib import Path
import sys
from candidates import neg

def main(folder):
    pred=dict(line.split() for line in Path(__file__).with_name('predictions.txt').read_text().splitlines())
    earlier=set()
    for n in range(1,14):
        with open(Path(folder)/f'atlas{n}') as f:
            a=array('I',(int(i) for line in f for i in line.split()))
        assert len(a)==4*3**n
        assert (a[2]!=a[3])==(a[1]==2*a[0])
        stats=Counter(ties=int(a[2]!=a[3]))
        failed=set()
        for i,v in enumerate(product('012',repeat=n)):
            w=''.join(v)
            z=neg(w)
            if w>=z:continue
            j=int(z,3)
            if n==13 and w[0]=="1" and "0" not in w:stats["zero-free"]+=1
            d,e,p,q=a[4*i:4*i+4]
            D,E,P,Q=a[4*j:4*j+4]
            assert (p!=q)==(e==2*d) and (P!=Q)==(E==2*D)
            stats["ties"]+=int(p!=q)+int(P!=Q)
            hit=(p!=q or P!=Q) and (p,q)!=(Q,P)
            onset=hit and all(w[:h] not in earlier for h in range(1,n))
            fresh=w[0]!='0' and '0' in w[1:-1] and all(w[:h] not in earlier for h in range(1,n))
            for group in (['all','fresh'] if fresh else ['all']):
                stats[group]+=1
                if hit:stats[group+' failures']+=1
                if w.startswith('122'):stats[group+' baseline']+=1
                if w in pred:stats[group+(' TP' if hit else ' FP')]+=1
                elif hit:stats[group+' FN']+=1
            if hit:
                failed.add(w)
                stats['onset']+=int(onset)
                if onset and w in pred:stats["onset TP"]+=1
                if p==q or P==Q:stats["unpaired"]+=1
                stats['outside']+=int(not w.startswith('122'))
                print(w,pred.get(w,'miss'),d,D,p,q,P,Q,int(onset),int(fresh))
        assert stats['all']==(3**n-1)//2
        assert stats['all TP']+stats['all FP']==sum(len(w)==n for w in pred)
        print('summary',n,dict(stats),flush=True)
        earlier.update(failed)

if __name__=='__main__':main(sys.argv[1])
