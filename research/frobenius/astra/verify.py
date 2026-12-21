"""Independent small ghosts, full comparisons and nearby families."""
from itertools import product
from subprocess import check_output
import sys

from sparse import seed, advance


def mul(a, b, m):
    c = [0]*len(a)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:len(a)-i]):
                c[i+j] += x*y
    return [x % m for x in c]


def ghost(word, cap):
    """Original sum at 1+s, using balanced input trits and a fixed modulus."""
    m = 3**(len(word)+1)
    t = [1, 1] + [0]*(cap-1)
    powers = [[2, 1] + [0]*(cap-1)]
    scalar = 1
    for i, d in enumerate(word, 1):
        q = 3**i
        scalar += q * (int(d) if d != '2' else -1)
        t = mul(mul(t, t, m), t, m)
        powers = [mul(mul(a, a, m), a, m) for a in powers]
        r = [x - sum(y*3**j for j, y in enumerate(col))
             for x, col in zip(t, zip(*powers))]
        r[0] += scalar
        assert all(x % q == 0 for x in r)
        row = [x//q % 3 for x in r]
        powers.append(row)
        yield row


def lead(a):
    return next((str(i) + ('+' if c == 1 else '-') for i, c in enumerate(a)
                 if c), f'>{len(a)-1}')


def triple(a, b):
    delta = [(c - (a[i//3] if i % 3 == 0 else 0)) % 3
             for i, c in enumerate(b)]
    return [lead(p) for p in (a, b, delta)]


def base():
    x, y = list(ghost('111111', 54))[-2:]
    assert x[0] == y[0] == 2
    x[0] = y[0] = 0
    assert {i: v for i, v in enumerate(x[:37]) if v} == {
        18: 2, 24: 2, 28: 1, 30: 1, 34: 1, 36: 2}
    assert {i: v for i, v in enumerate(y) if v} == {
        36: 1, 42: 2, 46: 1, 48: 2, 52: 2, 54: 2}
    assert [(v-u) % 3 for v, u in zip(y, mul(x, x, 3))] == [0]*54+[2]
    for word, cap, expected in [('00', 18, ['>18', '18+', '18+']),
                                ('11112', 90, ['18-', '54-', '90+']),
                                ('1112', 56, ['18-', '54-', '56-'])]:
        a, z = list(ghost(word+'00', cap))[-2:]
        assert triple(a, [(v-u) % 3 for u, v in zip(a, z)]) == expected
    print('Schoolbook ghost checks passed for the seed and both small contacts.')


def compare(driver, atlas):
    words = [''.join(d) for n in range(1, 6) for d in product('012', repeat=n)]
    jobs = ''.join(f'{w} {3**(len(w)+2)-1}\n' for w in words)
    def lines(path):
        out = check_output([path], text=True, input=jobs).splitlines()
        assert len(out) == len(words)
        return out
    for w, actual, old in zip(words, lines(driver), lines(atlas)):
        a, b = [list(map(int, p)) for p in old.split()[2:]]
        assert actual.split() == [w, str(len(a)-1)] + triple(a, b), w
    print(len(words), 'nonempty words through length five agree with the Atlas driver at 1.')
    for k in range(1, 8):
        q = 3**k
        margin = q//3
        x, y = seed(driver, k, margin)
        assert advance(x, y, q, margin) == seed(driver, k+1, margin), k
    print('All retained coefficients agree with fresh ghosts on steps 1 to 7.')


def nearby(driver):
    suffixes = ('2', '12', '0', '00', '20', '21', '22')
    jobs = [(k, suffix) for k in range(9) for suffix in suffixes]
    data = ''.join(f'{"1"*(2*k)+suffix} {20*3**k}\n' for k, suffix in jobs)
    rows = check_output([driver], input=data, text=True).splitlines()
    assert len(rows) == len(jobs)
    print('k suffix cap A B B-A^3')
    for (k, suffix), row in zip(jobs, rows):
        word, cap, a, b, delta = row.split()
        assert word == '1'*(2*k)+suffix
        q = 3**k
        if suffix == '2':
            assert [a, b] == [f'{2*q}-', f'{6*q}-']
            assert delta == [f'{8*q}-', f'{8*q}+', f'{9*q+3**((k+4)//3)}+'][k % 3]
        if suffix == '12':
            expected = (f'{14*q}+' if k % 3 != 1 else '56-' if k == 1
                        else f'{16*q+2*3**((k+2)//3)}+')
            assert delta == expected
        if suffix == '00':
            expected = (f'{14*q}+' if k % 3 else '18+' if k == 0
                        else f'{16*q+2*3**((k+3)//3)}+')
            assert delta == expected
        if suffix == '20':
            assert (b, delta) == (f'{10*q}+', f'{6*q}+')
        if suffix in ('0', '21', '22'):
            assert delta == {'0': f'{6*q}-', '21': f'{8*q}+', '22': f'{8*q}-'}[suffix]
        print(k, suffix, cap, a, b, delta)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    base()
    if len(sys.argv) > 1:
        compare(*sys.argv[1:])
        nearby(sys.argv[1])
