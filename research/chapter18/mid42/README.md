# Arbitrary sparse projections in linear length

Cycle 42 · base 4a3ef22d95360e1f5dc652f12b6bd0bc33feb470 ·
[first forecast](prediction.md) · [recovery forecast](extension.md)

**Research theorem.** For all sufficiently large m put
$q=\lfloor\sqrt m/4\rfloor$ and $w=\lfloor(\log_3 m)/4\rfloor$.
For either sign and every exact pair count $n\ge Cm$ with an absolute C,
simultaneously prescribe both trits on slots 1 through q and on
**any w further slots through m**, together with $Y_0$ and the four
arithmetic readings. Thus two prescribed disjoint intervals work with
any gap and total width up to w. The same distribution on unit words
covers every such projection once the low and arithmetic data are fixed.

Use the [cycle 36 conventions](../mid36/README.md). After first unit
$-\ell$ and n unit pairs let $M=3^n$. Slots in the original parameter
are $X_j=A[3M-M/3^j]$, $Y_j=B[5M-M/3^j]$, with $X_0=\ell$.
The readings are $A[3M],B[5M]$ and $A[3M+1]$ for zero and positive
initial zero counts. One unit string works for every such count.
Interior zeros and the independent contact-class track are outside
the argument.

## Two copies reduce a character to lower slots

Use [cycle 40](../mid40/README.md) positive zero-fiber loops
in the slot variable x. For any anchor k among
$t,(3t-1)/2,2t$ for $t=3^r\ge3$, take a loop
$U=I+x^kH+O(x^{k+1})$ costing $O(k)$ pairs. The middle anchor
uses the nilpotent powers and the others use repeated cubes from
degree one or two. Here $H=\operatorname{diag}(1,-1)$.
Take the 14-pair loop $V=I+xS+O(x^2)$ with S exchanging coordinates.
All fix $Y_0=0$, either midpoint zero or $(1,0)^t$, and both offsets.

Take N the least power of three at least 2k. For P a power of three
at most k, set $D=P/3$. Use independent uniform parameters h,j from
0 through P−1 for two copies of the equal-length positive rotations

$$R_h=V^h U V^{N-h}.$$

Rightmost acts first. Since $V^N=I+O(x^N)$ each $R_h-I$ starts at k.
For $h'-h=\delta e\ne0$ with e a power of three and $3\nmid\delta$,
we have $e\le D$. Conjugating by $V^{\delta e}=I+\delta x^eS+O(x^{e+1})$
gives
$$R_{h'}-R_h=\delta x^{k+e}[S,H]+O(x^{k+e+1}).$$
The bracket is invertible. Negative exponents here only compute differences.

For a random sparse column Z let a character be $\chi(Z)=\omega^{f(Z)}$
with $\omega$ a primitive cube root and f a linear form over the trits.
Call the modulus of its expectation its bias. Suppose the highest
nonzero row of f is at slot s with $k+q+D<s<2k$. Through s the product
$R_j R_h$ equals $I+(R_j-I)+(R_h-I)$. Thus with
$a(Z)=\mathbb E_h\chi((R_h-I)Z)$, independent of the draw of Z
in the sense that h is freshly sampled, we have

$$
 |\mathbb E\chi(R_j R_h Z)|
 = |\mathbb E_Z\chi(Z)a(Z)^2|
 \le \mathbb E_Z |a(Z)|^2
 = P^{-2}\sum_{h,h'}\mathbb E_Z\chi((R_{h'}-R_h)Z).
$$

Each off-diagonal term is a character with highest index exactly
$s-k-e>q$ since its top row is multiplied by an invertible matrix.
If all these lower characters have bias at most ε, the new bias
is at most $1/P+\varepsilon$. Two copies avoid a square-root loss.
For previously covered indices it suffices that each fixed product
is triangular with invertible diagonal. Pullback preserves the highest
index, so averaging cannot worsen the old bound.

## Bands and length

Start with the least listed anchor $k_0\ge64\sqrt m$.
At each k choose the largest power $P_k\le k/2$ of three,
$D_k=P_k/3$, $B_k=k+q+D_k$. Consecutive anchors satisfy
$4/3\le k'/k\le3/2$. Hence
$B_{k'}\le7k/4+q<2k$. For $B_k<s\le B_{k'}$ the reduced
indices $s-k-e$ lie in $[q+1,B_k]$.

Reserve the [cycle 36 suffix](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
for the desired second constant and midpoint. Undo it on the offsets
and the prescribed slots through q. Its affine triangular sparse action
has invertible diagonal, so the final bias bound survives this suffix
up to a constant phase in each character.

Start on the zero fiber with these low and arithmetic requirements,
choosing all trits in slots q+1 through $B_{k_0}$ uniformly and
independently. For every draw select a realizing prefix at the same
exact pair count via [cycle 38](../mid38/README.md). The sufficient
length is $o(m)$ since $B_{k_0}=O(\sqrt m)$ and the coverage bound
is subquadratic. Higher trits may be arbitrary functions of the draw.
The initial bias is zero for every character with top index in this range.

Apply the double rotations in increasing order while $B_k<m$.
They preserve the low and arithmetic requirements. Each costs $O(k)$
pairs and the total is $O(m)$ by geometric growth. The initial prefix
absorbs any surplus length. The band argument gives a common bound
for every character with top index in q+1 through m,

$$
 \varepsilon\le\sum_k 1/P_k\le\sum_k 6/k\le24/k_0<1/\sqrt m.
$$

For any r free trits among these indices, Fourier inversion gives
each target probability at least
$3^{-r}(1-(3^r-1)\varepsilon)$, positive for $r\le2w$.
This also allows individual trits at different slots.

The width limit here comes from summing the absolute errors and
from starting the bands within the subquadratic prefix budget.
It gives no obstruction to longer projections by other arguments.
Separate full-slot lifts at upper-half locations each require
$\Omega(m)$ pairs in the direct implementation since a pair matrix
has degree at most one. At a fixed linear budget this pays for only
boundedly many such individual lifts. The joint method gives growing
width. Full coverage in linear length remains open.

## Disjoint controls

From this directory with pipe failure enabled run

    set -eo pipefail
    python3 -B recover.py | diff -u replay.txt -
    head -13 replay.txt | diff -u expected.txt -

[The first test](bands.py) used slots 46,47 and 90,91, the
[cycle 41 starts](../mid41/expected.txt) on the zero fiber,
empty suffix and nine parameter settings per rotation. It fixes
slot 1 at the inherited value. It checks every nonzero difference
of parameters and the band inequalities at anchors 40,54,81.
The single fixed prefix per sign has no uniform initialization,
so the asymptotic proof gives no finite guarantee. The prediction
of full coverage **failed** for both signs. Only 39 of 81 readings
on the first two slots occur, and 3159 of 6561 jointly.

[Adding two rotations at 27](recover.py) recovers all 6561
readings for each sign. In lexicographic order the first eight
parameter pairs suffice for sign 1 and the first five for sign 2.
For each such prefix the three later double rotations contribute
additively through 91 since even 40+54 exceeds 91. Products within
each double rotation are evaluated in full. The last contribution
can ignore the 27 step since 27+81 exceeds 91 as well. The replay
checks a selected full word at each sign and stage by a direct
sparse walk, matrix action and the offset and midpoint recurrence.
It uses no new high-degree ghost calculation.

The central length rises from 26892 to 30294 pairs. For comparison,
allowing two positive H and two positive K pulses at each slot
by the cycle 39 direct routine would budget 249480 pairs in total
before any length adjustment. This is a cost comparison for a
specific independent implementation, with no optimality claim.
