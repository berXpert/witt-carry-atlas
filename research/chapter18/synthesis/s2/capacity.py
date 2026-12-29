"""D13 direction obstruction by capacity. No D13 code or completion tables."""
import sys
from itertools import product
from pathlib import Path
import numpy as np

if not __debug__:
    raise RuntimeError('enable assertions')
root = Path(__file__).resolve().parents[2] / 'duality'
suffixes = ['1211111121222', '1211112121222', '2122221212111', '2122222212111']


def measurement(a, b, p, q):
    # Last pair from scale 243. Pack a polynomial as base 2^24 digits.
    # The largest input digit is 6 in Y. Each product digit is at most 36*1305.
    n = 1305
    def pack(v):
        return sum(int(c) << (24*i) for i, c in enumerate(v))

    def reduce(v):
        digits = v.to_bytes((v.bit_length()+7)//8, 'little').ljust(3*n, b'\0')
        return [int.from_bytes(digits[i:i+3], 'little') % 3 for i in range(0, 3*n, 3)]

    def times(u, v):
        return pack(reduce(u*v))

    def frobenius(u):
        return sum(
            c << (72*i) for i, c in enumerate(reduce(u)[:435]))

    A, B = pack(a), pack(b)
    Y = B + (3-p)*times(A,A)
    cube = frobenius(A)
    A4 = times(cube,A)
    X = cube + ((p*A4 + (3-q)*times(Y,Y)) << (24*486)) + (times(A4,A) << (24*972))
    W = frobenius(Y)
    Z = W + ((q*times(W,Y)) << (24*972))
    # All packed digits in products stay below 2^24 even before reduction.
    X = pack(reduce(X))
    assert reduce(Z)[0] == int(a[0])
    E = reduce(int(a[0])*Z + 2*times(X,X))
    E[::3] = [0]*435
    return E


def main(path):
    data = []
    with open(path) as f:
        for z in range(258):
            for w in suffixes:
                idx, name, a, b = next(f).split()
                assert (int(idx), name, len(a), len(b)) == (z, w, 972, 972)
                if z>=14:
                    data.append(measurement(a, b, int(w[-2]), int(w[-1])))
    E = np.array(data, dtype=np.int32).reshape(244,4,1305)
    for filename in ['orbit12/weights.txt', 'orbit13/gram.txt', 'orbit13/relaxed.txt']:
        weights = [int(s) for s in (root/filename).read_text().split()]
        W = np.array([[v//(3**i)%3 for i in range(5)]
                      for v in weights], dtype=np.int32)
        D = E @ W % 3
        assert all(len(set(map(tuple,D[23:,w])))==220 for w in range(4))
        histogram = [0]*5
        # Work in uncentered coordinates. Both signs of every line are tested.
        for a in product(range(3),repeat=5):
            if not any(a):
                continue
            v = D @ a % 3
            counts = np.array([(v==t).sum(axis=0) for t in range(3)])
            for z in (252,255):
                j = z-14
                for t in range(3):
                    counts[t] -= (v[j-1]==t) & (v[j]==t)
            histogram[int((counts.max(axis=0)<=81).sum())] += 1
        assert sum(histogram)==242 and not histogram[4] and all(h%2==0 for h in histogram)
        print(filename, 'directions within capacity on 0..4 suffixes', [h//2 for h in histogram])


if __name__ == '__main__':
    main(sys.argv[1])
