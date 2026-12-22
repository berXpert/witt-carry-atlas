"""Verify the predicted signs and equality decision with fresh local ghosts."""
import subprocess
import sys

def prediction(a, b):
    """Return a common cap, then both signed degrees. None means beyond the cap."""
    n = a+b
    if n % 2:
        cap = 2*3**((n+1)//2)
        return cap, cap if a == 0 else -cap, None
    m = n//2+1
    q = 3**(m-1)

    def term(c, d):
        return (None, d, -d)[c % 3]

    if a % 2 == 0:
        return 4*q, term(1-m if a == 0 else -m, 4*q), (4*q if b == 0 else -4*q)
    h = (a+1)//2
    cap = 16*q//3
    origin = term(5-m, 4*q) or term(h, 14*q//3) or -(5*q+2*3**((m-2)//3))
    one = term((1+h)**2*(h-m), cap)
    return cap, origin, one

def read(word, c, cap):
    data = subprocess.check_output([sys.argv[1], word, str(c), str(cap)]).rstrip(b"\n")
    assert len(data) == cap+1 and not data.strip(b"012")
    k = len(data)-len(data.lstrip(b"0"))
    if k == len(data):
        return None
    assert k
    return k if data[k] == 49 else -k

count = equal = trits = 0
for n in range(17):
    for a in range(n+1):
        b = n-a
        word = "1"*a+"2"+"1"*b+"2"
        cap, zero, one = prediction(a, b)
        got = tuple(read(word, c, cap) for c in (0, 1))
        assert got == (zero, one) and got != (None, None), (a, b, cap, got, zero, one)
        match = all(got) and abs(got[0]) == abs(got[1])
        assert match == (a%2 == b%2 == 0 and (n//2 + int(a > 0)) % 3 != 0)
        count += 1
        trits += 2*(cap+1)
        equal += match
    print(n, count, equal, trits, flush=True)
