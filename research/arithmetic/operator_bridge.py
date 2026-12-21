"""Exact integer checks and finite-precision suffix search. Python 3.9+, standard library."""
import argparse
from itertools import product
from math import gcd

I = (1, 0, 0, 1)
M = (2, 1, 1, 0)  # silver, acting on (e,d)
T = (1, 2, 0, 1)
SCALE = 2**9 * 3**7


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def adj(x):
    a, b, c, d = x
    return d, -b, -c, a


def det(x):
    a, b, c, d = x
    return a*d-b*c


def normalize(x):
    g = gcd(*x)
    if next(u for u in x if u) < 0:
        g = -g
    return tuple(u//g for u in x)


def canonical(x, modulus):
    """Projective representative over Z/(3^n), using a unit pivot."""
    pivot = next(u for u in x if u % 3)
    scale = pow(pivot, -1, modulus)
    return tuple(u*scale % modulus for u in x)


def block(letter, k):
    # Unreduced matrix from the genuine word laws. G is used only at k>=2.
    assert k >= 1
    s = 2**k
    if letter == 'G':
        assert k >= 2
        return 0, 54*s, 12, 32*(s-1)
    if letter == 'F':
        return 36, 96*(s-1), 0, 54*s
    assert letter == 'E'
    return 18, 108*s-48, 0, 54*s


def suffix(k):
    return mul(block('F', 5), mul(block('F', 2), block('G', k)))


def digits(k):
    return ('0'+'10'*k+'110101') + ('0'+'10'*2+'1101011') + ('0'+'10'*5+'1101011')


steps = {'A': (7, 281, 4, 160), 'B': (7, 1180, 4, 672)}


def action(word, modulus):
    x = I
    for letter in word:
        x = canonical(mul(steps[letter], x), modulus)
    return x


def shortest(target, n, half):
    """Meet in the middle, alternating equal-depth frontiers. Cost is macro count."""
    modulus = 3**n
    if det(target) % 3 == 0:
        raise ValueError('target determinant must be a unit modulo 3')
    left = {I: ''}
    right = {canonical(target, modulus): ''}
    if I in right:
        return ''
    front, back = left, right
    for _ in range(half):
        for forward in (True, False):
            new = {}
            for x, path in (front if forward else back).items():
                for letter, step in steps.items():
                    y = canonical(mul(step if forward else adj(step), x), modulus)
                    if y in (left if forward else right) or y in new:
                        continue
                    if forward and y in right:
                        return path+letter+right[y]
                    if not forward and y in left:
                        return left[y]+letter+path
                    new[y] = path+letter if forward else letter+path
            if forward:
                front = new
                left.update(front)
            else:
                back = new
                right.update(back)
    return None


def orbit(x, n):
    m = 3**n
    e, d = canonical((2, 1), m)
    a, b, c, f = x
    seen = {}
    while (e, d) not in seen:
        seen[e, d] = len(seen)
        e, d = canonical((a*e+b*d, c*e+f*d), m)
    assert (e, d) == canonical((2, 1), m)
    # The pivot is the first unit. Convert to the two standard charts.
    return [(u*pow(v, -1, m) % m if v % 3 else ('inf', v*pow(u, -1, m) % m))
            for u, v in seen]


def group_size(n):
    seen = {I}
    queue = [I]
    for x in queue:
        for z in steps.values():
            y = canonical(mul(z, x), 3**n)
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return len(seen)


def convolution(u, v, size):
    # Ordinary polynomial multiplication in a variable representing Frobenius.
    out = [0]*size
    for i, a in enumerate(u[:size]):
        for j, b in enumerate(v[:size-i]):
            out[i+j] = (out[i+j] + a*b) % 3
    return tuple(out)


def code_checks():
    # g(e)=(1+F)^e modulo F^28. Period 81 is exact.
    size = 28
    one = (1,)+(0,)*(size-1)
    code = [one]
    for _ in range(81):
        code.append(convolution(code[-1], (1, 1), size))
    assert code[-1] == one and len(set(code)) == 81
    assert code[2][:3] == (1, 2, 1)
    for i, j in product(range(81), repeat=2):
        assert convolution(code[i], code[j], size) == code[(i+j) % 81]
    print('Operator exponents mod 81: 6561 products agree below F^28')
    # The plus-two witness modulo 9 acts on all integral slope classes.
    # Check every lift modulo 81, where the action of C has exact period 81.
    a, b, c, d = action('ABBABBBAAA', 81)
    for r in range(81):
        y = ((a*r+b)*pow(c*r+d, -1, 81)) % 81
        assert code[y][:9] == convolution(code[r], code[2], 9)
    print('Encoded plus-two comparison below F^9: all 81 lifts passed')


def check():
    for label, k in [('A', 4), ('B', 6)]:
        assert suffix(k) == tuple(SCALE*v for v in steps[label])
        print(label, len(digits(k)), digits(k), steps[label])
    assert mul(steps['A'], (1, 8, 0, 4)) == steps['B']
    h = normalize(mul(block('E', 1), mul(adj(block('F', 4)), block('E', 2))))
    flip = normalize(mul(block('G', 2), adj(block('F', 2))))
    assert h == (1, 6, 0, 3) and flip == (0, 3, 1, 0)
    assert normalize(mul(h, flip)) == M
    print('Exact formal factorization of silver verified')
    for label, matrix in [('M', M), *steps.items()]:
        print(label, 'cycle mod 9', orbit(matrix, 2))
    assert action('AABAB', 9) == (1, 5, 5, 0)
    assert action('ABBABBBAAA', 9) == T
    for n in range(1, 10):
        expected = 4*3**(n-1)
        for x in (M, *steps.values()):
            assert len(orbit(x, n)) == expected
    print('M, A, B: each visits all projective points at levels 1..9')
    for k in range(2, 56):
        x = normalize(suffix(k))
        expected = k % 18 in (4, 6, 10, 12)
        full = det(x) % 3 != 0 and len(orbit(x, 2)) == 12
        assert full == expected
    print('G_k F_2 F_5: level-two test agrees with the four classes for k=2..55')
    for n in range(1, 4):
        count = group_size(n)
        assert count == 24*27**(n-1)
        print('All maps modulo', 3**n, count)
    code_checks()
    print('target modulus macros digits forward_word')
    for name, target in [('silver', M), ('plus2', T)]:
        for n in range(1, 8):
            word = shortest(target, n, 18)
            assert word is not None and action(word, 3**n) == canonical(target, 3**n)
            print(name, 3**n, len(word), 45*len(word)+4*word.count('B'), word)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--matrix', nargs=4, type=int, metavar=('a', 'b', 'c', 'd'))
    parser.add_argument('--level', type=int, default=3, help='positive n for modulus 3^n')
    parser.add_argument('--half', type=int, default=16, help='search up to twice this number of macros')
    args = parser.parse_args()
    if args.matrix is None:
        check()
    else:
        if args.level < 1 or args.half < 0:
            parser.error('use positive level and nonnegative search depth')
        target = tuple(args.matrix)
        if det(target) % 3 == 0:
            parser.error('determinant must be a unit modulo 3')
        path = shortest(target, args.level, args.half)
        if path is None:
            parser.exit(1, 'Search bound exhausted. No impossibility is inferred.\n')
        assert action(path, 3**args.level) == canonical(target, 3**args.level)
        print('Macros:', path or '(identity)')
        print('Suffix:', ''.join(digits(4 if c == 'A' else 6) for c in path))
