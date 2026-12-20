"""Check the low orders and the 12/13 exchanges at every vector length.
Python 3.9+, standard library only. Run without -O to enable checks.
"""
from math import comb
from collections import deque

K, S, M, L = 6, 3, 9, 3
digits = (0, 1, -1)

def carry_row(r, b, powers):
    n = 3**r
    row = [0]*(K+1)
    for k in range(1, min(n,K)+1):
        num = S*comb(n,k)*b**(n-k)
        assert num % n == 0
        for h in range(k,K+1):
            row[h] += (num//n)*powers[k][h]
    return row

def powers_of(u):
    powers = [[1]+[0]*K]
    for k in range(1,K+1):
        v = powers[-1]
        powers.append([sum(v[i]*u[h-i] for i in range(h+1)) for h in range(K+1)])
    return powers

def step(state, b):
    assert all(c%S == 0 for c in state[0])
    powers = powers_of([c//S for c in state[0]])
    def new_row(r):
        a = state[min(r,L-1)]
        f = carry_row(r,b,powers)
        return tuple((x-y)%M for x,y in zip(a,f))
    return tuple(new_row(r) for r in range(1,L+1))

def advance(pattern,b):
    # Store signs of up to three nonzero digits, marking intervening
    # gaps by a single zero. Ignore leading and repeated zeros.
    if pattern=='many':return pattern
    if b==0:
        return pattern+'0' if pattern and pattern[-1]!='0' else pattern
    if len(pattern.replace('0',''))==3:return 'many'
    return pattern+('1' if b==1 else '2')

def predicted(pattern):
    if pattern=='many':return None
    word=pattern.rstrip('0')
    k=len(word.replace('0',''))
    if k==0:return 1
    if k==1:return 2
    if k==2:return 5 if word in ('11','22') else 4
    return 6 if len(word)==3 else None

def verify():
    # Start with t, t^3/3, ... in the scaled residual representation.
    start=tuple(tuple(S//(3**i) if j==3**i else 0 for j in range(K+1))
                for i in range(L))
    q=deque((step(start,b),'') for b in (1,-1))
    seen=set()
    while q:
        state,pattern=q.popleft()
        if (state,pattern) in seen:continue
        seen.add((state,pattern))
        actual=next((j for j,c in enumerate(state[0]) if c),None)
        assert actual==predicted(pattern),(actual,pattern)
        for b in digits:
            q.append((step(state,b),advance(pattern,b)))
    print(len(seen),'reachable pairs checked,',3*len(seen),'transitions')

def verify_exchanges():
    global K,S,M,L
    K,S,M,L=13,9,27,5
    start=tuple(tuple(S//(3**i) if j==3**i else 0 for j in range(K+1))
                for i in range(L))
    q=deque((step(start,b),'') for b in (1,-1))
    seen=set()
    up={'1011','2022'}
    down={'1022','2011'}
    def order(state):
        return next((j for j,c in enumerate(state[0]) if c),None)
    def record(word,b):
        if word=='other' or len(word)==4:return 'other'
        if word=='' and b==0:return ''
        return word+str(b%3)
    while q:
        state,word=q.popleft()
        if (state,word) in seen:continue
        seen.add((state,word))
        children=[step(state,b) for b in digits]
        parent=order(state)
        orders=[order(child) for child in children]
        assert (parent==12 and 13 in orders)==(word in up)
        assert (parent==13 and 12 in orders)==(word in down)
        if word in up:assert orders==[13,12,12]
        if word in down:assert orders==[12,12,12]
        for b,child in zip(digits,children):
            q.append((child,record(word,b)))
    print(len(seen),'exchange pairs checked,',3*len(seen),'transitions')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    verify()
    verify_exchanges()
