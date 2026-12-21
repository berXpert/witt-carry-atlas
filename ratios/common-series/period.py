"""Sharp eventual thresholds from the common-series transport calculation."""
from argparse import ArgumentParser


def depth(k, family):
    if k == 1:
        return 216
    return 378 if k % 3 == (1 if family == 'E' else 2) else 324


def transport(k, family):
    m = 6 << k
    return 27 * (m + 12) if family == 'F' and k % 2 == 0 else 18 * m


def order(k, j, family):
    """First relative difference at shift 2*3**j. See period.md for the proof."""
    if family not in ('E', 'F') or k < 1 or j < 0:
        raise ValueError('Expected E or F, k >= 1 and j >= 0')
    if k == 1:
        return 216
    if j == 0:
        return 324
    target = 3**(j+1) * depth(k, family)
    loss = transport(k, family)
    if loss == target:
        assert (family, k, j) == ('F', 4, 1)
        return 2970
    return min(target, loss)


def threshold(j, family):
    """Least k from which the proposed formula holds forever."""
    if j < 1 or family not in ('E','F'):
        raise ValueError('Expected E or F and j >= 1')
    # Only b is undecided. At b-1 both families have L <= 162*(1.75*p+2)
    # < 324*p. At b+1 both have L >= 108*2**(b+1) > 378*p.
    p = 3**(j+1)
    b = (7*p//2).bit_length()-1
    return b if transport(b, family) > p * depth(b, family) else b+1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--levels', type=int, default=10)
    args = parser.parse_args()
    print('j,shift,ordinary,raised,E_start,F_start,uniform_start')
    for j in range(1,args.levels+1):
        e,f = [threshold(j,v) for v in 'EF']
        p = 3**(j+1)
        for v,t in [('E',e),('F',f)]:
            assert order(t-1,j,v) != p*depth(t-1,v)
            assert all(order(k,j,v) == p*depth(k,v) for k in range(t,t+6))
        print(j,2*3**j,324*p,378*p,e,f,max(e,f),sep=',')


if __name__=='__main__':
    main()
