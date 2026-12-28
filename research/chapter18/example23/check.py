"""Check both sides of the width-six boundary with integer ghosts."""
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

words = ('22111211212', '22112112111')


def read(w, cap):
    lines = check_output([sys.argv[1]], text=True, input=f'{w} {cap} 2\n').split()
    a, b = map(lambda line: list(map(int, line)), lines)
    assert len(a) == len(b) == cap+1
    return a, b


def child(w, m, s):
    cap = 5*m+6
    A, B = read(w, cap)
    assert A[:2*m] == [0]*(2*m) and A[2*m] == 1
    assert B[:4*m] == [0]*(4*m) and B[4*m] == s%3
    E = [(s*B[i]-sum(A[j]*A[i-j] for j in range(2*m,i-2*m+1)))%3
         for i in range(4*m,cap+1)]
    assert not any(E[:m])
    return [(s*a)%3 for a in A[:3*m]], E[m:]


def history(w):
    Y = read(w[:-1], 407)[0]
    P = read(w+'2', 1217)[0]
    src = child(w, 243, 1)
    dst = child(w+'22', 729, -1)
    print(w, Y[405:], P[1215:], src[1], dst[1])
    return Y, P, src, dst


Y, P, src, dst = history(words[0])
Z, Q, other, target = history(words[1])
assert src == other and dst == target
assert {i:a for i,a in enumerate(src[0]) if a} == {486:1,648:2,702:2,720:1}
assert Y[:405] == Z[:405] and P[:1215] == Q[:1215]
D = [(a-b)%3 for a,b in zip(Y[405:],Z[405:])]
F = [(-a)%3 for a in D]
A = [(a-b)%3 for a,b in zip(P[1215:],Q[1215:])]
assert D == [1,0,1] and F == [2,0,2] and A == [2,0,0]
print('source', D, 'formal', F, 'linked', A)
