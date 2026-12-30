"""Independent dense arithmetic on direct integer-ghost responses."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import subprocess
import sys


def mul(a, b, length):
    # At most 972 summands <=4 per coefficient. Use base 2^16.
    assert length <= 972
    def pack(x):
        buf = bytearray(2*length)
        buf[::2] = x[:length].ljust(length, b'\0')
        return int.from_bytes(buf, 'little')
    raw = (pack(a)*pack(b)).to_bytes(4*length, 'little')
    return bytes((x+y) % 3 for x, y in zip(raw[:2*length:2], raw[1:2*length:2]))


def power(a, degree, length):
    r = b'\1'
    while degree:
        if degree & 1:
            r = mul(r, a, length)
        degree >>= 1
        a = mul(a, a, length)
    return r


def add(a, b, scale=1):
    assert len(a) == len(b)
    return bytes((x+scale*y) % 3 for x, y in zip(a, b))


def graph(line, m, x, s):
    a, b = [bytes(map(int, row)) for row in line.split()]
    assert len(a) == len(b) == 3*m
    assert not any(a[:m]) and not any(b[:2*m])
    A, B = a[m:2*m], b[2*m:]
    assert A[0] == x and B[0] == s
    E = add(bytes(s*t % 3 for t in B), mul(A, A, m), -1)
    assert not any(E[:m//3])
    cube = bytearray(m)
    cube[::3] = E[m//3:2*m//3]
    H = add(mul(power(A, 5, m), B, m), cube)
    return H, E, A


def val(a):
    return next((i for i, t in enumerate(a) if t), len(a))


def divide(a, b, width):
    # Reciprocal doubles its precision on each iteration.
    r = bytes([b[0]])
    assert b[0]
    while len(r) < width:
        n = min(width, 2*len(r))
        r = mul(r, add(b'\2'+bytes(n-1), mul(b, r, n), -1), n)
    return mul(a, r, width)


def test(word, lines):
    b, a, _, p, _ = map(int, word[-5:])
    x, s = 3-b, (b-a-p) % 3
    assert s
    H, E, A = graph(next(lines), 324, x, s)
    kids = []
    for _ in (1, 2):
        child = graph(next(lines), 972, x, 3-s)[0]
        depth = val(child)
        kids.extend([6804+depth, child[depth]])
    # tD before stripping the initial terms. Quotients lose the common t.
    h, e, a = [bytes(i*t % 3 for i,t in enumerate(row)) for row in (H, E, A)]
    i, j, k = map(val, (h, e, a))
    assert max(i,j,k) < 324
    width = 324-max(i,j,k)
    h,e,a = h[i:],e[j:],a[k:]
    R,S = divide(h,e,width),divide(h,a,width)
    r,s0 = 1620+i-j, 1944+i-k
    # Align both sums explicitly at the lower of their two orders.
    def combine(left, right, offset):
        if offset < 0:
            left,right,offset = right,left,-offset
        return add(left, (bytes(offset)+right)[:width])
    Q = combine(power(R,6,width), power(S,5,width), 5*s0-6*r)
    N = combine(mul(h,power(a,5,width),width), power(e,6,width), 6*j-i-5*k)
    assert val(Q) == val(N)
    q = min(6*r,5*s0)+val(Q) if any(Q) else -1
    n = 3882+min(i+5*k,6*j)+val(N) if any(N) else -1
    summary = (word, x, s, i, H[i], H[0], q, n, *kids)
    assert min(q,n) >= 0
    # F = (S^5+s R^6)/S^5 on the aligned strata.
    F = b''
    if i in (152,154,155,160,188,190,191,196):
        assert i == j == k and width >= 109
        fifth = power(S, 5, 109)
        F = divide(add(fifth, power(R, 6, 109), s), fifth, 109)
        e6 = power(e,6,109)
        assert mul(F,e6,109) == add(e6,mul(h,power(a,5,109),109),s)
    return (summary, (j,E[j],k,A[k]), (r,R[0],s0,S[0]),
            (val(Q),Q[val(Q)],N[val(N)]), F, (H[i:],R,E[j:]))


def parents():
    for u in product('12', repeat=10):
        if (int(u[5])-int(u[6])-int(u[8])) % 3:
            yield ''.join(u[:5]+('0',)+u[5:])


def batch(words):
    requests = []
    for w in words:
        b,a,_,p,_ = map(int,w[-5:])
        s = (b-a-p)%3
        requests.append(f'{w} 971')
        for j in (1,2):
            requests.append(f'{w}{3-s}{j} 2915')
    rows = subprocess.check_output([sys.argv[1]],input='\n'.join(requests)+'\n',text=True)
    lines = iter(rows.splitlines())
    return {w:test(w,lines) for w in words}


def head(f):
    d = val(f)
    if d == len(f):
        return 'clipped'
    assert d % 2 == 0
    return d, f[d]


def compose(row, d, unit):
    n = len(row)
    v = bytes(n)
    for c in reversed(row):
        v = bytes([c])+mul(v, unit, n)[:-1]
    return mul(power(unit, d, n), v, n)


def controls(data, cycle, w, z, expected):
    source, target = data[w], data[z]
    k = source[0][3]
    assert target[0][3] == k
    lines = (Path(__file__).resolve().parents[2]/f'contact{cycle}'/
             ('joint.txt' if cycle==40 else 'witness.txt')).read_text().splitlines()
    units = [bytes(map(int, line.split()[1])) for line in lines if line.startswith('unit ')]
    assert len(units)>=len(expected)
    for unit, goal in zip(units, expected):
        lengths = []
        for a,b,d in zip(source[-1],target[-1],(2268+k,1620,648+k)):
            assert len(unit)==len(a)==len(b)==324-k
            c = compose(a,d,unit)
            sign = -1 if cycle==40 else 1
            lengths.append(next((i for i,t in enumerate(c)
                                 if (d==1620 or (i+d)%3) and
                                 t != b[i]*sign**(i+d)%3),len(c)))
        assert lengths == goal
        print('cycle',cycle,'equal lengths H,R,E',*lengths)


def main():
    if not __debug__:
        raise ValueError('Enable assertions')
    data = batch(list(parents()))
    report = ''.join(' '.join(map(str,v[0]))+'\n' for v in data.values())
    if len(sys.argv) == 3:
        assert report == Path(sys.argv[2]).read_text()
    print('direct parents',len(data),'children',2*len(data),'digest',sha256(report.encode()).hexdigest())
    assert len(data)==768
    counts = Counter()
    keys = defaultdict(set)
    for row,_,_,_,f,_ in data.values():
        if f:
            counts[head(f)] += 1
        keys[(*row[1:3],min(197,row[3]),head(f))].add((row[5],*row[8:]))
    assert all(len(v)==1 for v in keys.values())
    print('F sample',sum(counts.values()),'total keys',len(keys),dict(counts))
    assert len(keys)==51
    print('x s k degree trit | H[2268] | children j=1,2')
    expanded, compressed = {}, {}
    for (x,s,k,first),values in keys.items():
        r,v = (109,0) if first=='clipped' else first
        answer, = values
        expanded[x,s,k,r,v] = answer
        band = max(i for i in (152,188,196,197) if i<=k)
        assert compressed.setdefault((x,s,band,r,v),answer)==answer
    assert len(compressed)==21
    for table in (expanded,compressed):
        if table is compressed:
            print('x s band degree trit | H[2268] | children j=1,2')
        for key,(t,h1,c1,h2,c2) in sorted(table.items()):
            print(*key,'|',t,'|',(h1,c1),(h2,c2))
    triple = ['11111021121','11111021122','11111021221']
    broad = '11111011121'
    short = ['11111012211','11111012212']
    tie = ['12211012211','12211012212']
    prior = ['11122012212','00022221012212','011212012211',
             '21121012212','012212012211']
    data.update(batch([w for w in prior if w not in data]))
    for w in triple+[broad]+short+tie+prior:
        row,aux,ratios,contact,f,_ = data[w]
        print(*row,'EA',*aux,'RS',*ratios,'offset',contact[0],
              'even Q,N trits',*(v if d%2==0 else '-' for d,v in zip(row[6:8],contact[1:])),
              'F',head(f))
    assert len({(data[w][0][1:5],data[w][0][6:8],*data[w][1:4]) for w in triple})==1
    assert len({data[w][0][8:] for w in triple})==3
    assert data[broad][2]==(1620,1,1944,2) and data[broad][0][5:7]==(1,9828)
    assert [head(data[w][4]) for w in triple]==[(108,2),'clipped',(72,1)]
    assert [head(data[w][4]) for w in short]==['clipped',(108,2)]
    assert [head(data[w][4]) for w in tie]==[(108,2),(108,1)]
    assert data[short[0]][4][:108]==data[short[1]][4][:108]
    controls(data,40,*prior[1:3],[[136,136,136]])
    controls(data,41,*prior[3:],[[134,121,121],[6,134,6]])


if __name__ == '__main__':
    main()
