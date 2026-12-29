"""Generate all site completions for a specified RR18 key and grid line parameters."""
from argparse import ArgumentParser
from collections import defaultdict
from itertools import product
from runpy import run_path
from construct import F, root, rr17, transport

if not __debug__:
    raise RuntimeError("enable assertions")

extensions = run_path(str(root/'rr18/construct.py'))['extensions']
tags = ('01','18','26')


def seed_for(key):
    tag,k,signs,word,missing = key.split()
    i,k,signs = tags.index(tag),int(k),tuple(map(int,signs))
    assert len(signs)==3 and set(signs)<={1,2} and k in F
    base = rr17['build'](i,k,signs)
    for l,r,b in product(F,repeat=3):
        seed = tuple({rr17['move'](p,l,r,b):v for p,v in row.items()} for row in base)
        labels = {}
        for p in set().union(*seed):
            if not p[1]:
                x,s,w = p[0],p[15],p[20]
                labels[x,s,w] = p[11] if x!=s and w else (p[14]+p[29])%3
        if ''.join(str(labels[g]) for g in sorted(labels))!=word:
            continue
        for lines in extensions(seed):
            rows = tuple({tuple(map(int,z[:30])):int(z[-1]) for z in row.split()} for row in lines)
            groups = defaultdict(set)
            for p in set().union(*rows):
                if not p[1]:
                    groups[p[0],p[15],p[20]].add(p[14])
            omitted = ''.join(str(3-sum(us)) for _,us in sorted(groups.items()) if len(us)==2)
            if omitted==missing:
                return rows,r,sum(signs)%3
    raise ValueError('No such RR18 key')


def completions(rows,S):
    A,B,C = rows
    choices = [A]
    if S==0:
        choices.append({tuple(-a%3 for a in p) if p[1] else p:
                        -v%3 if p[1] else v for p,v in A.items()})
    for a,shift in product(choices,F):
        def move(p):
            if not p[1]:
                return p
            q = list(p)
            q[14],q[29] = (p[14]+shift*p[0])%3,(p[29]-shift*p[0])%3
            return tuple(q)
        yield tuple({move(p):v for p,v in row.items()} for row in (a,B,C))


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('key',help='one quoted five-field RR18 key')
    parser.add_argument('j',type=int,choices=(1,2))
    parser.add_argument('s',type=int,choices=F)
    parser.add_argument('c',help='six ternary digits for offsets 6,12,15,18,21,24')
    args = parser.parse_args()
    if len(args.c)!=6 or not set(args.c)<={'0','1','2'}:
        parser.error('expected six ternary digits')
    seed,r,S = seed_for(args.key)
    for rows in completions(transport(seed,args.j,args.s,tuple(map(int,args.c)),r),S):
        for row in rows:
            print(' '.join(''.join(map(str,p))+':'+str(v) for p,v in sorted(row.items())))
