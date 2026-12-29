from pathlib import Path
from itertools import product
def histories():
    for line in Path('../cost45/left.txt').read_text().splitlines():
        w,s,k,b,cut=line.split()
        yield w,int(s),int(k),0,int(cut)+1
    for d,k,g,s,b,w in map(str.split,Path('../cost45/pending.txt').read_text().splitlines()):
        if d=='1':
            assert g=='1'
            for p in product('12',repeat=w.count('*')):
                yield w.replace('*','%s')%p,int(s),int(k),1,int(k)
if __name__=='__main__':print(*sorted({w[:19] for w,*_ in histories()}),sep='\n')

def flagged():
    for d,k,g,s,b,w in map(str.split,Path('../cost45/pending.txt').read_text().splitlines()):
        if b=='1':
            for p in product('12',repeat=w.count('*')):
                yield w.replace('*','%s')%p,int(s),int(k),int(d),int(g)
