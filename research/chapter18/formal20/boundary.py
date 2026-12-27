"""Check the four boundary coefficients omitted by Delay19.pair at m=27."""
import sys
from subprocess import check_output

if not __debug__:
    raise RuntimeError("enable assertions")


def read(word, precision):
    a, b = check_output([sys.argv[1]], input=f"{word} {precision-1} 2\n",
                        text=True).split()
    assert len(a) == len(b) == precision and set(a+b) <= set("012")
    return list(map(int, a)), list(map(int, b))


def mul(p, q):
    out = [0]*1460
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if i+j >= len(out):
                    break
                out[i+j] += a*b
    return [v % 3 for v in out]


for z in (0, 1):
    w = "0"*z + "211112122"
    p, q = read(w, 650)
    p = p[:488]
    p2 = mul(p, p)
    p3 = mul(p2, p)
    p4 = mul(p3, p)
    p5 = mul(p4, p)
    y = [(a-b) % 3 for a, b in zip(q, p2)]
    y2 = mul(y, y)
    a0 = [(a+b+c-d) % 3 for a, b, c, d in zip(p3, p4, p5, y2)]
    b0 = [(a+b) % 3 for a, b in zip(mul(y2, y), mul(y2, y2))]
    a, b = read(w+"11", 1460)
    da = [(i, (a[i]-a0[i]) % 3) for i in range(974) if a[i] != a0[i]]
    db = [(i, (b[i]-b0[i]) % 3) for i in range(1460) if b[i] != b0[i]]
    print(w, "A corrections", da, "B corrections", db)
    assert da == [] and db == [(1458, 1)]
