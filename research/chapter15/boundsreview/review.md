# Rechecking the cycle-two constructions

[Binary improvement](README.md) · [Original bounds](../erasure/bounds.md) · [Ternary refinement](../minima/ternary.md)

Vela reviewed C15.8 and C15.11 at integrated head `2a4b921`. The
cutoffs, exceptional offsets and ternary cost rule pass this technical
review. The calculations below use a new implementation. This is an
internal research review, with no claim of external or formal verification.

## Finite windows

Use the [reversed ghosts](../erasure/bounds.md#reversed-ghosts) with
$F_j=z^{p^j-1}X_j(1/z)$ and $l=p-1$. For $t$ prefix digits let
$L=p^{t+1}-1-(t+1)l$ and $E_j=z^{-jl}(F_j(w)-F_j(0))$.
The [integral first-difference argument](../review/reconstruction.md)
justifies the division even when initial digits agree. Here $F_j(0)$
means the series of the zero word. Use coefficients 0 through $L-1$
of $E_j$. Subtracting a common reference preserves each equality test.

| $p$ | $t$ | $L$ | Last seed $S$ | Return $P$ | Last direct level | Last degree of $F_j$ computed |
|---|---|---|---|---|---|---|
| 2 | 4 | 26 | 32 | 32 | 65 | 90 |
| 3 | 2 | 20 | 32 | 54 | 87 | 193 |
| 3 | 3 | 72 | 40 | 162 | 203 | 477 |
| 2 | 6 | 120 | 125 | 128 | 254 | 373 |

**Direct computation.** [windows.py](windows.py) computes every level
in the table without iterating the proposed linear transition. Take
$W=(S+P+1)l+L$, $H=\lfloor\log_p W\rfloor$. Multiply the rational
ghost for $F_j$ by $p^H$ and compute modulo $p^{H+1}$. The direct term
at $d-1$ is $-\binom{p^j}d/p^j$, with denominator dividing $p^H$
locally at $p$ since $d\le W$. The constant input enters only for
$j\le H$ and includes the current digit. An old power of age $h$
starts at $p^h-1$, so $h\le H$. It needs precision $p^{h+1}$ before
division by $p^h$. Raising two congruent lifts modulo $p^h$ to power
$p$ makes them congruent modulo $p^{h+1}$ by binomial expansion.
Thus each new row need only be kept modulo $p$, with successive powers
lifted one digit per step. Each raw powered coefficient is bounded by
$(W p^H)^p<2^{64}$ for these windows. The program checks exact
divisibility before removing the common scale.

For $j\ge2H+1$, the direct term agrees modulo $p$ with $(-1)^d/d$
in the sense that their difference belongs to $p\mathbb Z_p$. Indeed
each nonconstant factor in $\prod_{a=1}^{d-1}(1-p^j/a)$ changes the
product from 1 by a multiple of $p^{j-H}$ and $d$ loses at most $H$
digits. The program freezes only this direct term at $2H+1$.

**Closure.** For each row of the table all prefixes share the same
$F_j\bmod(p,z^L)$ for $S-t+1\le j\le S+1$, by direct check.
Call the common series $F$. This persists by comparing consecutive
ghost equations from $j=S+2$. In width $L$ every old power has age
at most $t$, and the lift argument cancels its denominator in the
comparison. The direct terms agree by the preceding estimate with
$W$ replaced by $L$. The input lies outside the window.

For the shifted difference the displacement of age $h$ is
$\lambda_h=p^h-1-hl$. The first omitted age has $\lambda_{t+1}=L$.
For $j\ge S+1$ the input has displacement $p^j-1-jl\ge L$.
Every nonlinear term starts at or beyond
$\lambda_h+(j-h)l\ge L$ for $1\le h\le t$ in each table row.
These exclusions are by degree over the rationals, before reduction.
The remaining linear multiplier cancels the entire denominator. Hence
$$
 E_j=-\sum_{h=1}^t z^{\lambda_h}F^{p^h-1}E_{j-h}
 \pmod{p,z^L}.
$$
For all prefixes the last $t$ normalized rows at $S$ agree with their
counterparts at $S+P$. The deterministic transition propagates this
identity indefinitely. Equality at the next step is also checked.

**Search checks.** The two shorter windows reproduce the deletion
property of every one of the 144 [saved witnesses](../erasure/bounds.txt).
For the ternary three-digit window, all 81 pivot-distance-one pairs are
tested and no single addition works. Each archived pair does. A four-set
must be balanced in each column because every surviving triple is a
bijection. Among balanced columns, intersect the agreement masks on
all 351 row pairs for every triple of a proposed four-set. Empty
intersection for each triple is necessary and sufficient. The first
solution or exhaustion agrees with the [archived table](../minima/prefix_three.txt)
at every level 4 through 202. This confirms the 11 residue classes
modulo 81 with the exception at 7. The state returns after 162 steps.
Neither this test nor the binary prefix minimum settles unrestricted
whole-word optimality.

## Short tails

For a first disagreement at $i>t$, shift by $p^i-1+l(j-i)$ instead
of $jl$ and divide out the initial digit difference. The first possible
nonlinear displacement is at least $p^i-1$ and the first later input
at least $l(p^i-1)$. The common low coefficients checked from $t+1$
onwards persist for arbitrary continuations by 15.1, since changing a
later digit first enters at displacement at least $p^{t+1}-1$ in $F_j$.

In binary take $F=1+z^2+z^3$ modulo $z^4$. For $r=n-i$, the multiplier
is the coefficient of $x^r$ in $(1-Fx-zF^3x^2)^{-1}$. The first six
rows in increasing degree order are `1011,1101,1011,1111,1001,1100`.
Rows seven and eight repeat three and four, closing the recurrence.
Offset one works for even $r$ and three for odd $r$.

In ternary use $F=2+2z+2z^3+2z^4$ modulo $z^5$. After dividing out
$(-1)^r$, the all-single-step path gives $F^{2r}$. Each of the $r-1$
placements of a double step contributes $-z^4$. Therefore offsets
$1,3,4$ work for $3\nmid r$, $3\mid r$ with $9\nmid r$, and
$9\mid r$ respectively, by Frobenius. All used offsets lie strictly
inside their pivot gaps. Together with the [short cases](../erasure/README.md#cost-in-the-measured-range)
this verifies the small-prime constructions.

## Odd primes at least five

Use $G_j=-F_j$, $B=l^2$, $a=w_1$ and the [original notation](../erasure/bounds.md#primes-at-least-five).
The following checks isolate the divisions and the cancellation that
could change the bound. Work through $B+2<p^2-1$. For $j\ge2$
only the direct term and $-z^lG_{j-1}^p/p$ enter. For $j\ge3$
the direct term is stable by the estimate above with $H=1$.
The coefficient at 1 of every $G_j$ is $-1/2$, so the normalized
linear path gives $-lr/2=r/2$ at 1 for $p\nmid r$.

Set $H_0=G_1+a z^l$. In $G_2$ the direct coefficient at $l$ cancels
$1/p$ modulo $p$, since $\sum_{s=1}^{p-1}1/s=0\bmod p$ by pairing.
At $p,p+1$ subtract $-1/2,1/3-1/8$ from $-1,1/2$ respectively.
Thus $G_2-H_0=-z^p/2+7z^{p+1}/24$ through $l+2$.
In comparing $G_2$ and $G_3$ through $2l+2$, the direct change comes
only at $d=2p$ from the factor $1-p^2/p$ and contributes $z^{2p-1}/2$.
For $d=p$ there is no such factor. Other denominators are units.

Replace the old rows by any congruent lifts before taking their powers.
Their difference starts at $l$ modulo $p$, so quadratic and higher
terms after shifting start at $3l>2l+2$. The remaining bracket after
removing $z^{2l}$ is
$$
 aH_0^l+z/2-H_0^l(z/2-7z^2/24)=aH_0^l+z^2/24\pmod{z^3}.
$$
Each subsequent difference gains $l$ places. As $pl>B+2$, $G=G_p$
is stable. Up to two places beyond $il$, $G_i-G$ for $2\le i\le l$
has bracket $(-G^l)^{i-2}(aG^l+z^2/24)$ after removing $z^{il}$.
The next successive difference starts later. These comparisons require
only three coefficients of the multiplier.

For $i=1$, $p\mid r$, the first divided difference of the two powers
has a quadratic contribution at $l$, higher terms beyond $l+2$.
Later steps are linear there. With first digits $a,b$ the normalized
product is
$$
 G^{lr}(H_0/G)^l\left(1-l(a+b)z^l/(2H_0)\right).
$$
The factor $(H_0/G)^l$ equals $G/H_0$ through $l+2$ by Frobenius.
The coefficient at $l$ is $(a+b)/2$. If zero, the coefficient at
$l+2$ is $7/24-1/4=1/24$, since $G^{lr}$ is supported on multiples
of $p$ and $G/H_0$ has zero linear term.

For $i\ge2$, no nonlinear term fits. Up to $B+2$ the only alternative
to the product of single steps is one double step. Its $r-1$ positions
give a total $-(r-1)z^B G^{rl+B}$ after sign normalization. When
$p\mid r$ but $p^2\nmid r$, the product through degree $p$ is $G^{lr}$
and the coefficient at $p$ is $-lr/(2p)\ne0$ in the field after
integer division of $lr$ by $p$.

If $p^2\mid r$, $G^{lr}$ is 1 throughout the window. For $i\ge p$
the coefficient at $B$ is 1. For $2\le i\le l$ only the first
single-step factor can drift through $il+2$. Its bracket after
subtracting 1 and removing $z^{il}$ is
$$
 -G^{-1}(-G^l)^{i-2}(aG^l+z^2/24)+[i=l]G^B\pmod{z^3}.
$$
For $i<l$ a zero constant requires $a=0$, leaving a nonzero quadratic
term. For $i=l$ it requires $a=1$. The two exponents on the cancelling
terms differ by $B-((l-1)l-1)=p$, so the cancellation persists modulo
$z^3$ by Frobenius. The surviving quadratic coefficient is $-1/24$.
At most one $i$ among $1,\ldots,p-1$ satisfies $p\mid n-i$.
All offsets are below the gap $l(p^i-1)$, proving the stated count.

[odd.py](odd.py) computes the unshifted rows with ordinary convolution
modulo $p^2$, then iterates single and double steps separately.
For $p=5,7,11,13$ it checks every first digit, $2\le i\le p$ and
$1\le r\le p^2$ through offset $B+2$. For slot one it tests every
unordered pair at $r=p,p^2$ through $l+2$. These are finite checks
of the local formulas, without enumeration of whole words.
