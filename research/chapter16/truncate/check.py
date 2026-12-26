from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

def build(scan, path):
    src=scan.read_text()
    src=src[:src.index('    const P& a=s[0]')] + """
    for(auto c:s[0]) cout<<char('0'+c%3);
    cout<<'\\n';
    out[w].d=1;
}
""" +src[src.index('int main('):]
    src=src.replace('cap=128','cap=(n<=7 ? 3*p3[n] : 512)').replace('for(auto r:out)','if(false) for(auto r:out)')
    (path/'gen.cpp').write_text(src)
    subprocess.run(['g++','-std=c++17','-O3',str(path/'gen.cpp'),'-lgmpxx','-lgmp','-o',str(path/'gen')],check=True)


def pack(values):
    a = b = 0
    for x in values:
        a = 2*a + (x == 1)
        b = 2*b + (x == 2)
    return a, b


def eliminate(v, basis, degree=0):
    """Insert a column or query its first span membership (degree=0)."""
    a, b = v
    last = 0
    while a | b:
        i = (a | b).bit_length()-1
        if b >> i:
            a, b = b, a
        if i not in basis:
            assert degree
            basis[i] = (a, b, degree)
            return
        # Add negative pivot column. Masks z,t mark zeros.
        d, c, j = basis[i]
        last = max(last, j)
        z, t = ~(a | b), ~(c | d)
        a, b = (a&t)|(c&z)|(b&d), (b&t)|(d&z)|(a&c)
    return last


def run(n, rows, folder):
    N = 3**n
    with (folder/f'atlas{n}').open() as f:
        orders = [tuple(map(int, line.split())) for line in f]
    assert len(rows) == len(orders) == N
    for row, (d,e,p,q) in zip(rows, orders):
        assert next(i for i,c in enumerate(row) if c != 48) == d
        assert (2*d == e) == (p != q)
    tie = [int(p!=q) for d,e,p,q in orders]
    sign = [((p>q)-(p<q)) % 3 for d,e,p,q in orders]
    pair = [(p,q) for d,e,p,q in orders]
    indices = sorted(range(N), key=lambda i: rows[i][2:])
    thresholds = [0]*4
    for i,j in zip(indices, indices[1:]):
        k = next(k for k,(a,b) in enumerate(zip(rows[i], rows[j])) if k >= 2 and a != b)
        for l,x in enumerate((tie, sign, pair, range(N))):
            if x[i] != x[j]:
                thresholds[l] = max(thresholds[l], k)
    print(n, 'single', *thresholds, flush=True)
    if n > 7:
        return
    for constant in (False, True):
        basis = {}
        if constant:
            eliminate(pack([1]*N), basis, 1)
        for k,col in enumerate(zip(*rows)):
            if k >= 2:
                eliminate(pack(c-48 for c in col), basis, k)
                if len(basis) == N:
                    break
        assert len(basis) == N
        joint = max(eliminate(pack(int(x==v) for x in pair), basis) for v in set(pair))
        print(n, 'affine' if constant else 'linear', eliminate(pack(tie), basis),
              eliminate(pack(sign), basis), joint, k, flush=True)


def main(scan, folder):
    with TemporaryDirectory() as tmp:
        build(scan, Path(tmp))
        for n in range(1,11):
            rows = subprocess.check_output([str(Path(tmp)/'gen'), str(n)]).splitlines()
            run(n, rows, folder)


if __name__ == '__main__':
    main(Path(__file__).resolve().parents[1]/'ancestry/scan.cpp', Path(sys.argv[1]))
