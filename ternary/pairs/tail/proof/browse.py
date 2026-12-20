"""Explore the order graph. No dependencies. Digit strings are interior Witt digits."""
import sys
from pathlib import Path
from collections import deque, Counter
import csv

with Path(__file__).with_name('automaton.txt').open() as f:
    root = int(next(f))
    graph = [tuple(map(int,line.split())) for line in f]
def response(interior):
    s = root
    for x in interior:
        if x not in '012': raise ValueError(x)
        s = graph[s][1+int(x)]
    return graph[s][0]
def least_words():
    q=deque([(root,'')])
    seen={root}
    examples={}
    while q:
        s,word=q.popleft()
        k,*edges=graph[s]
        if k<=243:examples.setdefault(k,word)
        for b,j in enumerate(edges):
            if j not in seen:
                seen.add(j)
                q.append((j,word+str(b)))
    assert len(seen)==len(graph)
    return examples
def run_check():
    # Track weight of completed runs, prior cancellation, current run
    # length, and the first digit minus the digits at even positions.
    q=deque([(root,1,False,0,0)]);seen=set()
    while q:
        key=q.popleft()
        if key in seen:continue
        seen.add(key)
        s,w,old,r,c=key
        h=1 if not r else (2 if r%2 else 4)*3**((r-1)//2)
        W=w*h
        cancel=old or (r>0 and r%2==0 and c==0)
        d,*edges=graph[s]
        assert d>=min(244,W)
        if W<=243:
            assert (d==W)==(not cancel)
            if cancel and d<=243:assert 8*d>=9*W
        else:
            # From here W is nondecreasing. Check every continuation.
            for j in edges:q.append((j,244,False,0,0))
            continue
        q.append((edges[0],W,cancel,0,0))
        for b in (1,2):
            cc=b if not r else ((c-b)%3 if r%2 else c)
            q.append((edges[b],w,old,r+1,cc))
    return len(seen)
def counts(length):
    if length<2:raise ValueError(length)
    pop=Counter({root:6})
    for _ in range(length-2):
        out=Counter()
        for s,n in pop.items():
            for child in graph[s][1:]:out[child]+=n
        pop=out
    orders=Counter()
    for s,n in pop.items():orders[graph[s][0]]+=n
    assert sum(orders.values())==2*3**(length-1)
    return orders
if __name__=='__main__':
    words=least_words()
    print(len(graph),'states,',len(words),'present orders through 243')
    print('Absent:',*[i for i in range(1,244) if i not in words])
    print(run_check(),'combined states checked for the run law')
    with Path(__file__).with_name('orders.csv').open() as f:
        for row in csv.DictReader(f):
            k=int(row['order'])
            assert (row['status']=='present')==(k in words)
            if k in words:assert words[k]==row['interior']
    if len(sys.argv)>1:
        word=sys.argv[1]
        k=response(word)
        print('Interior',word,'order',k if k<244 else 'above 243')
