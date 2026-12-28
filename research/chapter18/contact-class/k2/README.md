# K2 · Finite transport of actual contact

Paper III research note · [K1 definitions](../README.md) ·
[Independent roadmap](../ROADMAP.md) · [Forecasts](prediction.md)

**On the eligible word paths, 453 states suffice and are necessary
to report signed contact after each pair. Depth alone takes 267.**
This includes recognizing eligibility. A different question has a
negative answer even on five units. The entire projected graph up
to change of parameter cannot determine contact.

These are research results with finite checks, conditional on the
cited chapter windows and path reductions. There is no Lean claim.

## 1. Full projection and change of parameter

Take a K1 tie of scale M with signs x,s. Retain the signs and the
Paper I image of H below $16M$. The tangent substitution orbit of
a single nonzero projected jet is classified by its first visible
degree i and coefficient a. Indeed, discard cube terms and write
the remainder as $at^i U$ with U a principal unit. Solve $V^i=U$
one coefficient at a time through degree $16M-i-1$. Each new
coefficient has multiplier i, a unit. Substitution by $tV$
carries $at^i$ to this representative. Conversely tangent changes
preserve this leading term, and cubes stay cubes. The zero class
is separate. This upgrades the [D1 linear test](../../duality/README.md)
to a statement about arbitrary invariant functions of one class.

**Witness.** For `12112` and `12212`, $M=9$, $(x,s)=(2,1)$.
The visible heads are both $(136,2)$. More explicitly substitution
in the first projected H by
$$
 f=t+2t^2+t^4+2t^7+t^8
$$
gives the second below 144, with visible coefficients
$2,1,1,2,2$ at $136,137,139,142,143$. Yet h is 126 versus 132.
Thus at the prescribed entrance $J/d$ is $4/189$ versus $13/567$.
This rules out even nonlinear recovery from the orbit. It compares
two choices of parameter on two genuine histories. It does not
identify distinct jets by applying the same automorphism to both.

**Limits of the witness.** In the original word coordinates the
[ghost replay](projection.py) checks 120, 400 and 1760 ties at
five, seven and nine units respectively, with zero through four
leading zeros. For fixed scale and signs, equal full projected H
always gives equal depth there. The same holds when adding projected
E below $6M$. The [joint orbit search](orbit.py) found no unequal
depths with both projections identified by one tangent substitution
at five units in that sample. At relative step d it tries the next
trit of $f/t$ and checks through degree $i+d$ for each visible head i,
clamped at its own cutoff. Later digits cannot change these tests.
The sufficient relation $[H]=-sx t^{10M}[E]$ did not supply a
joint collision through nine units either. Under tangent substitution
the multiplier changes only from degree $11M$ onward, and the visible
part of E would need order at least $5M$ for this shortcut to apply.
The replay tests the relation and equal visible heads as a candidate
filter only.

The K1 pair `011111`, `0011111` has depth 126 in both cases and
378 after `11`, despite different child classes. Through seven
parent units in the sample, equal full relative H and signs always
give equal child depths for both common tie-producing pairs.
These finite conclusions leave unrestricted fixed-coordinate
recovery, joint orbit recovery and child depth descent open.

## 2. The finite state and its precision

Use the [cycle 33 domain](../../contact33/README.md). After any
initial zeros and five units initialize from the five-unit label
(first digit most significant, subtract one from each digit, add
32 for a positive zero count). Feed pairs from the alphabet
`11 12 21 22`. The next two pairs complete nine units. Thereafter
N counts further pairs. At every stop return a distinguished
ineligible symbol unless $N\ge6$ and the reverse row has two
losses, zero first constant and matching seed trit.

Write $n=M/729=3^{N-2}$ at eligible stops. Retain only the
filtration depth and leading trit of $C=\epsilon t^{-15M}H$
at the exclusive precision $15M+54n$ for H. Report $(R,c)$
where $R=(h-15M)/n$ and $c=C_{nR}$. In particular
$$
 J/d=(6561+R)/275562,\qquad\text{normalized difference trit}=-c.
$$
The surplus is always $2M/27$. This transports the first graded
term in word coordinates, without transporting the graph jet.
The exact possible R are
$$
 -729,-243,-81,-27,0,6,18,24,27,30,51.
$$
Negative failure is an actual answer. A first nonnegative hit
alone can have an unbounded insertion period even though this
answer has a finite machine.

### Why the finite bases suffice

1. By the [reverse path analysis](../../contact25/README.md#the-remaining-paths-and-the-positive-comparison)
   use the N=6 list once. For N at least 7 start at 7 or 8 and
   repeat the oriented `2211` block immediately before the final
   six pairs. The counted paths cover the domain in both directions.
2. To preserve **all negative coefficients**, use the
   [shifted pair](../../contact21/README.md#absorb-the-injections).
   The injections disappear and propagated errors are positive.
   The [loop check](../../contact25/tails.py) returns the identical
   primitive row and input trit at the cut, gaining two common
   Frobenius powers. Hence negative exponents scale by nine with n,
   preserving their coefficients. In the direct test slot i means
   $-M/3^i$. Start slot zero at one. Each sparse pair $A_i,B_i$
   for $i\ge1$ adds $-xA_i+sB_i$ there and $sA_i+xB_i$ one slot
   earlier. This is K1's centered row, including its constant.
3. When the negative list vanishes, the
   [insertion certificate](../../contact25/README.md) and
   [zero-prefix reduction](../../contact26/README.md) preserve
   earlier hits below 51 and equality at 51, with trit. Equivalently
   [cycle 31](../../contact31/README.md) places all moving paths
   among negative failures. The [cycle 33 tables](../../contact33/cost.py)
   reduce arbitrary initial zeros to the two labels used here.
   Thus the loop preserves the signed **actual** answer in every
   case. The open endpoint 54 is never needed.

### Construction and minimality

[Compile](machine.py) separate prefix trees for each label and base
length. Put a two-edge loop at each permitted insertion cut for
7 and 8. Check the orientation is unique there. Start in the union
of the three roots for the label and carry the set of possible
nodes under each input pair. This gives 85,889 reachable sets,
including the empty set. Every reachable set has at most one
terminal output value. Check 16,384 base entries and 10,752
one-insertion entries. The induction above supplies all longer words.

Start the partition by output. Refine by the current class and
the four successor classes until stable. Inductively round k
identifies precisely equality of answers on every continuation
of at most k pairs. A stable class supports a deterministic update
and distinct classes have a distinguishing continuation. Since
all are reachable from the allowed starts, this proves minimality
for Moore machines with one initialization per label, no external
length or eligibility information, and output at every stop.

| Output including recognition | Distinct starts | Reachable minimal states | Longest required distinguishing length |
|---|---:|---:|---:|
| R and c | 24 | 453 | 9 pairs |
| R | 19 | 267 | 9 pairs |

See [refinement counts and signed alphabet](machine.txt).
The states need no response jets after initialization. The number
of pairs is unnecessary even for the ratio.

## 3. What must be read at the seed?

Use the first response through degree 33 in word coordinates.
[The seed table](../../contact29/domain.py) has possible positions
18,24,26,27,28,29,30,31,32,33. On $Q_b$ a permitted linear reading
has polar coefficients zero at multiples of $3^b$, equivalently
it is killed by $C_{\rm Cartier}^b$ by [D1](../../duality/README.md).
These are coordinate readings, without a parameter invariance claim.

| Seed observation | Distinct images | Minimum linear trits for signed | Minimum for R |
|---|---:|---:|---:|
| $Q_1$ | 49 | impossible | impossible |
| $Q_2$ | 64 | 5 | 5 |
| $Q_3$ | 64 | 5 | 5 |
| $Q_4$ or full jet | 64 | 5 | 4 |

At the first layer even arbitrary decoding fails, for example on
labels 0 and 3. At the second, the explicit five readings for both
tasks are given by packed columns `0 81 47 0 27 16 9 3 0 1`
in the displayed degree order, first row least significant in
base three. At the third layer the only missing seed coordinate
is 27. **Every four-reading depth solution must use degree 27.**

For the lower bounds, take every difference of projected labels
whose initial machine states differ and normalize its first nonzero
trit to one. A linear map works exactly when its kernel avoids
all these directions. The [column search](../../contact29/search.cpp)
tries images from right to left, excluding sums killing a direction
as its last unknown is assigned. Given rank k so far it suffices
to try all vectors in that span and the next basis vector, by a
change of output basis fixing the assigned columns. This exhausts
each budget. The replay verifies successful maps on all labels.

## 4. Use and reproduction

Run from `research/chapter18/contact-class`. The
[decoder](decode.py) needs only Python and the [signed table](signed.json).
Pass the history before the prescribed transfer. Output columns
are word, R, C trit and ratio, or the ineligible symbol.

~~~sh
python3 -B k2/decode.py 122211211112112121222 211112122221221212111
~~~

Both give `51 1 1102/45927`. Rebuild with Python 3.9+, C++17,
GMP and assertions enabled. Allow several minutes for the linear
lower bounds. The seed and path tables use earlier chapter code.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
c++ -O3 -std=c++17 ../contact29/search.cpp -o "$tmp/cost"
python3 -B k2/machine.py "$tmp/cost" "$tmp/signed.json" | diff -u k2/machine.txt -
cmp "$tmp/signed.json" k2/signed.json
python3 -B k2/projection.py "$tmp/ghost" | diff -u k2/projection.txt -
python3 -B k2/orbit.py "$tmp/ghost" | diff -u k2/orbit.txt -
python3 -B replay.py "$tmp/ghost" | diff -u expected.txt -
echo verified
~~~

[Projection scan](projection.txt) · [Substitution test](orbit.txt) ·
[Machine and cost certificates](machine.txt)
