"""Check simultaneous attainment, tripling shortfalls and the RR24 control."""
from pathlib import Path
import sys
from ops import filtration, load, small_chart

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B verify.py directory-of-cuts')
root = Path(__file__).resolve().parent


def ranks(points):
    C,K = zip(*[(len(A),len(B)) for A,B in filtration(points)])
    assert K[-1]==C[-1]==len(points)
    return list(C),list(K),[c-k for c,k in zip(C,K)]


def forecast(c):
    path = root.parent/('rr23' if c<=36 else 'rr24')/'forecast.txt'
    rows = path.read_text().split(f'cut {c} trials ')[1].splitlines()[3:14]
    return [[int(x) for x in line.split()] for line in rows]


def choose(p,c,shift):
    m = len(p)//2
    x,v = p[0],p[14]
    chart = small_chart(p)
    if chart=='O':
        if x==p[m+5]:
            return 'half'
        if p[11] or (c>=36 and p[17]):
            return None
        if c<45 or not p[20]:
            return 'six'
        if shift and p[20]==v==3-x:
            return 'pair'
    if chart=='E' and (2*v-p[m+14])%3==0:
        return 'equal'
    if chart=='M' and x!=p[m] and (v+p[m+14])%3==0:
        return 'mixed'


def check(c,n,half,control=False):
    R = load(Path(sys.argv[1])/f'{c}.txt',n)
    assert all(len(p)==2*(6+c//3) for p in R)
    if control:
        old = R
        R = [p[:20]+(0,)+p[21:-1]+(0,) if small_chart(p)=='E' else p for p in R]
        assert len(set(R))==n and sum(a!=b for a,b in zip(old,R))==12
    shift = c==45 and not control
    blocks = {k:[p for p in R if choose(p,c,shift)==k]
              for k in ('half','six','equal','mixed','pair')}
    sizes = list(map(len,blocks.values()))
    assert sizes==[half,6,8,6,2 if shift else 0]
    W = sorted(p for block in blocks.values() for p in block)
    C,K,D = ranks(R)
    rows = forecast(c)
    assert D==[row[4] for row in rows]
    if not control:
        assert C==[row[2] for row in rows]
    A,B,cost = ranks(W)
    assert cost==D
    label = '45-control' if control else str(c)
    (Path(sys.argv[1])/f'witness-{label}.txt').write_text(
        ''.join(''.join(map(str,p))+'\n' for p in W))
    print(label,'sites',n,'blocks',*sizes,'witness',len(W))
    print('witness C',*A)
    print('witness K',*B)
    print('common defect',*D)
    if shift:
        pair = blocks['pair']
        reduced = [p for p in W if p not in pair]
        for k,T in enumerate([reduced,reduced+pair[:1],reduced+pair[1:]]):
            loss = [a-b for a,b in zip(D,ranks(T)[2])]
            assert loss==[0,0,int(k==0),1]+[0]*7
            print('without pair, restored',int(k>0),'loss',*loss)
    return len(W),D


data = {c:check(c,n,h) for c,n,h in ((33,132,18),(36,276,54),(42,276,54),(45,708,162))}
data['control'] = check(45,708,162,True)
for a,b,gap in ((33,36,40),(42,45,38),(42,'control',40)):
    m,A = data[a]
    n,B = data[b]
    E = [sum(A[max(0,i-2):i+1])-v for i,v in enumerate(B)]
    assert A[-2:]==[0,0] and E==[0,0,2,6,7,4,1,0,0,0,0]
    assert 3*m-n==gap
    print(a,'to',b,'triple',3*m,'observed',n,'shortfall',gap)

# Slice each concrete witness by a=-U_c and compute the old cost profile.
for label,parent,sizes in [('36',33,[38,18,18]),('45',42,[70,57,57]),
                           ('45-control',42,[74,54,54])]:
    W = load(Path(sys.argv[1])/f'witness-{label}.txt',sum(sizes))
    m = len(W[0])//2
    R = load(Path(sys.argv[1])/f'{parent}.txt',132 if parent==33 else 276)
    Q = ranks([p for p in R if small_chart(p)=='O'])[2]
    full = data[parent][1]
    assert [u-v for u,v in zip(full,Q)]==[0,2,4,3,1]+[0]*6
    for a,size in enumerate(sizes):
        S = sorted({p[:m-1]+p[m:-1] for p in W if -p[m-1]%3==a})
        assert len(S)==size and set(S)<=set(R)
        D = ranks(S)[2]
        expected = (Q if a else full).copy()
        if label=='45':
            if a:
                expected[1] += 1
            else:
                expected[2] -= 1
                expected[3] -= 1
        assert D==expected
        print(label,'slice',a,'parents',size,'defect',*D)
