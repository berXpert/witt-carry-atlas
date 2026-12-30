"""Compare the fixed cut-two minors with direct interpolation of saved tables."""
from odd import ROWS, COLS, HERE, det


def main():
    assert __debug__
    for n in range(5, 12):
        path = HERE.parent/'opposite32'/f'{n}.txt'
        table = [int(row.split()[2]) for row in path.read_text().splitlines()]
        assert len(table) == 3**(n-1)
        # Contract all positions from five onward by the quadratic functional.
        stride = 3**(n-5)
        vals = [(-1)**(n-5)*sum(table[i:i+stride]) % 3
                for i in range(0, len(table), stride)]
        # Interpolate the first four digits in lexicographic order.
        for s in (1, 3, 9, 27):
            for offset in range(0, len(vals), 3*s):
                for i in range(offset, offset+s):
                    x, y, z = vals[i:i+3*s:s]
                    vals[i+s], vals[i+2*s] = (z-y) % 3, (-x-y-z) % 3
        m = [[vals[int(a+b, 3)] for b in COLS] for a in ROWS]
        print(n, *(''.join(map(str, row)) for row in m),
              'det 21 and 11', *(det([r[:3]+[r[i]] for r in m]) for i in (3, 4)))
        assert m[0][0] == 0
        if n >= 10:
            assert m[2][0] == (-1)**n % 3


if __name__ == '__main__':
    main()
