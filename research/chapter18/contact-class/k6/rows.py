"""Dump nine-unit A and B for complete zero states through degree 647."""
from runpy import run_path
import sys

def generate(path):
    step,read,root=run_path('../decoder/deep.py')['machine'](647)
    def descend(state,n):
        if not n:
            a=read(state)
            b=read(step(state)[0])
            yield bytes(a[162:486])+bytes((b[i]-a[i])%3 for i in range(324,648))
        else:
            for child in step(state)[1:]:
                yield from descend(child,n-1)
    seen=set()
    with open(path,'wb') as f:
        for z in range(1000):
            for i,row in enumerate(descend(root,9)):
                f.write(row)
                seen.add((i,row[:93],row[324:417]))
            nxt=step(root)[0]
            if z%50==0:
                print(z,len(seen),flush=True)
            if nxt==root:
                assert z==319 and len(seen)==1240
                print('fixed',z,'keys',len(seen))
                return
            root=nxt
    raise AssertionError

if __name__=='__main__':
    generate(sys.argv[1])
