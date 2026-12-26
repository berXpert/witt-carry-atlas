"""Minimal extra state for fixed-window endpoint recognition, one unit pair per step."""
from itertools import product
from collections import defaultdict

blocks=('11','12','21','22')

def words(n):
    for root in ('120','210'):
        for xs in product('12',repeat=n-3):
            yield root+''.join(xs)

def advance(state,pair):
    seed,beta,h=state
    p,q=map(int,pair)
    beta=(beta-p)%3
    return seed,beta,(h-int(seed[3])*beta*(p-q*beta**2))%3

def state(w):
    v=w[:4],int(w[3]),0
    for i in range(4,len(w),2):
        v=advance(v,w[i:i+2])
    return v

def endpoints(n,k):
    return {w for row in open(('pairs' if n==18 else 'pred')+f'{n}-{k}') for w in row.split()[:2]}

def signatures(n,E):
    """Binary integer table of accepted suffixes, leading suffix at bit 0."""
    table={j:defaultdict(int) for j in range(4,n+1,2)}
    for w in E:
        for j in table:
            suffix=int('0'+w[j:].translate(str.maketrans('12','01')),2)
            table[j][w[:j]] |= 1<<suffix
    return table

def machine(n,E,table=None):
    # Assign distinct local labels within each free state and depth.
    if table is None:table=signatures(n,E)
    rank=[]
    widths=[]
    labels={}
    transitions={}
    outputs={}
    for j,T in sorted(table.items()):
        groups=defaultdict(dict)
        for u in words(j):
            v=state(u)
            key=T[u]
            index=groups[v].setdefault(key,len(groups[v]))
            labels[u]=(v,index)
            if j==n:
                assert outputs.setdefault(labels[u],key)==key
            if j>4:
                parent=labels[u[:-2]]
                transition=(j-2,parent,u[-2:])
                assert advance(parent[0],u[-2:])==v
                assert transitions.setdefault(transition,index)==index
        rank.append(len(set(T.values())))
        widths.append(max(map(len,groups.values())))
    def predict(w):
        x=state(w[:4]),0
        for j in range(4,n,2):
            pair=w[j:j+2]
            x=(advance(x[0],pair),transitions[j,x,pair])
        return outputs[x]
    return widths,rank,predict

if __name__=='__main__':
    for n,k in [(12,990),(14,2970),(16,8892),(16,8910),(18,26784)]:
        E=endpoints(n,k)
        width,raw,predict=machine(n,E)
        assert {w for w in words(n) if predict(w)}==E
        print(n,k,len(E),'without free state',raw,'extra widths',width)
        if n==14:
            T=signatures(n,E)[10]
            for p in ('1202122112','1202112211','1202221212','1202221111'):
                print(p,state(p),[b+c for b in blocks for c in blocks if p+b+c in E])
