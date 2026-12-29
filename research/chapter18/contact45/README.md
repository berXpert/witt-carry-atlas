# Current contact without labels and the first-return recurrence

Vela · base `0367447fe00c8e105fc1801ef653cbce8228963c` ·
[Forecast](prediction.md) at `c85eb0d`

## What survives forgetting the signs

**The sharp common relative cut stays 25586**, even after
withholding the sign labels and allowing either orientation.
Use arbitrary initial zeros, five units, one interior zero and
the [four cycle 42 tails](../contact42/README.md). In order,
the final thirteen digits are
$$
 b,-b,b,b,b,\ b,j,\ b,-b,\ b,-b,\ -b,-b.
$$
At eighteen units $M=13122$, $x=s=-b$. The current hit is at
197316. Its H trit and centered trit both equal $-bj$. Observe
the simultaneous substitution orbit of projected H,E below
$14M+25586$ and $4M+25586$. Withholding x,s means keeping
the already constructed jets. Constructing E still uses s.

| Labels | Linear coefficient | Classes | Classes ambiguous in b | Ambiguous in current trit |
|---|---|---:|---:|---:|
| Supplied | +1 | 72 | 0 | 0 |
| Withheld | +1 | 60 | 12 | 0 |
| Supplied | Either | 72 | 0 | 0 |
| Withheld | Either | 40 | 32 | 0 |

These are arithmetic classes at this cut. Allowing reversal
with the labels retained does not merge any two distinct
labeled tangent classes in the sample. This need not hold
after forgetting the labels. For instance take earlier
prefixes `121110` and `212220` including the zero, then
$(b,j)=(1,1),(2,2)$ respectively. Their unlabeled tangent
orbits agree. Both trits are 2. An appended pair beginning
in 1 gives a tie for the first history and a nontie for the
second. Thus present contact survives a merger that loses
the next recognition answer.

### Proof with finite checks

Use [cycle 44's reduction](../contact44/README.md#tangent-search-and-conclusion)
of every earlier history to 3008 inputs before j, with canonical
tangent keys $(k,e,R)$. Here k is the common visible index,
e is the E head after reduction and R lists the surviving
coefficients of the derivative quotient after normalizing E to
a monomial. Equality of these keys is equality of the simultaneous
tangent orbits. There are 72 keys including b.

Since tangent changes are the kernel of taking the linear
sign, reversal induces an involution on their orbits. To compute
it, reverse the normalized E monomial, multiplying e by
$(-1)^k$, and multiply each quotient entry at relative index i
by $(-1)^i$. Both absolute baseline exponents are even. Apply
the canonical reduction again, including all residual choices
preserving the monomial. This is important because reversing an
order-minimal representative need not leave it minimal.
[The test](labels.py) checks the involution on every realized
key, keeps b or discards it, and for the two-orientation tests
takes the lesser of the original key and its reversed key.
[The transcript](labels.txt) reports multiplicities in units
of labeled tangent classes and one witness per nonempty ambiguity
type. The first two flags are labels supplied and both orientations
allowed. Each example lists b, current trit and earlier prefix.

The [ghost check](controls.py) also reverses before normalization
on the sixteen [cycle 43 controls](../contact43/README.md).
It gives the same keys as reversing after normalization.
Those controls already prove the 25586 lower bound with signs
supplied and only tangent changes allowed. Forgetting data
cannot repair their shorter-cut collision.

## Which first returns are possible?

For [the arbitrary-length interior-zero rule](../contact43/README.md),
start at **any** negative-silent tie. Count gaps in appended pairs
of units, allowing nonties and negative hits in between. A first
return ends in silence with no intermediate silent stop.

| Gap | Possible ending signs relative to the start |
|---|---|
| 1–3 | None |
| 4 | Same |
| 5–7 | Opposite |
| Every gap from 8 onward | Both |

### Counting by splitting the path

Use the reduced ratio $R=N/D$ over $\mathbf F_3(v)$ with
$D(0)=1$. The two silent states are
$S_s=(v-s)/(1+sv)$ for $s=\pm1$. A pair p,q has the
[forward update](../contact44/README.md)
$$
 A=N+pD,\qquad z=-A(0),\qquad B=(1+pv)D+qzvA.
$$
Given a reduced endpoint A,B and a pair, the inverse is
$$
 D=B-qzvA,\qquad N=(1+pv)A-pD.
$$
Both formulas specify a ratio, so cancel any common factor.
The unreduced output has at most the common factor $1+pv$
to the first power. Indeed composition with the opposite map
multiplies both entries by that factor, while the original
entries are coprime. Checking the root $-p$ and dividing once
therefore gives exact canonical states. Each pair acts bijectively
on these rational states, since z is known from the endpoint.

Let $T_l$ count rational states reached in l forward steps from
$S_1$, and $U_{r,s}$ count those reached in r inverse steps
from $S_s$. Initialize with the corresponding point masses and
sum the four edge images at each step, keeping multiplicities.
The positive row of the all-return matrix at gap n is
$$
 A_n(1,s)=\sum_R T_{\lceil n/2\rceil}(R)
                    U_{\lfloor n/2\rfloor,s}(R).
$$
A matching middle state concatenates paths uniquely. The other
row follows by negating all digits and replacing R by $-R(-v)$.
By unique decomposition at the first return,
$$
 F_n=A_n-\sum_{i=1}^{n-1}F_i A_{n-i},\qquad A_0=I.
$$
This computes the first-return counts using tables of depth
at most half the gap rounded up. No claim of fixed state size
or a constant-coefficient recurrence is needed.

[The implementation](returns.py) checks agreement through eight
with [direct first-return enumeration](../contact44/returns.txt).
[The table](returns.txt) gives gap, all returns then first returns
(same and opposite sign in each case), and numbers of distinct
forward and backward middle states per start. For example the
gap-20 first counts are 12422612 and 12342722.

### A uniform construction beyond the finite checks

The [bridge check](bridges.py) verifies the following strings.
From $S_1$ reach the constant zero by either `222111122121`
(six pairs) or `11121222122121` (seven). From zero reach
$S_1$ by `12211221212111` or $S_{-1}$ by `21122112121222`
(seven each). None visits a silent state internally. In order
$0,1,2$ the [constant-to-constant edge counts](bridges.txt)
are
$$
 C=\begin{pmatrix}0&1&1\\2&0&1\\2&1&0\end{pmatrix}.
$$
Insert any length-m walk from zero back to zero between bridges.
Constant states cannot be silent. The number of such walks
$u_m=(C^m)_{00}$ satisfies
$u_0=1,u_1=0,u_{m+2}=u_{m+1}+4u_m$ by symmetry of the last
two states. Hence $u_m>0$ for every $m\ge2$. The six-pair
entrance covers gap 13 and every gap at least 15. The longer
entrance covers 14. The table through 12 completes the sign
classification, including gaps 8–12. By sign symmetry it
holds from either start. Each sign-specific first-return count
at gap n at least 15 is bounded below by $u_{n-13}$, giving
exponential lower growth with base $(1+\sqrt{17})/2$.
This lower bound is not an asymptotic formula.

These are research proofs with finite checks, confined to the
stated interior-zero domain. They do not give full child orbit
transport, later nonnegative hits, or a cost on K11's
uninterrupted histories.

## Replay

Use Python 3.9+, C++17, GMP and assertions enabled. The cycle 44
data and cycle 43 ghost jets may be reused. With the established
72-class count, add `--representatives` after the data argument
to stop once all 72 labeled tangent classes are seen. Their
current trits are already constant by cycle 44.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B returns.py | diff -u returns.txt -
python3 -B bridges.py | diff -u bridges.txt -
python3 -B ../contact37/rows.py "$tmp/rows"
(cd ../contact44 && bash build.sh "$tmp/rows") > "$tmp/data"
python3 -B labels.py "$tmp/data" | diff -u labels.txt -
c++ -O3 -std=c++17 ../contact41/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B ../contact43/ghost.py "$tmp/wide" 111110 111120 121120 122110 > "$tmp/jets"
python3 -B controls.py "$tmp/jets" | diff -u controls.txt -
~~~
