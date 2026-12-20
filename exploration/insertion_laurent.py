"""Direct integer-ghost check of the Laurent principal part and constant term."""
from argparse import ArgumentParser
from subprocess import run, PIPE
from overflow08 import require


def series(exe, w, cap):
    data = run([exe], input=f'{w or "-"} {cap} 1\n', text=True,
               stdout=PIPE, check=True).stdout.strip()
    require(len(data) == cap+1 and set(data) <= set('012'), w, cap)
    return [int(a) for a in data]


def multiply(a, b, n):
    return [sum(a[i]*b[k-i] for i in range(k+1)) % 3 for k in range(n+1)]


def laurent(exe, z, b, m):
    x = series(exe, z, 8*m)
    y = series(exe, z+b+b+'0', 8*m)
    require(not any(x[:m]) and x[m] != 0 and any(y), z, b)
    t = next(i for i, a in enumerate(y) if a)
    deficit = 8*m-t
    # Divide after removing the leading powers. Coefficients are ordered
    # from exponent -deficit up to and including the constant.
    power = x[m:m+deficit+1]
    for _ in range(3):
        power = multiply(power, power, deficit)
    require(power[0] == 1, z)
    q = []
    for i in range(deficit+1):
        q.append((y[t+i]-sum(power[i-r]*q[r] for r in range(i))) % 3)
    return q


def chain(exe, seed, b, m, count):
    old = None
    constants = []
    for i in range(count+1):
        z = seed+(b+'0')*i
        q = laurent(exe, z, b, m)
        if old is not None and len(old)-1 < m//2:
            require(q[:-1] == old[:-1] and q[-1] == (old[-1]+int(b)) % 3, z, old, q)
        constants.append(q[-1])
        print(z or '-', b, m, len(q)-1, ''.join(map(str, q)))
        old = q
        m *= 2
    print('constants', constants)


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('--ghost', required=True)
    args = p.parse_args()
    for b in '12':
        chain(args.ghost, '', b, 1, 10)
    for seed, b, m in [('110','1',5), ('120110','1',18), ('1210','2',6)]:
        chain(args.ghost, seed, b, m, 6)
