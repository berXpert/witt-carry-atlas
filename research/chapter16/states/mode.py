"""Sparse coefficients strictly below the half-depth boundary over F3."""
def mode(w):
    assert len(w) % 2 and set(w) <= set('12')
    b = int(w[0])
    alpha = 3-b
    a, z = [1], [0]
    for p, q in zip(map(int, w[1::2]), map(int, w[2::2])):
        b = (b-p)%3
        h = [0]+[alpha*((p-q*b*b)*u+q*b*v)%3 for u, v in zip(a, z)]
        a = [(u+i)%3 for u, i in zip(a+[0], h)]
        z = [(v+b*i)%3 for v, i in zip(z+[0], h)]
    return b, a, z


def reading(w):
    b, _, z = mode(w)
    d = 2*3**(len(w)//2)
    j = next((j for j, c in enumerate(z) if c), None)
    m = (5*d-d//3**j)//2 if j else None
    return b, d, m
