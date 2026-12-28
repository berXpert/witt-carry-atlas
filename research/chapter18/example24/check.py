"""Direct word checks using integer ghosts and binomial substitution."""
import sys
from math import comb
from subprocess import check_output

if not __debug__:
    raise RuntimeError('enable assertions')


def read(word, cap):
    out = check_output([sys.argv[1]], input=f'{word} {cap} 2\n', text=True)
    a,b = (list(map(int,line)) for line in out.split())
    assert len(a) == len(b) == cap+1
    return a,b


def child(word, m, s, width):
    cap = 5*m+width-1
    A,B = read(word, cap)
    assert A[:2*m] == [0]*(2*m) and A[2*m] == 1
    assert B[:4*m] == [0]*(4*m) and B[4*m] == s%3
    E = [0]*(4*m)
    for i in range(4*m,cap+1):
        E.append((s*B[i]-sum(A[j]*A[i-j] for j in range(2*m,i-2*m+1)))%3)
    return [(s*a)%3 for a in A[:3*m+1]], E


def jets(w, width):
    q = (width+2)//3
    Y = read(w[:-1],404+q)[0]
    P = read(w+'2',1214+q)[0]
    g,E = child(w,243,1,width)
    G,H = child(w+'22',729,-1,width)
    return [Y,P,g,E,G,H]


def diff(a,b):
    assert len(a)==len(b)
    return {i:(x-y)%3 for i,(x,y) in enumerate(zip(a,b)) if x!=y}


def step(a,h,c):
    # t -> t + c*t^(1+h)
    b = a.copy()
    for i,v in enumerate(a):
        if v:
            for j in range(1,1+min(i,(len(a)-1-i)//h)):
                k = i+h*j
                b[k] = (b[k]+v*comb(i,j)*pow(c,j,3))%3
    return b


def compare(x,y):
    D,Q,g,E,G,H = [diff(a,b) for a,b in zip(x,y)]
    print('parent, append, g, E, target g, target E', D,Q,g,E,G,H)
    assert set(D)=={405} and Q=={1215:3-D[405]}
    assert set(g)=={729} and set(G)=={2187}
    assert not E and not H


a,b = jets('21111112122',28),jets('21111212111',28)
assert diff(a[0],b[0]) == {405:2,414:2}
print('width 28', diff(a[0],b[0]), diff(a[3],b[3]), diff(a[5],b[5]))
def narrow(z):
    return [v if i in (2,4) else v[:-1] for i,v in enumerate(z)]
compare(narrow(a),narrow(b))
assert diff(a[3],b[3]) == {1242:1}
assert diff(a[5],b[5]) == {3672:1}

x = jets('21222112211',81)
for lead in (1,2):
    y = x
    digits = []
    for h in range(1,82):
        def ok(c):
            E = step(y[3],h,c)
            if E[1214+h]!=x[3][1214+h]:
                return False
            if h>27:
                return True
            Y = step(y[0],h,c)
            return (Y[404+h]-x[0][404+h])%3 == (lead if h==1 else 0)
        choices = [c for c in range(3) if ok(c)]
        assert len(choices)==1
        c = choices[0]
        digits.append(str(c))
        if c:
            y = [step(a,h,c) for a in y]
    print('composition', ''.join(digits))
    compare(y,x)
    assert diff(y[0],x[0]) == {405:lead}
