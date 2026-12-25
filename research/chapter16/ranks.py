"""Ternary Witt responses and exact row elimination. Python 3.10+."""


def cube(f, modulus, limit):
    # No base-2^64 carries in the tested range.
    assert len(f)**2 * modulus**3 < 2**64
    x = int.from_bytes(b''.join(v.to_bytes(8,'little') for v in f),'little')
    data = (x**3).to_bytes(8*(3*len(f)-2),'little')
    return [int.from_bytes(data[i:i+8],'little') % modulus for i in range(0,min(len(data),8*limit),8)]


def responses(n, limit=100000):
    m = 3**(n+2)
    def extend(w, powers):
        j = len(w)+1
        powers = [cube(f,m,limit) for f in powers]
        # Nonconstant ghost coefficients. The top t^(3^j) cancels.
        h = [0]*min(3**j,limit)
        for i,f in enumerate(powers):
            for k in range(1,min(len(f),len(h))):
                h[k] -= 3**i*f[k]
        assert all(v % 3**j == 0 for v in h)
        a = [(v//3**j) % m for v in h]
        if len(w)==n:
            yield bytes(v%3 for v in a)
        else:
            for b in range(3):
                a[0]=b
                yield from extend(w+(b,),powers+[a])
    return list(extend((),[[1,1]]))


def add(a,b,c,d):
    # Disjoint masks for residues 1 and 2.
    z, w = ~(a|b), ~(c|d)
    return (a&w)|(c&z)|(b&d), (b&w)|(d&z)|(a&c)


def pivots(table, cut, mode):
    width = len(table)//3**cut
    basis = {}
    for i in range(0,len(table),width):
        row = bytes(v for col in zip(*table[i:i+width]) for v in col)
        if mode in ("indicator","binary"):
            row = b''.join((b'100',b'010',b'001')[v] for v in row)
            row = bytes(v-48 for v in row)
        a,b = (int.from_bytes(bytes(v==x for v in row),'little') for x in (1,2))
        while a|b:
            bit = (a|b)&-(a|b)
            if b&bit:
                a,b = b,a
            if bit not in basis:
                basis[bit]=(a,b)
                break
            c,d=basis[bit]
            if mode=='binary':
                a ^= c
            else:
                a,b=add(a,b,d,c)
    scale = 8*width*(1 if mode=='numeric' else 3)
    return sorted((x.bit_length()-1)//scale for x in basis)


if __name__ == '__main__':
    print('n cut rows numeric3 indicator3 indicator2 N_numeric3 N_indicator3 N_indicator2 distinct_N')
    for n in range(1,7):
        table=responses(n,3**n+15)
        for cut in range(1,n+1):
            a,b,c=[pivots(table,cut,key) for key in ('numeric','indicator','binary')]
            size=3**cut
            width=len(table)//size
            distinct=next(k for k in range(1,len(table[0])+1)
                          if len({b''.join(f[:k] for f in table[i:i+width])
                                  for i in range(0,len(table),width)})==size)
            print(n,cut,size,len(a),len(b),len(c),*[max(p)+1 if len(p)==size else "-" for p in (a,b,c)],distinct)
        if n==6:
            order=lambda f: next(i for i,x in enumerate(f) if x)
            edges={}
            for i in range(0,len(table),3):
                p,m=map(order,table[i+1:i+3])
                if p!=m and {p,m} <= {16,24,28}:
                    edges.setdefault((p,m),i//3)
            assert len(edges)==6
            print('cycle (child orders, prefix as base-10 index)', sorted(edges.items()))
