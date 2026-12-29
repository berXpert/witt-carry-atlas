"""Exercise every placement and shift on one varied grid layout per RR17 case."""
from complete import completions, root, rr17, transport
from runpy import run_path

audit = run_path(str(root/'rr17/review/check.py'))
parse,label = audit['parse'],audit['label']


def verify(rows):
    tests = [parse(' '.join(''.join(map(str,p))+':'+str(v) for p,v in row.items()))
             for row in rows]
    return label(tests)


seen = set()
cases = set()
for seed in rr17['bases']():
    key = verify(seed)
    assert key not in cases
    cases.add(key)
    _,k,signs,word = key.split()
    S = sum(map(int,signs))%3
    r = 2*(int(word[3])+int(word[4]))%3
    c = tuple(map(int,word[2:8]))
    for rows in completions(transport(seed,int(signs[0]),int(k),c,r),S):
        assert verify(rows)==key
        support = frozenset().union(*rows)
        assert support not in seen
        seen.add(support)
assert len(cases)==1944 and len(seen)==7290
print('all placements and shifts on one layout per RR17 case:',len(seen),'supports')
