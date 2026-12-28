# Joint rotations with a fixed second fiber

[Positive blocks](../k7/steering.md) · [Rotation identity](../../mid38/README.md#moving-several-digits-together)
· [Grouping](../../mid39/README.md#faster-rotation) · [Replay](rotate.py)

Let $L(m)=\log_2^* m$. At width m any prescribed pair of
[K5 centers](../k5/probes.md) of distinct constants is attained
by a positive word of length
$$
 O\left(m^2 4^{L(m)}/\log m\right)
$$
in pairs. This is also a maximum length bound for the K5
probe families of optimal cardinality. The length lower bound
from counting centers remains linear.

## Parity of available pulses

Use K7's blocks on the fiber b nonzero with the zero fiber held.
The leading terms there are minus K or minus S for
$$
 K=F-E,\quad S=F+E,\quad H=[E,F].
$$
Here E and F are upper and lower matrix units. Indeed the blocks
lead by $-F-bqE$, with q freely chosen. Both have **identical**
zero-fiber matrix G, congruent to I modulo v. We work in the
monoid of these blocks before padding. At odd degrees use K,S,
at even degrees H, always allowing nonzero scalar multiples.

A pulse $I+c v^t D+O(v^{t+1})$ at any allowed degree and type
costs $O(t s(t)^3)$ blocks for ternary digit sum s. A single
power of three uses repeated cubing of a block since
$K^3=-K,S^3=S$. Otherwise write t as a list of s powers of
three with repetition, split off the nearest odd number of
terms to half, and use the remaining terms for the other child.
For even t use the bracket of K and S. For odd t bracket the
other odd type with H. These brackets have the required types
by direct multiplication. K7's positive commutator at $t=i+j$
uses $J_i$ and $J_j$ copies of the respective child words with
$J_i$ the least power of three strictly above $t/i$.
Since $iJ_i\le3t$, cost divided by t grows by at most six
per level. Child masses are at most half the parent mass plus
one, so depth is at most $\log_2 s+O(1)$. This proves the bound.

## Odd pieces in the rotation

Group the ternary digits of anchor i from the left as in cycle 39,
taking $2^{\lfloor h/2\rfloor}$ digits after consuming h, clipping
at the end and omitting zero groups. **Split each even group t**
into $t-j,j$ where j is its least nonzero place value. Both
pieces are odd and $t-j\ge j$. The resulting degrees
$d_1,\ldots,d_a$ are nonincreasing and satisfy
$$
 3d_l>\sum_{u\ge l}d_u.
$$
Indeed the sum after a whole group is less than its least place
value. In the split case the first piece has a tail strictly
less than twice its own size. Equality of adjacent pieces is
allowed. Cycle 39's growth estimate gives at most $2L(i)+O(1)$
pieces. Each pulse costs $O(i)$ since a group after h digits
has size below $3^{N-h}$ for N digits and digit sum at most
$2\cdot2^{\lfloor h/2\rfloor}$, with $2^{3/2}<3$.

Start the cycle 38 rotation with a K pulse U at $k=d_1$ and
a degree-one S block V. For a power of three $J\ge3i$ minimal
and parameter $0\le p<J$ use
$$
 A=V^p U V^{J-p},\qquad B=V^p U^2 V^{J-p}.
$$
At each remaining t use an S pulse W to replace A,B by
$AWB,AW^2B$. Products can be written in application order,
which only changes bracket signs. Return the final A.

For precision, vary p first at ternary place $b'=3^j\le i$.
Initial variation starts at $k+b'$ by conjugation, with nonzero
H coefficient since $S^{b'}=S$. The product AB is I modulo
degree $3k$ and varies only from $3k+b'>i+b'$. At current u
let q equal $b'$ plus the degrees already consumed. Maintain
$A,B=I+O(v^u)$, $AB=I+O(v^{3u})$, product variation zero
through $i+b'$ and first variation of A at q. Thus B varies
oppositely there. BA has the same product bounds by conjugation
since $q+3u>i+b'$. For the next t, $AWB=AB+A(W-I)B$
varies first at $q+t$ by a bracket with S, exchanging H and K.
The new product equals
$$
 AB+A(W^3-I)B+AW(BA-I)W^2B.
$$
Its error begins at $3t$ since $u\ge t$. Its variation vanishes
through the desired degree since $q+3t>i+b'$. This proves the
induction even for equal pieces. Both possible final directions
act nontrivially on b, by $-2b$ and $1+b^2$ respectively.

All choices have equal block count. Pad with a fixed number
of S blocks to a multiple of the least power of three above m.
The zero action becomes I through m by powering G. Padding may
move the output on b but preserves its first variation because
the constant matrix is I. Each completed family thus fixes
the entire other fiber. Its cost is $O(i 4^{L(i)}+m)$ since
each insertion at most doubles the previous cost plus $O(i)$.

Use the [cycle 38 residue cover](../../mid38/README.md#adjacent-slots-and-length)
with offsets at most the anchor. There are $O(m/\log m)$
families in total by summing dyadic intervals. One family per
anchor suffices for the single free ratio. Assign each slot
once. In increasing slot order its digit has three distinct
outcomes with all earlier slots unchanged, regardless of the
other digits, since all blocks have matrix I at zero degree
on b. Bounded initial slots use K7. Translate and conjugate
as in K5 to treat the two centers successively. This gives the
claimed length. The [finite controls](rotate.txt) check the
piece inequalities through 10,000 and every parameter difference
for the assigned range on all relevant ratios through width six.
