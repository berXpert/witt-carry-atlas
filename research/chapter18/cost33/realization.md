# Finite sparse jets at every sufficiently large length

Fix $\ell=\pm1$ and $m\ge1$. After a first unit $-\ell$
and n further unit pairs, record the first $m+1$ entries
of **each** [sparse array](../support/README.md#support-lemma)
in order, padding by zeros if needed. Equivalently the
indices for the two responses are $3N-N/3^i$ and
$5N-N/3^i$ with $N=3^n$ and $0\le i\le m$ when $n\ge m$.
Include the second constant even when zero. Work over
$\mathbb F_3$. The first constant is $\ell$.

**Theorem.** Every prescribed pair of such lists with
that first constant occurs for every sufficiently large n.
In particular there is no bound independent of the length
on the number of consecutive divisions in the sparse gate
calculation for genuine words.

This concerns a fixed number of slots as n grows. It
does not prescribe an entire growing list of length $n+1$,
later midpoint terms, or the true contact order.

## The pair action

Use x to mark the slot index. This is a polynomial variable
for recording lists, distinct from the word parameter t.
Write X,Y for those polynomials modulo $x^{m+1}$, with
$X(0)=\ell$. The starting arrays are $(\ell,-\ell)$.
Composition acts on the left. The pair p,q gives
$T_{p,q}=Q_qP_p$ with
$$
 P_p(X,Y)=((1+p\ell x)X,Y+p\ell X+p),\qquad
 Q_q(X,Y)=(X+qzx(Y+z),Y),\quad z=Y(0).
$$
Here z is taken at the input to Q. Indeed P changes the
second constant by $-p$, and Q changes first slot one
by $-qz^2$. All higher slots follow from the sparse
recursion. Padding before truncation commutes with the
step since the first array grows by at most one index
and the second can only use existing indices.

Both maps are permutations. Let $M=3\cdot3^a$ where
$3^a$ is the least power of three strictly above m.
Each T satisfies $T^M=I$. In three steps z returns to
itself. On the given z fiber the successive constants
are determined, so $T^3$ uses an affine matrix on
$(X,Y,1)$ congruent to I modulo x. Indeed modulo x the
three linear shears and translations of P sum to zero,
and Q is the identity. In characteristic three the
$3^a$-th power of $I+xD$ is $I+x^{3^a}D^{3^a}=I$
in this ring.

Thus inverses cost at most $M-1$ positive pairs.
A signed product of T letters becomes a genuine unit
word continuation of length in pairs congruent modulo
M to the signed exponent sum. In particular
$Q_1=T_{p,-1}T_{p,1}^{-1}$ has exponent sum zero
and $P_p=Q_1^{-1}T_{p,1}$ has sum one.

## Two independent adjustments in each degree

Work first in the fiber $Y(0)=0$. The coordinates
$y_+=Y+\ell X$, $y_-=Y-\ell X$ have constants $(1,-1)$
and form an invertible linear change. For either sign p,
$L_p=P_p^{-1}Q_1P_p$ preserves $y_p$ and sends
$$
 y_{-p}\longmapsto y_{-p}-\frac{\ell x}{1+p\ell x} y_p.
$$
To see this, Q acts after P with $z=-p$, and applying
the inverse of P gives $\Delta X=-p x y_p/(1+p\ell x)$,
$\Delta Y=-p\ell\Delta X$. In these coordinates write E
for the upper elementary matrix, F for the lower, and
$H=\operatorname{diag}(1,-1)$. The first-order matrices
of $L_{-1},L_1$ are $-\ell E,-\ell F$. A third loop
$K=P_{-1}P_1$ maps $(X,Y)$ to
$((1-x^2)X,Y-xX)$, so has first-order matrix
$\ell(H-E+F)$. Therefore $K L_{-1}^{-1} L_1$
has first-order matrix $\ell H$.

For each $j\ge1$ construct loops with leading matrices
nonzero multiples of $E,F,H$ at degree j. At degree
one take the three just obtained. Split a larger j as
$a+b$ into nearly equal positive parts. Use the group
commutator $UVU^{-1}V^{-1}$ on order a and b loops
for $(H,E),(H,F),(E,F)$ respectively. Its first
possible coefficient at $x^{a+b}$ is the matrix bracket,
since the difference from I is $(UV-VU)U^{-1}V^{-1}$.
The brackets are $2E,-2F,H$, all nonzero. This argument
takes place entirely on the zero fiber, where the three
initial loops are linear. Every E and F loop has signed
exponent sum zero, including at degree one.

At degree j the E and F loops change the two entries
independently by units because the constant vector is
$(1,-1)$. Lower entries are unchanged. Use a loop, its
inverse or neither for each entry in increasing degree
order. This realizes arbitrary target lists in the zero
fiber from any state in that fiber. Each adjustment uses a nonnegative number of pairs
divisible by M after inverse expansion.

## Exact lengths

For a desired second constant z reserve a final pair if
$z\ne0$, choosing $p=-z,q=1$, and use its inverse to
specify the target in the zero fiber. Write e for the
number of reserved pairs, zero or one. Choose a prefix
of length $k\in[2,M+1]$ congruent to $n-e$ modulo M.
From the initial $Y(0)=-\ell$ one can reach zero in
exactly k pairs. Each p changes the constant by one of
the two signs, and already at length two all sums are
possible. Take arbitrary q.

The signed lengths of the degree-one loops are at most
22 letters. For degree j the length is at most
$22\cdot4^{\lceil\log_2 j\rceil}\le88j^2$
by balanced recursion. Replacing inverse letters by
positive pairs, two adjustments per degree thus cost
at most $176M\sum_{j=1}^m j^2$. In particular
$$
 n\ge M+2+176M\sum_{j=1}^m j^2
$$
suffices. The unused length is nonnegative and divisible
by M, so pad with copies of $T_{1,1}^M$. This is a
sufficient bound of order $m^4$, with no minimality claim.

## From jets to actual divisions

Take d desired divisions and r desired silent slots at
the subsequent delayed comparison. Use the
[triangular construction](../cost32/README.md#why-sparse-equations-alone-allow-arbitrarily-long-delays)
with $m=5+d+r+1$. Its starting arrays have first sign
$\ell$, zero second constant and $g=-1$. Realize
these finite lists with a unit word as above. The
first digit is $-\ell$ in that starting orientation.
If a specified first sign is required after d orientation
reversals, take $\ell$ equal to that sign times $(-1)^d$.

Apply the d matching extensions. In current orientation
append $(g,1)$, reverse orientation and use $g=1$
thereafter. In raw digits multiply the pair by the
current orienting sign, starting with 1. Reversal
negates both sparse arrays, by the pair formula. The
new second constant is $-1$. Inverting these extensions
in the gate comparison gives exactly the d prescribed
divisions and returns to the zero second constant at
the delayed pair. For d zero the starting pair is already
delayed. Each test reads through slot m at most, unaffected
by the actual longer tail. At the delayed pair the first
r multiplier slots vanish and the next is a unit.

This proves unbounded **sparse** division depth on actual
unit words. It assumes no extrapolation of the derivative
inequalities used in the finite visibility proof. Neither
the earlier scalar comparisons outside this gate nor the
later midpoint series are prescribed by the construction.

## A fixed-length restriction

For n positive the complete lists have $Y_n=0$. If
$Y_0=0$, the last Q acts trivially, so the full X is
divisible by $1+p\ell x$ in the polynomial ring,
where p is the penultimate digit. There is no truncation
loss here, since the preceding X has degree at most
$n-1$. Consequently a delayed input cannot have all
positive first slots zero through the entire length n.
In particular the triangular examples with $X=\ell$
through m exclude all starting lengths $1\le n\le m$.
The theorem realizes the same prescribed coefficients
when additional slots are allowed. This is the distinction
between a restriction at full length and one persisting
at fixed precision.

## Constructive replay

[realize.cpp](realize.cpp) takes the ten
[triangular examples](../cost32/triangular.txt). It starts
at the prescribed sign, applying one pair to reach second
constant zero. It adjusts the two coefficients at each
degree in sequence using the balanced commutators. Every
inverse letter is executed as $M-1$ **forward** pairs.
Two bit masks record the positions of 1 and $-1$ through
slot 63. Their sum is positive at $(1,0),(0,1),(-1,-1)$
and negative at the opposite triples. Multiplication by x
is a left shift. Discarding higher bits is exact by the
triangular dependence. The program checks all specified
coefficients and then executes the matching extensions
in raw orientation.

The [output](realized.txt) gives starting sign, divisions,
m, M, pairs before the extensions and final unit count.
For instance at sign 1 the 24-division example with
12 silent slots is realized by 118421727 units. These
are constructed lengths with no optimization. Replay
from this directory with

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B ../cost32/triangular.py | diff -u ../cost32/triangular.txt -
c++ -O3 -std=c++17 realize.cpp -o "$work/realize"
"$work/realize" < ../cost32/triangular.txt | diff -u realized.txt -
~~~
