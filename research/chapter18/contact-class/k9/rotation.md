# One insertion per digit group

[Source bound](../k8/rotation.md) · [Construction](rotation.py) ·
[Checks](rotation.txt)

For the K5 joint center problem the positive pair length is
$$
 O\left(m^2 2^{\log_2^*m}/\log m\right).
$$
This replaces the base four of K8 by two. The proof permits a
later piece to exceed the preceding one. The first example is
anchor eight, with pieces three and five.

## Carrying one place

Use the [K8 rotation](../k8/rotation.md) and its grouping of
the ternary digits of anchor i. Take all groups in
descending order of place. Start with carry zero. For group t
let j be its lowest place value, even if its digit is zero. Add the incoming
carry to t. Skip a zero sum. If the result is even, set aside j for the next
group. Otherwise set aside nothing. Emit the remainder. Emit
any final carry as one last piece.

Every emitted piece is odd and positive. In the even case the
sum before subtraction is a positive even multiple of j. The tail after this piece has
sum less than 2j, even when a carry remains. Consequently at
each position l
$$
 3\min_{r\le l}d_r>\sum_{r\ge l}d_r.
$$
Indeed the strict inequality holds for each earlier piece
against its own inclusive tail, hence against the current one.

Write u for this running minimum. In K8's induction maintain
$A,B=I+O(v^u)$ and $AB=I+O(v^{3u})$. At the next insertion
of degree t the new individual order bound is $\min(u,t)$.
The product formula
$$
 AB+A(W^3-I)B+AW(BA-I)W^2B
$$
gives three times the new minimum. If variation up to this
point starts at q, then $q+3u>i+b'$ and $q+3t>i+b'$,
where $b'$ is the changed parameter place. Thus variation
of BA and of the last two error terms vanishes through the
target as in K8. The bracket in $A(W-I)B$ still advances
the first variation by t. This proves the induction also
at increases. Odd pieces preserve the alternating H,K test.

The choice of the **boundary** rather than the lowest occupied
digit matters. The incoming carry is either zero or the place
just above the group, even across empty groups. With h digits
already processed out of N and group width w, the piece is
below $2\cdot3^{N-h}$ with digit sum at most $2w+1$. This
allows borrowing through zero digits. Hence the K8 direct cost
is $O(i)$ since $w\le 2^{h/2}$ and $2^{3/2}<3$. The last
carry costs a constant. There are at most $\log_2^*i+O(1)$
pieces by [cycle 39](../../mid39/README.md#faster-rotation).
The recurrence doubles the longer word per piece and adds
$O(i)$. Exact identical-length padding costs $O(m)$ per
anchor by K8. Its residue cover uses $O(m/\log m)$ anchors.
This proves the bound while fixing the held fiber pointwise
through m at the end of every control.

## Why the cycle 40 all-ones power does not transfer

On the active constant b, the K7 blocks for q have matrices
$$
 \begin{pmatrix}1+(bq-1)v^2&-bqv\\-v&1\end{pmatrix}.
$$
Their diagonal entries are even series and their off-diagonal
entries odd. Products preserve this parity. In particular for
$U=I+vD+v^2F+\cdots$ one always has $\operatorname{tr}(DF)=0$.
Thus when D is nonzero nilpotent, the
[cycle 40](../../mid40/README.md#a-nilpotent-first-coefficient)
construction loses its cubic coefficient. In detail, write
$U=aI+Z$ with $a=\operatorname{tr}(U)/2$. Then $a=1+O(v^2)$,
$Z^2=fI$ with $f=O(v^4)$, and for $t=3^r>1$,
$$
 U^t=a^t I+f^{(t-1)/2}Z=I+O(v^{2t-1}).
$$
Since $2t-1>(3t-1)/2$, no such power realizes the desired
all-ones leading degree. This obstruction holds already before
padding. It concerns this power construction in the common-block
monoid. Other primitives remain open. The replay instead builds
the grouped rotations at the first ten nontrivial all-ones
anchors and records their padded lengths in blocks.
