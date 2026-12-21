"""Check the seeds and polynomial expansion. Optionally check full windows via GMP."""
from argparse import ArgumentParser
from math import comb
from pathlib import Path
from subprocess import check_output


def convolution(a, b, modulus):
    out = [0] * len(a)
    for i, u in enumerate(a):
        if u:
            for j in range(len(a) - i):
                out[i+j] += u*b[j]
    return [c % modulus for c in out]


def seed_coordinates(word, cap):
    """Compute the last two readouts by solving lifted ghost equations.

    Use balanced input digits, fixed modulus 3^(last+1), and ordinary
    coefficient arrays inclusive of cap. Re-lift each recovered digit mod 3.
    """
    digits = [1] + [1 if c == '1' else -1 for c in word] + [0, 0]
    last = len(digits) - 1
    mod = 3**(last+1)
    powers = [[2, 1] + [0]*(cap-1)]
    for i in range(1, last+1):
        p = 3**i
        # (1+s)^p + the ghost of the balanced constant input
        residual = [comb(p, j) % mod for j in range(cap+1)]
        residual[0] += sum(3**j * digits[j] for j in range(i+1))
        for j, a in enumerate(powers):
            powers[j] = convolution(convolution(a, a, mod), a, mod)
            for h, c in enumerate(powers[j]):
                residual[h] -= 3**j*c
        assert all(c % p == 0 for c in residual)
        readout = [(c//p) % 3 for c in residual]
        if i == last-1:
            first = readout
        powers.append(readout)
    return first, [(v-u) % 3 for u, v in zip(first, readout)]


def support(a):
    return {i: v for i, v in enumerate(a) if v}


def discrepancy(a, b):
    d = b.copy()
    for i in range((len(d)+2)//3):
        d[3*i] = (d[3*i] - a[i]) % 3
    return d


def expansion():
    """F3[x,y] with weights 2,5. Discard only weights >=137."""
    def multiply(f, g):
        out = {}
        for (a, b), u in f.items():
            for (c, d), v in g.items():
                key = a+c, b+d
                if 2*key[0]+5*key[1] < 137:
                    out[key] = (out.get(key, 0) + u*v) % 3
        return {k: v for k, v in out.items() if v}

    def step(f, g, fifth=False):
        cube = multiply(multiply(f, f), f)
        out = cube.copy()
        fourth = multiply(cube, f)
        corrections = [(1, multiply(g, g)), (-1, fourth)]
        if fifth:
            corrections.append((1, multiply(fourth, f)))
        for sign, terms in corrections:
            for k, v in terms.items():
                out[k] = (out.get(k, 0) + sign*v) % 3
        return {k: v for k, v in out.items() if v}

    x, y = {(1, 0): 1}, {(0, 1): 1}
    for _ in range(3):
        x = step(x, y, fifth=True)
        y = step(y, x)
    assert y == {(60, 3): 1, (45, 9): 1, (0, 27): 1}
    print('Weight <137, surviving (x power, y power, coefficient):',
          sorted((*key, c) for key, c in y.items()))


def advance(u, cutoff):
    """Combine the three signed Frobenius powers, with collisions, strictly below cutoff."""
    out = {}
    for i, c in u.items():
        for exponent in (3, 9, 27):
            j = i*exponent
            if j < cutoff:
                out[j] = (out.get(j, 0) + (-c if exponent == 9 else c)) % 3
    return {j: c for j, c in out.items() if c}


def local(driver, word, cap):
    line = check_output([driver], input=f'{word} {cap}\n', text=True)
    _, _, a, b = line.split()
    assert len(a) == len(b) == cap+1
    return list(map(int, a)), list(map(int, b))


def normalized(driver, k, cutoff):
    offset = 9*3**k
    r = discrepancy(*local(driver, '1'*(2*k)+'2', offset+cutoff-1))
    assert not any(r[:offset])
    return support(r[offset:])


def compare(driver, forecast):
    # Check the whole helper congruence, including the zero coefficients.
    for i in (4, 7):
        p = 3**i
        cap = (137*81-1) if i == 7 else 7*p-1
        a, _ = local(driver, '1'*(2*i+1), cap)
        assert a[0] == 1 and not any(a[1:5*p])
        v = support(a[5*p:])
        if i == 4:
            initial = v
        else:
            assert advance(initial, 162) == v
            print('Helper 4 -> 7, shifts <162:', sorted(v.items()))

    u5 = normalized(driver, 5, 486)
    u8 = normalized(driver, 8, 486)
    assert advance(u5, 486) == u8
    assert u5[27] == u5[81] == 1 and 243 not in u8  # the two signs cancel
    print('Discrepancy 5 -> 8, shifts <486:', sorted(u8.items()))
    # 65536 slots give 6487 normalized coefficients at k=8.
    # Only 4374 are needed to predict all shifts below 13122.
    full = normalized(driver, 8, 4374)
    print('Scaled profile j=2, coefficient at exponent 3:', full.get(243, 0))
    predicted = advance(full, 13122)
    if forecast:
        lines = ['shift,degree,residue']
        for j, c in sorted(predicted.items()):
            lines.append(f'{j},{9*3**11+j},{c}')
        forecast.write_text('\n'.join(lines)+'\n', encoding='utf-8')
    assert min(predicted) == 243 and predicted[243] == 1
    print('Predicted 8 -> 11, shifts <13122, count:', len(predicted))
    print('First predicted (shift, residue):', sorted(predicted.items())[:12])


def main():
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--driver', help='executable built from geometry/three_points.cpp')
    parser.add_argument('--forecast', type=Path, help='save the predicted nonzero rows at k=11')
    args = parser.parse_args()
    if args.forecast and not args.driver:
        parser.error('--forecast needs --driver')
    a, b = seed_coordinates('11112', 90)
    assert support(discrepancy(a, b)) == {90: 1}
    a, _ = seed_coordinates('1'*9, 414)
    assert support(a) == {0: 1, 414: 2}
    print('Integer ghosts: R_2 through 90 = s^90, b_4 through 414 = -s^414')
    expansion()
    if args.driver:
        compare(args.driver, args.forecast)


if __name__ == '__main__':
    main()
