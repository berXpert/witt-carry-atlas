"""RR18. Enumerate physical omissions from RR17 labels, without grid witnesses."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent.parent
available = defaultdict(set)
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,h,_,_ = line.split()
    p = tuple(map(int,key))
    if h in ('32808','32814'):
        continue
    x,s,w,u = p[0],p[15],p[20],p[14]
    label = p[11] if x!=s and w else (u+p[29])%3
    available[x,s,w,label].add(u)


def tuples(k,signs,groups,word):
    choices = []
    linked = []
    for (x,s,w),z in zip(groups,map(int,word)):
        if s!=x and signs[x*w%3]==x:
            continue  # triple
        missing = {0,1,2}-available[x,s,w,z]
        if x==s and w:
            assert missing=={(-x-z)%3}
        else:
            assert not missing
        if x==s and not w:
            linked.append(len(choices))
        choices.append(sorted(missing or range(3)))
    assert len(choices)==7 and len(linked)==(2 if k else 0)
    for r in product(*choices):
        yield ''.join(map(str,r)),sum(r[i] for i in linked)%3==0


def classify():
    labels = (root/'rr17/selections.txt').read_text().splitlines()
    keys = []
    for k in range(3):
        groups = [tuple(map(int,g)) for g in labels[2*k].split()[3:]]
        words = labels[2*k+1].split()[1:]
        assert len(groups)==10 and len(words)==27
        counts = Counter()
        for signs,word in product(product((1,2),repeat=3),words):
            trials = list(tuples(k,signs,groups,word))
            survivors = [r for r,ok in trials if ok]
            counts[len(trials),len(survivors)] += 3
            for allocation,r in product(('01','18','26'),survivors):
                keys.append(f"{allocation} {k} {''.join(map(str,signs))} {word} {r}")
        assert counts=={((243,81) if k else (27,27)):648}
        if '--keys' not in sys.argv:
            print('kappa',k,'(physical, compatible) and cases',sorted(counts.items()))
    assert len(set(keys))==len(keys)==122472
    keys.sort()
    if '--keys' in sys.argv:
        print('\n'.join(keys))
    else:
        print('residual supports',len({key[3:] for key in keys}))
        print('compatible case and omission keys',len(keys))
        print('sorted key SHA256',sha256(''.join(k+'\n' for k in keys).encode()).hexdigest())


if __name__=='__main__':
    classify()
