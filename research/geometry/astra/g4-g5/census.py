"""Direct two-center census. Use the driver at 2ec586d with assertions enabled."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from subprocess import check_output
import hashlib
import sys


def trits(driver, word, center, cap):
    out = check_output([driver, word, str(center), str(cap)])
    assert len(out) == cap+2 and out.endswith(b'\n') and not out[:-1].strip(b'012')
    return out[:-1]


def lead(row):
    d = len(row)-len(row.lstrip(b'0'))
    if d == len(row):
        return None
    assert d > 0
    return d, 1 if row[d] == 49 else -1


def boundary(length):
    if length % 2:
        return 2*3**(length//2)
    return 4*3**(length//2-1)


def coefficient(run):
    return -run[0] if len(run)%2 else run[0]-sum(run[1::2])


def signed(x):
    return (x+1)%3-1


def compare(job):
    driver, a, b = job
    w = '1'*a+'2'+'1'*b+'2'
    origin = [1]*a+[-1]+[1]*b+[-1]
    left, right = [1]+[-1]*a, [1]*b+[-1]
    w0 = boundary(len(origin))
    w1 = boundary(len(left))*boundary(len(right))
    assert w0 <= w1
    # Measure through the centered boundary, including its last trit.
    rows = [trits(driver,w,c,w1) for c in (0,1)]
    x, y = map(lead,rows)
    first = signed(coefficient(origin))
    last = signed(coefficient(left)**2 * coefficient(right))
    if first:
        assert x == (w0,first), (w,x,w0,first)
    else:
        assert x is None or x[0] > w0
    assert y == ((w1,last) if last else None), (w,y,w1,last)
    assert x or y
    d0,d1 = (pair[0] if pair else w1+1 for pair in (x,y))
    relation = '<' if d0 < d1 else '>' if d0 > d1 else '='
    if a%2 or b%2:
        assert relation == '<', (w,x,y)
    else:
        residue = (a+b)//2 + int(a > 0)
        assert relation == ('=' if residue%3 else '>'), (w,x,y)
        assert first == signed(-residue) and y == (w1,1 if b == 0 else -1)
    same = relation == '=' and x[1] == y[1]
    return relation, same, rows


def main(driver, total=20, workers=2):
    counts = Counter()
    digest = hashlib.sha256()
    print('a+b   <   =   >   equal with matching signs    inclusive cap(s)', flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for n in range(total+1):
            shell = Counter()
            limits = set()
            for rel, same, rows in pool.map(compare, [(driver,a,n-a) for a in range(n+1)]):
                shell[rel] += 1
                shell['same'] += same
                for row in rows:
                    limits.add(len(row)-1)
                    counts['trits'] += len(row)
                    digest.update(row)
            if n%2 == 0:
                k = n//2
                assert shell['='] == (k,k+1,1)[k%3]
                assert shell['same'] == (max(0,k-1),2,0)[k%3]
            counts.update(shell)
            print(n, shell['<'], shell['='], shell['>'], shell['same'], sorted(limits), flush=True)
    print('Total',sum(counts[r] for r in '<=>'),dict(counts))
    print('SHA256',digest.hexdigest())


if __name__ == '__main__':
    main(sys.argv[1], *map(int,sys.argv[2:]))
