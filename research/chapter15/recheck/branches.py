"""Read both terminal signs from the direct center-one ghost driver."""
from pathlib import Path
import subprocess
import sys


def read(driver, word, cap):
    data = subprocess.check_output([driver, word, '1', str(cap)])
    assert len(data) == cap+2 and data[-1:] == b'\n'
    row = data[:-1]
    assert not row.strip(b'012')
    return row


def order(row):
    for n, c in enumerate(row):
        if n%3 and c != 48:
            return n
    raise ValueError('No derivative survivor inside the window')


def restart_extra(h):
    if h == 1:
        return 8*3**h
    if h%3 == 1:
        return 3**(h+1)+3**((h+2)//3+1)
    return 0


def displacement(h, v):
    B = 2*3**h
    E = restart_extra(h)
    if v == 2:
        if h == 2:
            return 10*B
        if h%3 == 2:
            return 15*B//2 + 9*3**((h+1)//3)
        return 6*B
    if v == 3:
        return E
    if v%3 == 1:
        return 0
    j = v-1 if v%3 == 2 else v-2
    extra = B*3**j + 3*(3*B+E)*3**((j-4)//3)
    return extra if v%3 == 2 else extra - 2*B*3**j


HEADER = 'h v cap p_negative p_positive'


def run(driver):
    if not driver:
        header, *rows = Path(__file__).with_name('branches.txt').read_text().splitlines()
        assert header == HEADER and len(rows) == 33
        cases = iter(rows)
    print(HEADER)
    for h in range(1, 7):
        w = '1'*(2*h)+'2'
        B = 2*3**h
        E = restart_extra(h)
        starts = []
        for v in range(1, min(6, 10-h)+1):
            cap = 48*B if v == 2 else 8*3**(v+h)
            base = w+'1'*(2*v)
            if driver:
                neg = order(read(driver, base+'2', cap))
                pos = order(read(driver, base+'1', cap))
            else:
                H, V, C, neg, pos = map(int, next(cases).split())
                assert (h, v, cap) == (H, V, C)
            if v == 2 and h <= 2:
                assert order(bytes(48+x for x in ghost(base+'1', cap))) == pos
            print(h, v, cap, neg, pos, flush=True)
            assert neg == predict(v+h, h)
            assert pos-neg == displacement(h, v)
            assert pos%3 == neg%3 == 1 and max(pos, neg) <= cap
            starts.append((neg, pos))
        if not driver:
            continue
        if h >= 3:
            x = read(driver, w+'1'*3, 9*B)
            z = read(driver, w+'1'*5, 27*B)
            diff = next(i for i in range(1, 27*B+1)
                        if z[i] != (48 if i%3 else x[i//3]))
            assert diff == 27*B and (z[diff]-x[diff//3])%3 == 2
        y3 = read(driver, w+'1'*8, 150*B)
        assert len(y3)-len(y3.lstrip(b'0')) == 138*B+E
        assert order(y3) == starts[2][1]+54*B


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions')
    path = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(path))
    from derivative.check import ghost, predict
    run(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
