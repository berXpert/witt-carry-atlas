# K4 · Which sparse states have the same future?

Paper III research note · [Forecasts](prediction.md) · [K3](../k3/README.md) · [K2](../k2/README.md) · [Roadmap](../ROADMAP.md)

**A single rational function determines all future unsigned negative
outcomes, and every distinct function has a distinguishing continuation.**
For signed outcomes keep the first sign as well. At five units one
additional trit suffices to initialize K2 for actual signed contact on
eligible paths. Three different answers above one ratio force that trit.

These are research results under the chapter's response and realization
theorems. The proofs below separate arbitrary continuations, eligible
continuations, and the finite orbit sample. No Lean result is claimed.

## 1. The exact quotient for arbitrary continuations

Allow any initial zeros followed by an odd number of units. Use
the [sparse lists](../../support/README.md#support-lemma) A and B,
with $x=A_0=\pm1$ and $\beta=B_0$ possibly zero. At level j and
scale $M=3^j$ the entries are read at $3M-M/3^i,5M-M/3^i$ for
$i=0,\ldots,j$. Pad by zeros. Compare histories by the answers
after **every** continuation by unit pairs, including the empty
one. The answers are nontie, negative silence, or first nonzero
negative slot i, optionally with its centered graph trit $c_i$.
Slots report normalized offsets $-3^{-i}$ in units of the current
scale. Where the [K1 transfer](../README.md) applies, such an i
gives $J/d=(9-3^{-i})/378$ and normalized difference trit $-c_i$.
A silent negative graph does not give the first nonnegative hit.

In a slot variable u separate from the arc parameter, set
$$
 X=\sum A_i u^i,\qquad Y=-\beta+\sum_{i\ge1} B_i u^i,
 \qquad R(v)=x\,Y(xv)/X(xv).
$$
Only the second constant changes sign. The denominator is a unit
at zero. Equality of R means rational function equality, equivalently
equality of all Taylor coefficients. These slots are intrinsic under
common order-one substitution by [K3](../k3/README.md).

**Theorem.** Unsigned future equivalence is exactly equality of R.
Signed equivalence is exactly equality of $(x,R)$. For example the
different lists of `111112111` and `111221111` both have $x=2,R=1$.
Thus even on genuine ties at the same scale the quotient is proper.

### Pair update and output

Append p,q and put $z=\beta-p$. In the shifted coordinates of
[cycle 21](../../contact21/README.md#absorb-the-injections) the
[sparse update](../../cost33/realization.md#the-pair-action) reads
$$
 Y'=Y+pxX,\qquad X'=(1+pxu)X+qzuY'.
$$
This gives the correct new constant $-z$ and first-slot injection
$p-qz^2$. Substituting $u=xv$ gives
$$
 R'=\frac{R+p}{1+v(p+qz(R+p))},\qquad \beta=-R(0).
$$
At a tie $s=\beta\ne0$ write $C(u)=\sum c_i u^i$. By the K3 row,
$$
 uC=(s-xu)X+(x+su)Y,\qquad
 vC(xv)=xX(xv)\big[s-v+(1+sv)R\big].
$$
The multiplier $xX(xv)$ has constant one. Thus negative silence
is exactly $R=(v-s)/(1+sv)$. Otherwise, if the bracket starts
at degree $i+1$ with trit a, the answer is $i,c_i=x^i a$.
The extra x in the signed state records this parity. All formulas
apply through intermediate nonties by skipping the tie reading.

### Why no further identification works

Different constants give different tie membership immediately
or after choosing p equal to one of the two nonzero constants.
For equal constants the pair acts on both ratios by the same
fractional linear map. Its determinant $1+pv$ and both denominators
are units. Consequently the order of the difference is preserved
exactly, also through nonties.

Suppose the first difference is in degree $d\ge1$. Steer the
first history to a tie of sign s with
$R=(v-s)/(1+sv)\bmod v^{d+1}$. This is possible by the
[any-start sparse realization](../../synthetic2/README.md#16-realization-when-the-word-length-varies):
choose X constant x and solve for the desired coefficients of Y.
The first history is clear through slot $d-1$ and the other
hits exactly there. This distinguishes even unsigned answers.
Finally if R agrees but x differs, steer the common ratio to
$(v-s+v^2)/(1+sv)$ through degree two. Both hit slot 1 with
opposite trits. This proves both converses.

## 2. Finite width and distinguishing length

At width m inspect only slots $0,\ldots,m-1$ of C, reporting
clear if none survive. Use $R\bmod v^{m+1}$. The proof above
applies unchanged except that width one cannot see odd slots.
Every ratio prefix occurs for either x, since arbitrary lists
through slot m occur at sufficiently large common levels. Hence
the minimal number of states with all starting signs allowed is
$$
 3^{m+1}\quad\text{unsigned},\qquad
 \begin{cases}9&m=1,\\2\cdot3^{m+1}&m\ge2\end{cases}
 \quad\text{signed}.
$$
Here states are counted after initialization. In particular no
finite machine gives all unbounded negative outcomes on arbitrary
paths. K2's finite result uses its eligibility restriction.

The [independent finite check](future.py) starts with every full
list through m. It evaluates the sparse row, checks the ratio
update, and refines by the four successors until stable. It
compares the entire partition with the predicted one.

| m | List states | Unsigned | Signed | Largest shortest suffix, unsigned / signed |
|---:|---:|---:|---:|---:|
| 1 | 54 | 9 | 9 | 1 / 1 |
| 2 | 486 | 27 | 54 | 2 / 2 |
| 3 | 4,374 | 81 | 162 | 4 / 3 |
| 4 | 39,366 | 243 | 486 | 5 / 5 |

**Linear worst-case length.** Let L be the maximum, over
distinguishable width-m states, of the shortest distinguishing
suffix length in pairs. For either output and $m\ge4$,
$$
 3^m\le 2\frac{4^{L+1}-1}{3},\qquad L\le20m-29.
$$
For the lower bound fix x. For each prefix modulo $v^m$ compare
two extensions differing in degree m. A distinguishing suffix
must send the prefix to a tie clear through slot $m-2$.
Only two target prefixes work, one per s. Each pair permutes
the prefixes since the updated constant recovers the old one
and the fractional linear map is invertible there. Count all
suffixes of length through L, including the empty one.

For the upper bound the [replay](future.txt) gives directed
distance at most nine back to the constant seed through slot
three, by reverse breadth-first search on all $3^7$ lists at
each x. Now use the [linear coverage construction](../../cost34/coverage.md#targeting-both-lists).
Its nine-pair prefix needs only the constant seed through slot
three. Its first and second adjustable blocks correct the
higher input slots regardless of their values. Thus from any
start we may prescribe the whole width-m target in at most
$9+(20m-38)$ pairs. Apply the distinguishing targets of §1.
This argument uses the actual two-block construction, since a
return through slot three alone does not reset higher slots.

## 3. The extra measurement for positive contact

At five units take the signed ratio state. Here A with a degree
subscript in a reading denotes the **original response coefficient**
in word coordinates. Supply the remaining unit pairs to the
[K2 machine](../k2/README.md), with its ineligible answer included.

**Theorem on K2's domain.** The five trits
$$
 x,\ R_0,\ R_1,\ R_2,\ A_{27}+A_{29}
$$
determine the K2 start, for every number of initial zeros.
Even given the whole signed ratio, the extra observation needs
at least three values. Among observations of the first response
by degree, inclusive degree 29 is necessary and sufficient here.
The final trit is a word-coordinate reading. No invariance of
that reading under arbitrary reparametrization is claimed.

Use the common suffix `1112211221212111`. These three seeds
all have $x=2,R=2$. Each resulting tie passes negative silence.

| Seed | Extra trit | K2 offset in units M/729 | C trit | J/d |
|---|---:|---:|---:|---:|
| `11122` | 1 | 18 | 2 | 731/30618 |
| `12211` | 0 | 27 | 1 | 122/5103 |
| `012211` | 2 | 18 | 1 | 731/30618 |

The last two agree on the whole sparse state and on the first
response through 28. Their depths differ. The first two agree
also on the absence of initial zeros, so adding just the zero
bit to the ratio fails. If that bit is given, $A_{24}$ suffices
as the one further trit.

For the upper bound the [seed replay](seed.py) takes the 64
[cycle 29 labels](../../contact29/domain.py) and the K2 starts.
It checks all repeated keys lead to the same state. The
[36-entry lookup](seed.txt) lists `start`, the five trits in
order, and the zero-based K2 state number in [signed.json](../k2/signed.json).
The reduction to two zero-count classes and the all-length
conclusion use the earlier label and machine results. The
[ghost control](silent.py) checks the three rows via K1's
nine-unit projection and direct five-unit readings.

**Linear cost over the ratio.** For degree-two list polynomials,
agreement of R through degree four implies equality by cross
multiplication. In the actual label table width two already
gives the same partition as width four. Over this state a single
linear reading through 33 fails on $Q_1,Q_2,Q_3$ but succeeds
on $Q_4$ (the full jet here). In particular the degree-27
coordinate is essential for one linear reading. Two readings
$A_{29},A_{32}$ suffice even on $Q_1$. At width one a single
linear reading fails even on the full jet. The exhaustive check
tries every ternary coefficient vector on the ten possible
degrees after deleting multiples of $3^b$. Each difference of
labels sharing a ratio key but requiring different starts must
pair nontrivially with the vector. This is a conditional cost
given the ratio trits, separate from K2's linear initialization
cost for a decoder given only A.

## 4. D4 controls and the remaining orbit question

The [thirteen-unit replay](silent.txt) tests all four silent
unit strings with each of zero through four leading zeros. At
$M=729$ the joint projected cuts are 4374 and 11664. Every one
of the 20 histories has $h=10962$, giving offset 27. Thus
there are **no unequal-depth pairs** for the planned D4
stabilizer test. This sample provides no evidence for deciding
between different depths. The 6,720 signed full parent H jets
at eleven units in the K3 sample are distinct. The 20 immediate
parents are among them. Hence full H to child depth has no
collision test with distinct parents in this sample either.

As a separate signed test, 50 pairs with matching signs and
different C trits all separate in fixed projected H. All survive
the safe tangent shifts. In offsets relative to $4M,14M$ the
heads are $(782,2),(782,1)$. Shifts 7290 and 7776 yield
$(1268,1),(1376,1)$. Shift 7884 shortens the cut to 1403
and gives $(1394,1)$. Shift 7902 leaves silence below 1403.
Agreement there is insufficient for equality of orbits by
[D4](../../duality/orbit4/README.md). The exact signed stabilizer
comparison and wider zero sample were coordinated with D5.

## Replay

Run from `research/chapter18/contact-class` with Python 3.9+,
NumPy, C++17, GMP and assertions enabled. The finite partition
test includes both K3 padded witnesses at insertion counts
0, 1, 2 and 10 and the two cycle 33 controls.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B k4/future.py | diff -u k4/future.txt -
python3 -B k4/seed.py | diff -u k4/seed.txt -
python3 -B k4/silent.py "$tmp/ghost" | diff -u k4/silent.txt -
echo verified
~~~
