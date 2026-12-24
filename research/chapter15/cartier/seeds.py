"""Small integral ghost seeds for the origin proof, without packing."""


def jet(word, cap=145):
    top = len(word)+1
    modulus = 3**(top+1)

    def mul(a, b):
        out = [0]*(cap+1)
        for i, x in enumerate(a):
            if x:
                for j in range(cap+1-i):
                    out[i+j] += x*b[j]
        return [c % modulus for c in out]

    powers = [[1, 1]+[0]*(cap-1)]
    scalar = 1
    for n, digit in enumerate(word+'0', 1):
        q = 3**n
        scalar += (0, 1, -1)[int(digit)]*q
        powers = [mul(mul(a, a), a) for a in powers]
        row = []
        for i in range(cap+1):
            delta = (i == q)+(scalar if i == 0 else 0)
            delta -= sum(3**j*a[i] for j, a in enumerate(powers))
            value, remainder = divmod(delta, q)
            if remainder:
                raise ArithmeticError((n, i))
            row.append(value % 3)
        powers.append(row)
    return powers[-1]


def read(word):
    u = jet(word)
    d = next(i for i, x in enumerate(u) if x)
    p = next(i for i, x in enumerate(u) if x and i % 3)
    if p+5 >= len(u):
        raise ValueError('inadequate seed precision')
    c = next(i for i in range(3, len(u)-1, 3) if u[i-1] != u[i+1])
    return d, p, c-p, ''.join(map(str, u[p:p+6]))


if __name__ == '__main__':
    for h, (d, p, gap) in enumerate([(137, 83, 4), (126, 80, 4),
                                      (126, 86, 1), (137, 83, 1)], 1):
        w = '1'*(2*h)+'2'+'1'*(2*(4-h))
        x, y = read(w[:7]), read(w[:8])
        if x[:3] != (54, p, gap) or y[:3] != (d, p+54, gap):
            raise ValueError((w, x, y))
        print(w[:8], 'X4', *x, 'Y4', *y)
        if h <= 2:
            final = read(w[:7]+'2')
            if final[:3] != (108, p+54, gap):
                raise ValueError((w, final))
            print(w[:7]+'2', 'final', *final)
