"""Test two frozen predictions at level twelve by cross multiplication."""
import argparse
import hashlib
from pathlib import Path
import subprocess
from law import contact
from derivative.check import predict
from recheck.branches import displacement


def packed(row, i, n):
    # 4*n bounds each coefficient. The slots hold 32 bits.
    assert 4*n < 2**32
    digits = row[i:i+6*n:6]
    assert len(digits) == n
    buf = bytearray(4*n)
    buf[::4] = digits.translate(bytes(t%3 for t in range(256)))
    return int.from_bytes(buf, 'little')


def trial(args, h):
    v = 12-h
    n, sign = contact(h, v)
    m = 6*n-2
    sections = []
    for b in (1, 2):
        word = '1'*(2*h)+'2'+'1'*(2*v)+str(b)
        p = predict(12, h)+(displacement(h, v) if b == 1 else 0)
        cap = p+m
        if args.raw:
            data = (args.raw/f'h{h}b{b}').read_bytes()
        else:
            data = subprocess.check_output([args.driver.resolve(), word, '1', str(cap)])
            if args.save:
                (args.save/f'h{h}b{b}').write_bytes(data)
        row = data[:-1]
        assert data.endswith(b'\n') and len(row) == cap+1
        assert not row.strip(b'012') and not row[1::2].strip(b'0')
        assert p%6 == 4 and row[p]%3 and not row[1:p:3].strip(b'0') and not row[2:p:3].strip(b'0')
        sections.append((packed(row, p, n), packed(row, p+4, n), row[p]%3))
        print(h, b, p, cap, hashlib.sha256(row).hexdigest(), flush=True)
    (a, b, x), (c, d, y) = sections
    u, w = (b*c).to_bytes(8*n, 'little'), (a*d).to_bytes(8*n, 'little')
    for i in range(n):
        j = 4*i
        delta = (sum(u[j:j+4])-sum(w[j:j+4]))*x*y % 3
        if delta:
            assert (i+1, delta) == (n, sign)
            print('first difference', i+1, delta, flush=True)
            return
    raise ValueError('no difference in window')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument('--raw', type=Path)
    src.add_argument('--driver', type=Path)
    parser.add_argument('--save', type=Path)
    parser.add_argument('--h', type=int, choices=(1, 11))
    args = parser.parse_args()
    for h in ([args.h] if args.h else [1, 11]):
        trial(args, h)
