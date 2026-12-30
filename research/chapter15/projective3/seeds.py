"""Short runs at either terminal sign and the exceptional h=4 contact."""
import argparse
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from derivative.check import predict, ghost
from recheck.branches import displacement


def quotient(args, word, p, n):
    cap = p+4+6*(n-1)
    data = subprocess.check_output([args.driver.resolve(), word, '1', str(cap)])
    assert len(data) == cap+2 and data.endswith(b'\n')
    a = data[:-1]
    assert not a.strip(b'012') and not a[1::2].strip(b'0')
    if args.compare:
        assert a == bytes(48+t for t in ghost(word, cap))
    assert p%6 == 4 and a[p]%3
    assert not a[1:p:3].strip(b'0') and not a[2:p:3].strip(b'0')
    P, Q = a[p::6], a[p+4::6]
    assert len(P) == len(Q) == n
    F = []
    for j, u in enumerate(Q):
        F.append((u-sum(t*P[j-i] for i, t in enumerate(F)))*P[0]%3)
    print(word, p, cap, ''.join(map(str, F)), flush=True)
    return F


def main(args):
    print('word p cap quotient')
    left = []
    for h in range(1, 5):
        for v in range(1, 4):
            for digit in '21':
                word = '1'*(2*h)+'2'+'1'*(2*v)+digit
                p = predict(h+v, h) + (displacement(h, v) if digit == '1' else 0)
                f = quotient(args, word, p, 29 if h == 4 else 3)
                if h == 4:
                    left.append(f)
                first = next(i for i, t in enumerate(f) if t)
                head = (first+1, f[first])
                h1 = (3, 2) if v == 3 and digit == '1' else (1, 1)
                assert head == [h1, (2, 1), (1, 2), (3, 1)][h-1]
    right = quotient(args, '1'*10+'2112', predict(6, 5), 29)
    for f in left:
        assert f[:28] == right[:28] and (f[28]-right[28])%3 == 1


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    parser.add_argument('--compare', action='store_true', help='also check every trit by integer ghosts')
    main(parser.parse_args())
