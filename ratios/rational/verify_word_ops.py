"""Run from ratios/rational with the two GMP drivers. See word-ops.md."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
from subprocess import check_output

import witt
from word_ops import block, programs, responses, parse, rewrite

if not __debug__:
    raise RuntimeError("enable assertions")
ap = ArgumentParser(description=__doc__)
ap.add_argument('--ghost',default='./ghost')
ap.add_argument('--direct',default='./direct')
args = ap.parse_args()


@lru_cache(None)
def evaluate(w):
    """Independent forward pass with the unreduced 10.1 order pairs."""
    if w=='1011':
        return 12,12
    if w=='1':
        return 2,4
    if w.startswith('1') and not w[1:].strip('0'):
        return 2,2*(2*len(w)-1)
    if w.startswith('12011') and not w[5:].strip('0'):
        g=len(w)-5
        assert g==0 or g>=2
        return 18,36*g if g else 24
    assert w.startswith('121')
    a,b = 6,12
    s = w[3:]
    while s.startswith('010'):
        for k in range(1,len(s)):
            arm = '0'+'10'*k
            if s.startswith(arm+'11') or s.startswith(arm+'12'):
                break
        else:
            raise AssertionError(s)
        s=s[len(arm):]
        m = (2**k)*a
        tau = 8*(m-a)+3*b
        lam = 10*m+tau
        assert 6*m<tau<8*m
        if s.startswith('1101011'):
            a,b,s = 54*m,12*tau,s[7:]
        elif s.startswith('1222011'):
            a,b,s = 54*m,6*lam,s[7:]
        elif s.startswith('110101'):
            assert 4*tau>27*m
            a,b,s = 4*tau,54*m,s[6:]
        else:
            assert s.startswith('122201')
            a,b,s = 2*lam,54*m,s[6:]
        assert 4*a<3*b<6*a
    if s.startswith('0111'):
        assert 4*a<3*b<6*a
        a,b,s = 6*a,9*b,s[4:]
    elif s.startswith('011'):
        assert 4*a<3*b<6*a
        a,b,s = 3*b,6*a,s[3:]
    if s:
        assert not s.strip('0') and len(s)>=2 and a<b and 3*b!=5*a
        b = min(3*b,5*a)+2*(len(s)-2)*a
    return a,b


def value(w):
    a,b = evaluate(w)
    return Q(b,a)


def check_output_word(w,r):
    assert value(w)==r
    assert parse(w)


samples = [Q(i,j) for i in range(1,12) for j in range(1,i+1) if gcd(i,j)==1]
words = [witt.word(witt.construct(x)) for x in samples]
assert list(map(value,words))==samples
outputs = set()
count = 0
for u,v,op in product(words,words,'+*'):
    w = programs(u,v,op)
    x,y = value(u),value(v)
    check_output_word(w,x+y if op=='+' else x*y)
    outputs.add(w)
    count += 1
print(len(words),'constructor words,',count,'operations,',len(outputs),'distinct outputs, max length',max(map(len,outputs)))

# All interiors through length three, including empty, initial and terminal zeros.
short = [''.join(w) for n in range(4) for w in product('012',repeat=n)]
data = check_output([args.ghost],text=True,input=''.join((s or '-')+' 81 2\n' for s in short))
def order(p):
    return next(i for i,c in enumerate(p) if c!='0')
pairs = {s:tuple(map(order,line.split())) for s,line in zip(short,data.splitlines())}
assert len(pairs)==40
seen = {}
def raw(u,v,op):
    # The oracle receives only the input strings.
    w = responses(u,v,op,driver=args.ghost,cap=128)
    x,y = [Q(pairs[p][1],pairs[p][0]) for p in [u,v]]
    check_output_word(w,x+y if op=='+' else x*y)
    seen[w]=evaluate(w)
    return w

# Cover every pair with combined orders visible at degree 128.
tested=0
for u,v,op in product(short,short,'+*'):
    a,b = pairs[u]
    c,d = pairs[v]
    n = b*c+a*d if op=='+' else b*d
    if max(n,a*c)>128 or n<a*c:
        continue
    raw(u,v,op)
    tested+=1
print(tested,'eligible short-word operations,',len(seen),'distinct output words')
for op in '+*':
    print('11',op,'12 ->',raw('11','12',op))

# Only the following small output words are recomputed by independent integer ghosts.
direct = {s:p for s,p in pairs.items() if s}
direct.update({s:p for s,p in seen.items() if len(s)<=23 and max(p)<=4500})
for word in ['121'+block('F',1),'121'+block('E',1),'121'+block('D',1),
             '121'+block('F',1)+'00', '121'+block('D',1)+'01100',
             '121'+block('G',3)+'01100']:
    direct[word]=evaluate(word)
for op in '+*':
    w = raw('11','12',op)
    direct[w] = evaluate(w)
direct.update({'1021111':(36,96),'1101':(10,18),'11010111':(60,162)})
assert programs('121'+block('E',1),'121'+block('F',1),'+')=='121'+block('G',3)+'01100'
assert programs('121'+block('E',1),'121'+block('D',1),'*')=='10'
log = check_output([args.direct],text=True,input=''.join(f'{w} {a} {b}\n' for w,(a,b) in direct.items()))
assert len(log.splitlines())==len(direct)
print(len(direct),'direct GMP words, maximum checked order',max(max(p) for p in direct.values()))

# Local laws, tested by the forward arithmetic at scales beyond direct expansion.
stems = ['121']+['121'+block(f,k) for f in 'FEGD' for k in range(1,5)]
total=0
for w in stems:
    assert value(w+block('F',1)+'00')==value(w)+Q(8,3)
    for k in range(2,9):
        u=w+block('F',k)+'0111'
        v=w+block('F',k+1)
        z=w+block('F',k-1)+block('F',1)+'00'
        assert value(z)==value(u)+value(v)
        total+=1
print(len(stems),'fixed shifts and',total,'two-input suffix sums')
try:
    parse('121'+block('F',1)+block('G',1))
except ValueError:
    pass
else:
    raise AssertionError('unguarded G1 accepted')
try:
    responses('11','12','+',driver=args.ghost,cap=53)
except ValueError:
    pass
else:
    raise AssertionError('missing leading term accepted')
print('Illegal G1 and truncated input rejected.')

ints = ['1'+'0'*i for i in range(1,13)]+['12011'+'0'*i for i in range(2,14)]
for u,v,op in product(ints,ints,'+*'):
    z=rewrite(u,v,op)
    assert value(z)==(value(u)+value(v) if op=='+' else value(u)*value(v))
print(2*len(ints)**2,'integer tail rewrites')
for w in stems:
    assert value(rewrite(w,'1021111','+'))==value(w)+Q(8,3)
    if w!='121':
        assert value(rewrite('12',w,'*'))==Q(3,2)*value(w)
    for k in range(2,9):
        u=w+block('F',k)+'0111'
        v=w+block('F',k+1)
        z=rewrite(u,v,'+')
        assert z==rewrite(v,u,'+') and value(z)==value(u)+value(v)
        for a,b in [('E','D'),('F','G')]:
            assert rewrite(w+block(a,k),w+block(b,k),'*')=='10'
assert rewrite('11','12','+')=='11010111' and rewrite('11','12','*')=='1101'
assert rewrite('1','1021111','+') is None
print('All structural rewrite tests passed.')
