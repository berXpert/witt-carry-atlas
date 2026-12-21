"""Arithmetic on ternary interior words. Python 3.10+.

Use programs for the block language or responses for arbitrary short words.
Neither input engine calls a ratio constructor or computes the two input ratios.
"""
from collections import deque
from functools import lru_cache
from math import gcd
from subprocess import check_output


def sign(n):
    return (n > 0) - (n < 0)


def mm(m, n):
    a,b,c,d = m
    e,f,g,h = n
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def tr(m):
    a,b,c,d = m
    return a,c,b,d


def reduce4(m):
    g = gcd(*m)
    return tuple(i//g for i in m) if g else m


FIN = {'F':'1101011','G':'110101','E':'1222011','D':'122201'}
SWAP = dict(zip('FGED','GFDE'))


def block(letter,k):
    assert k>=1
    return '0'+'10'*k+FIN[letter]


def block_map(letter,k):
    s = 1 << k
    a,b,c,d = (6,16*(s-1),0,9*s) if letter in 'FG' else (3,18*s-8,0,9*s)
    return (3*c,3*d,a,b) if letter in 'GD' else (a,b,c,d)


def compare_prefix(path,a,b):
    """Sign of a*r(prefix)+b. The only base here is 121."""
    for i,j,k,l in reversed(path):
        a,b = a*i+b*k,a*j+b*l
    return sign(2*a+b)


def parse(word, *, core_only=False):
    """Return the seed and the list of forward maps. Check the strict guards."""
    if core_only and not word.startswith('121'):
        raise ValueError('expected seed 121')
    if word=='1011':
        return (1,1),[]
    if word=='1':
        return (2,1),[]
    if word.startswith('1') and word[1:] and not word[1:].strip('0'):
        return (3,1), [(1,2,0,1)]*(len(word)-2)
    if word.startswith('12011') and not word[5:].strip('0'):
        n = len(word)-5
        if n==0:
            return (4,3),[]
        if n>=2:
            return (4,1),[(1,2,0,1)]*(n-2)
    if not word.startswith('121'):
        raise ValueError('outside block language')
    s = word[3:]
    path = []
    while s.startswith('010'):
        i = 1
        while s.startswith('10',i):
            i += 2
        k = (i-1)//2
        letter = next((b for b in 'FEGD' if s.startswith(FIN[b],i)),None)
        if letter is None:
            raise ValueError('unrecognized block')
        if letter=='G' and k==1 and compare_prefix(path,6,-11)<=0:
            raise ValueError('G1 requires input strictly above 11/6')
        path.append(block_map(letter,k))
        s = s[i+len(FIN[letter]):]
    if s and (core_only or not path):
        raise ValueError('unexpected finishing tail')
    if s=='0111':
        path.append((3,0,0,2))
        s = ''
    elif s.startswith('011'):
        path.append((0,2,1,0))
        s = s[3:]
    if s:
        if s.strip('0') or len(s)<2:
            raise ValueError('unrecognized tail')
        test = compare_prefix(path,3,-5)
        if not test:
            raise ValueError('5/3 needs an extra sign check')
        path.append((3,0,0,1) if test<0 else (0,5,0,1))
        path += [(1,2,0,1)]*(len(s)-2)
    return (2,1),path


def program_test(u,v,op):
    """Pull a comparison of the result back through both digit streams."""
    (p,q),left = parse(u)
    (s,t),right = parse(v)
    if op not in ('+','*'):
        raise ValueError(op)

    @lru_cache(None)
    def test(a,b):
        # Test a*result+b. Rows and columns correspond to [r,1].
        m = (0,a,a,b) if op=='+' else (a,0,0,b)
        for i in range(1,max(len(left),len(right))+1):
            if i<=len(left):
                m = mm(tr(left[-i]),m)
            if i<=len(right):
                m = mm(m,right[-i])
            m = reduce4(m)
        A,B,C,D = m
        return sign(A*p*s+B*p*t+C*q*s+D*q*t)
    return test


def synthesize(test, budget=30000):
    """Use only signs to choose finish, then search backwards by block count."""
    if test(1,-1)<0:
        raise ValueError('target below one')
    if not test(1,-1):
        return '1011'
    if not test(3,-4):
        return '12011'
    end = ''
    if test(3,-4)<0:
        start,end = (0,6,1,0),'011'
    elif test(1,-2)<=0:
        start = (3,0,0,1)
    elif test(1,-3)<0:
        start,end = (2,0,0,1),'0111'
    else:
        g = 0
        while test(1,-5-2*g)>=0:
            g += 1
        if not test(1,-3-2*g):
            return '1'+'0'*(g+1)
        end = '0'*(g+2)
        if not test(1,-4-2*g):
            return '12011'+end
        if test(1,-4-2*g)<0:
            start,end = (0,18,1,-2*g),'011'+end
        else:
            start = (1,-2*g,0,1)

    def cmp(m,p,q=1):
        a,b,c,d = m
        return test(q*a-p*c,q*b-p*d)

    todo = deque([(start,())])
    seen = set()
    while todo:
        z,path = todo.popleft()
        if z in seen:
            continue
        if budget is not None and len(seen)>=budget:
            raise RuntimeError('search budget exhausted')
        seen.add(z)
        assert cmp(z,4)>0 and cmp(z,6)<=0
        if not cmp(z,6):
            return '121'+''.join(block(*b) for b in reversed(path))+end
        for flip in (False,True):
            if flip and cmp(z,9,2)<=0:
                continue
            w = mm((0,27,1,0),z) if flip else z
            side = cmp(w,16,3)
            if not side:
                continue
            c,letter = (16,'F') if side<0 else (18,'E')
            power,h = 1,0
            while cmp(w,c*power-2,3*power)>0:
                power *= 2
                h += 1
            k = h+(letter=='F')
            inv = (3*power,8-c*power,0,1)
            nxt = reduce4(mm(inv,w))
            todo.append((nxt,path+((SWAP[letter] if flip else letter,k),)))
    raise RuntimeError('no legal inverse step')


def programs(u,v,op,**kwargs):
    return synthesize(program_test(u,v,op),**kwargs)


def product(f,g):
    """Polynomial product modulo t^len(f), coefficients in F3."""
    # Integer convolution with disjoint base-2^32 slots.
    from struct import pack, unpack
    n = len(f)
    assert n==len(g) and 4*n<2**32
    fmt = '<%dI'%n
    x,y = (int.from_bytes(pack(fmt,*u),'little') for u in (f,g))
    raw = (x*y % (1 << (32*n))).to_bytes(4*n,'little')
    return [a%3 for a in unpack(fmt,raw)]


@lru_cache(maxsize=8192)
def compose(f,g):
    """Horner substitution in the truncated polynomial ring."""
    assert not f[0] and not g[0] and len(f)==len(g)
    result = [0]*len(g)
    for a in reversed(f):
        result = product(result,g)
        result[0] = a
    return result


@lru_cache(maxsize=128)
def _read(driver,w,cap):
    return tuple(tuple(map(int,p)) for p in check_output(
        [driver],input=f"{w or '-'} {cap} 2\n",text=True).split())


def response_test(u,v,op,driver='./ghost',cap=128):
    """Sign test on arbitrary words using the existing integer ghost evaluator."""
    if op not in ('+','*') or set(u+v)-set('012'):
        raise ValueError('expected ternary interior words and + or *')
    A,B = _read(driver,u,cap)
    C,D = _read(driver,v,cap)
    low = compose(A,C)
    high = product(compose(B,C),compose(A,D)) if op=='+' else compose(B,D)
    if not any(low) or not any(high):
        raise ValueError('insufficient precision for the combined responses')

    @lru_cache(None)
    def test(a,b):
        if a*b>=0:
            return sign(a+b)
        # Read high(t^|a|) and low(t^|b|) in increasing degree.
        # Consume a whole stretch of known zeros in one step.
        i = j = count = 0
        x,y = abs(a),abs(b)
        while True:
            left = count==i*x and high[i]
            right = count==j*y and low[j]
            if left or right:
                return sign(a)*(int(bool(right))-int(bool(left)))
            if count==i*x:
                i += 1
            if count==j*y:
                j += 1
            count = min(i*x,j*y)
    return test


def responses(u,v,op,driver='./ghost',cap=128,**kwargs):
    return synthesize(response_test(u,v,op,driver,cap),**kwargs)


def integer_tail(w):
    if w.startswith('10') and not w[1:].strip('0'):
        return 'odd',w[1:]
    if w.startswith('1201100') and not w[5:].strip('0'):
        return 'even',w[5:]
    return None


def rewrite(u,v,op):
    """Exact string rules on selected families. Return None if no rule applies."""
    if op not in ('+','*'):
        raise ValueError(op)
    first,second = integer_tail(u),integer_tail(v)
    if first and second:
        fu,x = first
        fv,y = second
        if op=='+':
            if fu==fv=='odd':
                return '12011'+x+y+'0'
            return ('12011' if fu==fv else '1') + x+y
        twice = ''.join(y+y for _ in x)
        tail = twice + (y if fu=='odd' else '') + (x if fv=='odd' else '')
        return ('1' if fu==fv=='odd' else '12011') + tail

    for a,b in ((u,v),(v,u)):
        if op=='*' and a=='12' and b=='11':
            return b+'01'
        if op=='+' and a=='12' and b=='11':
            return b+'01'+'0111'
        if op=='+' and a=='1021111' and core_word(b):
            return b+block('F',1)+'00'
        if op=='*' and a=='12' and core_word(b) and b!='121':
            return b+'0111'
        if op=='*' and b==a+'1' and core_word(a) and core_word(b):
            return '10'
        if op=='+' and a.endswith('0111'):
            for k in range(2,len(a)//2+1):
                suffix = block('F',k)+'0111'
                if not a.endswith(suffix):
                    continue
                w = a[:-len(suffix)]
                if b==w+block('F',k+1) and core_word(w):
                    return w+block('F',k-1)+block('F',1)+'00'
    return None


def core_word(w):
    """Recognize the seed or complete legal blocks without a finishing tail."""
    try:
        parse(w,core_only=True)
    except ValueError:
        return False
    return True
