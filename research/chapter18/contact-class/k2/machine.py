"""Compile and minimize a Moore machine. Run from contact-class."""
import sys
sys.path[:0] = ['.', '../contact32']
from period import cases, hit, insert
from wide import slots
from domain import data, degrees
from collections import defaultdict
from subprocess import check_output
from decoder import read
import json
from itertools import combinations

if not __debug__:
    raise RuntimeError("enable assertions")

alphabet = ('11','12','21','22')


def negative(w):
    A,B = slots(w)
    x,s = A[0],B[0]
    assert s
    # Use slot index i for offset -729/3**i, including the injection.
    v = [1]+[0]*(len(A)-1)
    for i,(a,b) in enumerate(zip(A[1:],B[1:]),1):
        v[i] -= x*a-s*b
        v[i-1] += s*a+x*b
    return tuple((i,c%3) for i,c in enumerate(v) if c%3)


def rows():
    for i,w,n,obs,x,f,t in cases():
        v = negative(w)
        if n>6:
            assert v==negative(insert(w))
        for z,L in enumerate(obs[:2]):
            if v:
                k,c = v[0]
                assert 729%3**k==0
                answer = (-729//3**k,c)
            else:
                answer = hit(L,x)
                assert answer[0]<=51
                if n>6:
                    assert answer==hit(L,bytes((a+b)%3 for a,b in zip(x,f)))
            yield i//16+32*z,w[5:],n,answer


def pairs(w):
    return [w[i:i+2] for i in range(0,len(w),2)]


def compile_machine():
    # Separate tries at each base length. Share loop heads only for
    # the same label, base, stem and orientation.
    edges = defaultdict(lambda: defaultdict(set))
    final = {}
    starts = [set() for _ in range(64)]
    samples = []
    loops = {}
    for label,w,n,out in rows():
        root = (label,n)
        starts[label].add(root)
        def path(node,digits):
            for a in pairs(digits):
                nxt = (node,a)
                edges[node][a].add(nxt)
                node = nxt
            return node
        node = path(root,w[:-12])
        if n>6:
            block = '2211' if w[-12]=='1' else '1122'
            assert loops.setdefault(node,block)==block
            mid = (node,'loop')
            edges[node][block[:2]].add(mid)
            edges[mid][block[2:]].add(node)
            samples.append((label,insert(w),out))
        end = path(node,w[-12:])
        assert end not in final
        final[end]=out
        samples.append((label,w,out))
    assert len(final)==16384
    ids = {}
    states = []
    def intern(S):
        S = frozenset(S)
        if S not in ids:
            ids[S]=len(states)
            states.append(S)
        return ids[S]
    init = [intern(s) for s in starts]
    output,trans = [],[]
    for S in states:
        values = {final[q] for q in S if q in final}
        assert len(values)<=1
        output.append(next(iter(values),None))
        trans.append(tuple(intern(r for q in S for r in edges[q][a]) for a in alphabet))
    print("determinized",len(states),"samples",len(samples))
    return init,output,trans,samples


def partition(keys):
    index = {}
    return [index.setdefault(k,len(index)) for k in keys]


def minimize(raw,signed=True):
    init,output,trans,samples = raw
    if not signed:
        output = [o and o[0] for o in output]
    p = partition(output)
    counts = [len(set(p))]
    while True:
        new = partition((p[i],tuple(p[k] for k in row)) for i,row in enumerate(trans))
        if new==p:
            break
        p = new
        counts.append(len(set(p)))
    start = [p[q] for q in init]
    table = {}
    for i,row in enumerate(trans):
        entry = output[i],tuple(p[k] for k in row)
        assert table.setdefault(p[i],entry)==entry
    for label,w,v in samples:
        state = start[label]
        for a in pairs(w):
            state = table[state][1][alphabet.index(a)]
        assert table[state][0]==(v if signed else v[0])
    print("signed",signed,"refinement",counts,"seed states",len(set(start)))
    print("outputs",sorted(set(output)-{None}))
    seed = data()
    for b in (1,2,3,4):
        keys = [tuple(v for i,v in zip(degrees,row) if i%3**b) for row in seed]
        bad = [(i,j) for i,j in combinations(range(64),2)
               if keys[i]==keys[j] and start[i]!=start[j]]
        print("tower",b,"seed images",len(set(keys)),"conflicts",len(bad),bad[:1])
    for b in (2,3,4):
        xs = [tuple(v if i%3**b else 0 for i,v in zip(degrees,row)) for row in seed]
        directions = set()
        for i,j in combinations(range(64),2):
            if start[i]==start[j]:
                continue
            diff = [(a-c)%3 for a,c in zip(xs[i],xs[j])]
            unit = next(t for t in diff if t)
            directions.add(''.join(str(t*unit%3) for t in diff))
        for r in (3,4,5):
            result = check_output([sys.argv[1]],input=str(r)+'\n'+'\n'.join(sorted(directions)),
                                  text=True).split('nodes')[0].strip()
            print("linear",b,"directions",len(directions),"rank budget",r,result)
            if result!='none':
                columns = tuple(map(int,result.split()))
                seen = {}
                for x,q in zip(xs,start):
                    assert seen.setdefault(read(x,columns),q)==q
                break
        else:
            raise AssertionError("no map found")
    return start,table


if __name__=='__main__':
    raw = compile_machine()
    start,table = minimize(raw)
    if len(sys.argv)>2:
        with open(sys.argv[2],'w') as f:
            json.dump(dict(alphabet=alphabet,start=start,states=list(table.values())),f)
        assert list(table)==list(range(len(table)))
    minimize(raw,False)
