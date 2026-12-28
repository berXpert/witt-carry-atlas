# Linear lifts on all-ones anchors and two rotation scales

Cycle 40 · base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` ·
[forecast](prediction.md) · [second search](extension.md) ·
[intermediate widths](universal.md)

**Research result.** The degree
$$
 i_r=(3^{r+1}-1)/2=(11\ldots1)_3
$$
admits a positive direct lift of length $O(i_r)$ in each of
the three directions H,K,S. This beats the dense-anchor
obstruction of [cycle 39](../mid39/README.md) on an infinite
family by changing the allowed primitive words. At width
$m=2i_r$, a construction with $41+249\cdot3^r$ pairs
prescribes **$4r+2$ free trits strictly in the upper half**
as well as the four arithmetic readings. The extended method
still has a length obstruction for typical anchors, proved
[separately](weight.md). Full linear-length coverage remains open.

Throughout, use [the four-trit convention](../mid36/README.md).
Fix first unit $-\ell$ and n more unit pairs. With $M=3^n$,
the sparse slots are $X_j=A[3M-M/3^j]$, $Y_j=B[5M-M/3^j]$
in the original parameter. We retain arbitrary $Y_0$, both
midpoints $A[3M],B[5M]$ and the two readings of $A[3M+1]$
for zero and positive initial zero counts. One unit string
handles all initial zero counts. No interior zeros are used.

## A nilpotent first coefficient

Write x for slot number. Use the [matrix action](../mid37/README.md#counting-distinct-surviving-choices)
on the zero fiber. Record each first digit p as $P=p\ell$.
Update $s=\ell Y_0$ by $s'=s-P$ and take the second digit q
equal to the new raw second constant when nonzero and to one
otherwise. Put $e=[s'\ne0]$. For words returning to $s=0$
the sparse matrix is the ordered product of
$$
 L(P,e)=\begin{pmatrix}1+P(1+e)x&ex\\P&1\end{pmatrix}.
$$
Its evaluation at one acts on the midpoint, and each pair's
offset multiplier is $P(1+e)$. All primitive loops below preserve
the midpoint $(1,0)^t$ and the zero vector, and have total
offset multiplier one.

Let $U=I+xD+x^2F+O(x^3)$ with $D^2=0$ and D nonzero.
Write $a=\operatorname{tr}(U)/2$, $Z=U-aI$. Then
$a=1+O(x^2)$, $Z^2=fI$ by Cayley–Hamilton and
$$
 f=x^3\operatorname{tr}(DF)+O(x^4).
$$
Indeed the traceless part of F anticommutes with D up to
their trace pairing, and $\operatorname{tr}D=0$.
If $c=\operatorname{tr}(DF)\ne0$, put $t=3^r$. Then
$$
 U^t=a^t I+f^{(t-1)/2} Z
     =I+c^r x^{i_r}D+O(x^{i_r+1}).
$$
Here $2t>i_r$ and $(t-1)/2$ has parity r. Ordinary tripling
of leading degree fails because cubing a nilpotent first
coefficient kills it. This is the escape from the old rules.

[The search](search.py) keeps the normalized second constant,
midpoint image of $(1,0)^t$, offset multiplier, and two
matrix coefficients. Its [16 certificates](loops.txt)
give the entries $D_{11},D_{12},D_{21}$, c, length and P
string for every nonzero square-zero D of trace zero and
each unit c. The fourth entry is $-D_{11}$. For example

| D | c | P string |
|---|---:|---|
| $H-K$ | 1 | 122111112111 |
| $H+K$ | 1 | 211121212112111211 |
| $S-K$ | 1 | 21111122112111 |

We use $H=\operatorname{diag}(1,-1)$,
$K=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$,
$S=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$.
The four directions $H\pm K,S\pm K$ and their negatives
with $c=1$ suffice. Sums of two give any of $\pm H,\pm K,\pm S$.
Multiplication adds their leading coefficients. Thus each
requested direction costs at most $44t$ pairs. Taking a
further positive cube scales the degree and cost by three
with the known sign adjustment for K.

## Putting controls above the midpoint of the slot list

At width $m=3t-1$ take the matrix U of the first example and
set $G=U^t$ so its first change is $D=H-K$ at $i=i_r$.
Use four rotations
$$
 V^h G V^{3t-h},\qquad 0\le h<3t,
$$
with independent h and matrices read in application order
from right to left. The first two V are the degree-one
[cycle 36 words](../mid36/construct.py) for S,H. The other
two are the examples for $S-K,H+K$. In every case
$V^{3t}=I+O(x^{3t})$.

Changing the j-th ternary digit of h by a unit $\delta$
with lower digits held fixed conjugates the output by
$V^{\delta 3^j}$ up to the higher digits. Its first change
is $\delta C$ at $d_j=3^j$ for the ordinary directions
$C=S,H$, and at $d_j=i_j$ for the two nilpotent directions.
Consequently the first change in the rotation itself is
$\delta[C,D]$ at $i+d_j$. The first columns of these
brackets, in order, are
$$
 (1,-1)^t,\ (0,-1)^t,\ (1,0)^t,\ (0,1)^t.
$$
Thus either pair of rotations sets both coordinates at
its slots independently. Use $0\le j\le r$ for the ordinary
directions and $1\le j\le r$ for the nilpotent ones.
The only duplication is $i_0=1$, omitted in the second
set. For $j\ge1$, $i_j>1$ is 1 modulo three.
All designated positions lie in $(m/2,m]$.

Surrounding rotations have constant matrix I. Set the trits
in increasing slot order, multiplying the first columns
by $\ell$ and accounting for the invertible constant matrix
of the final suffix. The [41-pair allowance](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
prescribes all four arithmetic trits and the second constant
at any sufficient exact length. The four rotations together
cost $4\cdot12t+3t(14+21+14+18)=249t$.
Changing their parameters leaves all slots through i fixed.
This construction does not freely prescribe those lower slots.

For any $m\ge12$ choose the least i at least $m/2$ from
$t,(3t-1)/2,2t$ over powers $t=3^r\ge3$. Consecutive
ratios are at most $3/2$, so $i\le3m/4$. For the two
ordinary choices take the product of H and negative K
lifts at degree i from cycle 36, of linear cost by cubing.
Replace the exponent budget $3t$ by the least power of
three strictly above i. Taking $3^j\le m/6$ keeps both
kinds of offsets below or at $m/4$, so at least
$4\lfloor\log_3(m/6)\rfloor+2$ trits are available in
the upper half for linear cost.

For comparison the [geometric allocation](../mid39/README.md#more-than-logarithmically-many-digits-in-one-word)
has $r(r+1)$ trits through width $4\cdot3^{r-1}$, but
only $2r$ above half its own width. The present design
assigns every free trit above half its width. Both have
logarithmic upper-half counts. Neither prescribes an
entire growing interval at linear cost.

## Replay and limits

[clocks.py](clocks.py) verifies the arithmetic actions
of all 16 certificates at both signs and 80 powered leading
matrices through degree 121. It also constructs actual words
at the exact allowance and five pairs longer, for both
midpoint strata. The [output](clocks.txt) gives the four
rotation parameters. At width 242 the construction sets
18 upper-half trits in 20210 pairs. Sparse products use
the bit-plane calculation and include a second direct
sparse replay through width 80.

[costs.py](costs.py) adds products of two certified powers
as leaves in the [previous optimizer](../mid39/recursive.py).
The [cost table](costs.txt) gives width, prior count, new
count and number of shared groups. For full targets, width
42 falls from 94079 to 60671 and width 729 from 31879959
to 21081597. These are length calculations. The [full
replay](replay.txt) checks the four previous holes at exact
and padded lengths, two full width-24 targets, 126 direct
directions and 164 rotation variations at width 42.
These calculations use the established recurrence, without
new high-degree ghosts or claims on later offsets.

~~~sh
set -eo pipefail
python3 -B search.py | diff -u loops.txt -
python3 -B clocks.py | diff -u clocks.txt -
python3 -B costs.py | diff -u costs.txt -
python3 -B replay.py | diff -u replay.txt -
~~~
