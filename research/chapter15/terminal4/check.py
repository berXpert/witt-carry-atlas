"""Compare the signed law to the archive and verify the third-pair seeds."""
import argparse
import subprocess
from law import HERE, contact, signed_offset
from contacts3.check import parts, contact as compare
from derivative.check import upstream, predict, ghost
from recheck.branches import restart_extra
from pathlib import Path


def archive():
    measured = {}
    for name, start in [('ratio3', 8), ('joint4', 8)]:
        for line in (HERE.parent/name/'full.txt').read_text().splitlines()[1:]:
            if line.startswith('k minus'):
                break
            if not line[0].isdigit():
                continue
            fields = line.split()
            k, h = map(int, fields[:2])
            measured[k, h] = tuple(map(int, fields[start:start+2]))
    for k in range(2, 12):
        for h in range(1, k):
            assert contact(h, k-h) == measured[k, h], (k, h)
    print('55 archived digit changes agree, including signs')
    for k in range(2, 101):
        n = [contact(h, k-h)[0] for h in range(1, k)]
        assert max(n) == n[-1] and n.count(n[-1]) == 1
    print('4950 formula evaluations through level 100, unique maximum at v=1')


def seeds(driver, independent):
    def row(word, cap):
        data = subprocess.check_output([driver.resolve(), word, '1', str(cap)])
        assert len(data) == cap+2 and data.endswith(b'\n')
        assert not data[:-1].strip(b'012') and not data[1:-1:2].strip(b'0')
        u = data[:-1].translate(bytes(i%3 for i in range(256)))
        if independent:
            assert u == bytes(ghost(word, cap))
        return u

    print('h cap_Y2 cap_plus cap_minus cap_Y3 p_plus p_minus m eta sigma u rho')
    for h in range(1, 5):
        B, a, E = 2*3**h, upstream(h), restart_extra(h)
        w = '1'*(2*h)+'2'+'1'*6
        m, eta = signed_offset(h, 3)
        p = predict(h+3, h)
        sigma = 1 if h in (1, 3) else -1
        rho = -sigma*eta
        u = -1 if h == 1 else rho
        y = row(w, a+49*B)
        assert not any(y[1:36*B]) and y[36*B] == 1
        assert not any(y[1:a+49*B:3]) and not any(y[2:a+49*B:3])
        plus = row(w+'1', p+E+m)
        minus = row(w+'2', p+m)
        for x, i in [(plus, p+E), (minus, p)]:
            assert not any(x[1:i:3]) and not any(x[2:i:3]) and x[i]
            assert x[54*B] == 2 and not any(x[1:54*B])
        assert plus[p+E] == u%3 and minus[p] == (u*sigma)%3
        assert compare(parts(plus, p+E), parts(minus, p)) == m*eta
        high = row(w+'11', 138*B+E)
        assert not any(high[1:-1]) and high[-1] == sigma%3
        print(h, len(y)-1, len(plus)-1, len(minus)-1, len(high)-1,
              p+E, p, m, eta, sigma, u, rho, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--driver', type=Path)
    parser.add_argument('--compare', action='store_true')
    args = parser.parse_args()
    if args.driver:
        seeds(args.driver, args.compare)
    else:
        archive()
