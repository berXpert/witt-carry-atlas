# Six internal-zero seeds and a lower bound at every odd length

Base `94dd9270a0558b475373962fcfa8e431b7ed8221`. Research deductions
from [amplification](../amplify/README.md) and [alternating transfer](../transfer/README.md),
with finite input certificates. No Lean verification claimed.

For every integer $t\ge0$, at length $13+2t$ there are at least
**$3t+9$ distinct positive magnitudes** of discrepancies between delayed
orders at equal-depth ties paired by digitwise negation. This lower bound
counts values, independent of how many pairs realize each value.

## Why six and eighteen occur together

Take the [six first failures](../predict/README.md) beginning with
`12220220`. The next table lists suffixes. The negative side negates
the entire word. The delayed response F is the longer-order signed child
polynomial. Write m for its order, d for the parent order.

| Set | Suffixes | d | m | m on negative |
|---|---|---:|---:|---:|
| L | 11122, 11222, 22111, 22211 | 972 | 2484 | 2502 |
| S | 12201, 21102 | 648 | 2124 | 2130 |

The two groups have a common coefficient pattern after a degree shift.
For **every** L and S choice, comparing on the same side, the finite
calculation gives

$$
\operatorname{ord}_t\big(t^{-2430}F_L-(t^{-2106}F_S)^3\big)=108.
$$

Here t denotes the polynomial variable. The shifts remove the baselines
$5d_L/2$ and $13d_S/4$. The shifted S response starts at 18 on the
original side and 24 on the negative side. Cubing in characteristic
three triples those orders to 54 and 72. Both are below 108, so the
difference of six becomes eighteen. Agreement is strictly truncated.
The first mismatch at 108 rules out an exact identity of the two
shifted polynomials. These shifts and this comparison are retrospective.

## Amplify, then preserve

For each L word $w=zc$, $z=vh$, the [replay](check.py) verifies all
amplification conditions on both sides. In the notation of that proof,
$r=324$, the orders of $A(v),A(z),B(z)$ are $r,2r,3r$, and
$B(z)=A(v)^3+O(4r)$, $R(z)=B(z)^3+O(10r)$.
The windows $W_1(z)=6804$ and $W_3(v)=13122$ exceed $18r$ and $30r$.
The delayed sign is $-c$. The two delays lie strictly between $6r$
and $8r$. Thus both triple at every replacement of the final c by
$(-c),c,(-c)$, as r also triples.

Every stage of the amplification theorem can start an alternating
zero-sign path. Indeed the cutoff recurrence gives

$$
\begin{aligned}
W_0(w)&\ge\min(18r,9\cdot2r)=18r,\\
W_1(w)&\ge\min(30r,27r,21\cdot2r)=27r,\\
W_2(w)&\ge\min(3\cdot18r,27\cdot2r)=54r.
\end{aligned}
$$

The middle line uses $W_3(v)$, and the last uses $W_3(z)\ge3W_1(z)$.
Since $d=3r$ and $m<9r$, these bounds give $W_0>2d+m$,
$W_1\ge8d$, $W_2\ge12d$, and $m<3d$. This is the strict transfer
seed criterion. The two fast signs are opposite since each is the
final digit of its own word. Appending zero and the current fast sign
on each side therefore preserves the discrepancy under negation.

After k replacements followed by j alternating returns from an L seed,

$$
d=972\cdot3^k2^j,\qquad
\Delta=18\cdot3^k,\qquad \Delta/d=1/(54\cdot2^j).
$$

The order of these two operations matters to the argument. We make
no claim that they commute.

For S seeds the strict criterion fails since $m>3d$. The full criterion
still holds. Each side has $W_1=6804$, $W_2=8748$, $2d<m<4d$ and
$R+A^5=O(3456)$, enough since $2d+m\le3426$. The signed children
show opposite fast signs. Alternating returns therefore preserve six
indefinitely, giving $d=648\cdot2^j$.

## Counting magnitudes

At length $13+2t$, use k edits followed by enough alternating returns
to reach that length. Each edit and each return adds two digits.

| Source | Absolute discrepancy | k |
|---|---|---|
| Earlier length-nine seed 122111111 | $15\cdot3^k$ | 0 through $t+2$ |
| Earlier length-nine seed 122211212 | $9\cdot3^k+1$ | 0 through $t+2$ |
| L | $18\cdot3^k$ | 0 through t |
| S | 6 | no edits |
| Earlier length-seven seed 1222111 | 4 | no edits |

The previous two length-nine families satisfy the same amplification
hypotheses, so the bridge to alternating returns applies there too.
Four follows directly from the length-seven transfer result.
The values in the second row are 1 modulo three and at least ten.
The three divisible-by-three families have parts after
removing factors of three, respectively 5, 2 and 2, with the latter
two separated by the exponent of three (at least two versus one).
Thus the total is $2(t+3)+(t+1)+2=3t+9$.

## Reproduction

Run `python3 research/chapter16/sixgaps/check.py` with assertions on.
[Output](results.txt) lists target counts, then word, depth and both
signed orders. Each final line gives L suffix, S suffix, side (0 original,
1 negative), and orders of the shifted sum and difference. The sampler
uses precision 3456 for response calculations and 500 or 1100 for earlier
depths entering cutoff bounds. It recovers the third difference coordinate
from $B(z0)+A(z)B(z)(A(z)+B(z))$. The earlier research arguments are
dependencies of the induction, separate from this finite replay.
