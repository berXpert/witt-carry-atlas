"""Check the Paper IV kernel count by direct truncated substitution."""
from itertools import product


def powers(u, last):
    v = [1]+[0]*(len(u)-1)
    yield v
    for _ in range(last):
        v = [sum(u[j]*v[i-j] for j in range(i+1)) % 3 for i in range(len(u))]
        yield v


def test(n):
    rows = [list(powers((1,)+a, n+6)) for a in product(range(3), repeat=n)]
    count = 0
    for I in (1, 2, 4, 5):
        for e in range(n+2):
            free = [d for d in range(1,n+1) if d >= e or (I+d)%3 == 0]
            group = [p for p in rows if all(p[I][d]==0 for d in range(1,e) if (I+d)%3)]
            assert len(group) == 3**len(free)
            for J in range(6):
                for w in range(n+2):
                    checks = [(i,d) for i in range(J,J+w) if i%3
                              for d in range(1,J+w-i) if (i+d)%3]
                    hidden = set(free) - {d for i,d in checks}
                    size = sum(all(p[i][d]==0 for i,d in checks) for p in group)
                    assert size == 3**len(hidden), (I,e,n,J,w)
                    count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print('window counts checked', sum(test(n) for n in range(7)))
