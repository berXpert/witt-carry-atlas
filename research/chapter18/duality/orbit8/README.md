# D8 · What the parent must remember

[Forecast](prediction.md) · [D6 parent classes](../orbit6/README.md) · [D7 continuations](../review7/README.md) · [K7](../../contact-class/k7/README.md#comparison-with-d7) · [Transcript](expected.txt)

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` on
`codex/vela-18-dual8`. Research arguments with finite checks.
All cuts are exclusive. The first question concerns the four D6
thirteen-unit parents with arbitrary initial zeros. The last section
uses the different D7 domain of all seventeen-unit silent ties.

**Five additional trits suffice with parent labels. Six are needed
without them.** These minima predict the next full orbit or a nontie
for any supplied unit pair. They count information beyond a given
parent orbit. The readings attaining them use the original word
parameter. Even the orbit of both unprojected parent responses
at the existing cuts cannot supply the missing information.

## What is predicted

Fix initial zero count z and suffix w from the following list, in
the order used by [memory.py](memory.py).

| Index | w | x = s | Parent trit |
|---|---|---:|---:|
| 0 | 1211111121222 | 2 | 2 |
| 1 | 1211112121222 | 2 | 1 |
| 2 | 2122221212111 | 1 | 1 |
| 3 | 2122222212111 | 1 | 2 |

At either stop observe the simultaneous orbit of E,H modulo cubes
under either orientation, with relative cut L from $4M,14M$.
The given parent has $M=729,L=1458$. With labels it identifies
$(w,q_{12}(z))$. Here $q_{12}$ sends 6,9,12 to their predecessors
and otherwise equals $\min(z,14)$. Without labels also merge
complementary indices $w,3-w$ of equal representative at least 3,
using indices for w. These are precisely the D6 identifications.

The answer requested of the predictor is a function of the next
pair, stored **before** the pair is known. At the child $M=2187$.
A first digit s returns a nontie. For $(-s,-s)$ the parent with
labels determines the whole child orbit through $L=4374$. For
$(-s,s)$ this holds exactly through 3889. At 3890 five and six
zeros before suffix 0 split. These statements follow from the
[D7 classifications](../review7/README.md). They concern orbits,
so a coordinate value in a freely chosen parameter is not requested.
The sign itself suffices for strict future contact on the K7 domain,
including nineteen units. Without labels the two signs of a merged
parent can be distinguished already by the nontie decision.

At full precision the required refinement within each fixed suffix
is $q_{256}(z)$, which sends 252 and 255 to their predecessors
and otherwise equals $\min(z,257)$. The extra state count is the
largest number of distinct answer functions above one parent.
Necessity follows from distinguishability and sufficiency by
numbering these functions locally at each parent. The largest
labeled fiber is $q_{12}=14$, with $257-14+1-2=242$ distinct
answers. Forgetting labels doubles it, since opposite signs
disagree on which first digit gives a tie. Thus the minima are
five and six ternary digits. My six-trit labeled forecast overlooked
the two mergers that bring 244 below 243.

### When more memory becomes necessary

[costs.py](costs.py) recomputes the canonical residual on the
$(-s,s)$ branch. For each L it counts distinct prefixes within
each labeled parent, identifying reversal by taking the lesser
of a prefix and its reversal. This commutes with truncation.
D7's full classification covers every z above 257 by that last
representative. The other branch is constant within the parent.
All four fibers with $q_{12}=14$ attain the same maximum at
each L, so forgetting labels doubles the maximum at every cut.

| First L | Largest labeled fiber at L | Extra trits with labels | Extra trits without |
|---|---:|---:|---:|
| Through 3889 | 1 | 0 | 1 |
| 3890 | 2 | 1 | 2 |
| 3896 | 4 | 2 | 2 |
| 3899 | 5 | 2 | 3 |
| 3911 | 11 | 3 | 3 |
| 3917 | 14 | 3 | 4 |
| 3947 | 29 | 4 | 4 |
| 3971 | 41 | 4 | 5 |
| 4055 | 83 | 5 | 5 |
| 4133 | 122 | 5 | 6 |
| 4374 (endpoint) | 242 | 5 | 6 |

The costs persist up to the next listed change. Fiber sizes can
grow within an interval.

## Sharp additional measurements in word coordinates

Read the noncube coefficients of E in the **word parameter**, at
relative offsets below 1305 (absolute cut 4221). This suffices
for both models. The following constructions use the given parent
orbit to choose readings. They do not claim one fixed linear map
independent of the parent.

* **With labels**, fix w. The 258 rows of this prefix for z from
  0 through 257 have rank 258 over the ternary field. All later
  prefixes equal the last one. Let P have these rows and construct
  a right inverse J by pivot columns. Let Y have the five ternary
  digits of the zero-based rank of $q_{256}(z)$ among its 256
  values, reduced modulo 243. Read the five columns of JY against
  the actual prefix. Since $PJY=Y$, this returns the intended
  code. Within each known $q_{12}$ it is injective on the required
  classes, checked by exact lookup.
* **Without labels**, in a merged parent the coefficient at offset
  785 is 2 for sign 2 and 0 for sign 1. This recovers w because
  the given parent identifies the complementary pair. Now use
  the five linear readings. The sixth reading is needed in the
  worst case by the 484-state bound.
* **Individual coefficients only**, chosen adaptively, cost exactly
  six queries in either model. The reproducible tree in memory.py
  tries the most balanced split first, breaking ties by offset.
  It backtracks when the remaining depth cannot separate the
  labels. The checker walks every row down the resulting tree.
  For the labeled lower bound, use suffix 0 and one row per
  $q_{256}$ above $q_{12}=14$. Across **all** 1458 offsets the
  smallest possible largest first branch has 82 answers. Four
  further trits distinguish at most 81. The unlabeled count
  already rules out five queries.

### Why a shorter prefix or a coordinate-free parent fails

Take suffix 0 with 256 and 257 initial zeros. The labeled parent
agrees while the next full orbit for `12` differs. Write
$A=t^{1458}a$ and $B=t^{2916}b$. The two stripped a rows first
differ at 1304, their stripped b rows agree below 1458, and the
projected E rows first differ at 1304. This proves the claimed
prefix bound, even if b is supplied at full parent precision.

There is a stronger obstruction. **The same pair agrees up to one
common tangent substitution on the unprojected A and B jets**
below absolute cuts 2916 and 4374. In a the first positive degree
is 648 and first noncube degree 782. In b the first noncube degree
is 1268. Use $f=t(1+O(t^{522}))$. Every absolute cube monomial
moves by at least $3\cdot522>1458$ degrees by Frobenius. Every
noncube term of B moves outside its window. The first noncube
absolute degree of A is $I=1458+782=2240$. For each
$d=522,\ldots,675$ in turn, the new coefficient of $t^d$ in f/t
changes the degree $I+d$ coefficient by I times its leading trit,
a unit. This matches every remaining A coefficient, including cube
destinations. Earlier matches persist. The given E,H projections
add no obstruction to this same substitution, since their defining
polynomials at the parent cuts are determined by these raw cuts
as in the [D5 precision audit](../orbit5/README.md#precision-audit).
Thus adding any simultaneous invariant of those two raw jets
still cannot predict the next full orbit.

## Seventeen units · sharp cuts and fixed slots by head

Use [D7's notation and canonical reduction](../orbit7/README.md).
Once the E head offset i is known, count one reading for a (head
trit), b (negative head ratio), or any individual $z_k$ in D7's
retained canonical vector. Orient its first nonzero odd slot to 1
when present. This is a fixed-coordinate selection problem on
the resulting signature. The counts exclude the work of forming
the signature. They are not linear probe counts on the original jets.

| i | Sharp relative cut | Minimum fixed readings | One optimal choice | Individually indispensable in the D7 window |
|---|---:|---:|---|---|
| 7046 | 12807 | 3 | b, 1368, 1386 | 1368, 1386 |
| 7054 | 12792 | 1 | 1363 | none |
| 8036 | 11709 | 2 | 702, 756 | 756 |
| 8074 | 12149 | 3 | a, 900, 1158 | 900, 1158 |

The other six heads require no further readings. At 7054 the
single slot is the unique one-reading solution. Later slots
together can replace it if the full D7 window is supplied.

[slots.py](slots.py) reconstructs the 268 suffixes at each of
0–11 initial zeros. They already realize 60 distinct D7 signatures.
The [D7 exhaustive transcript](../orbit7/expected.txt) has exactly
60 on the whole domain and D7 determines depth from each. Hence
this subset suffices even for statements about alternative slots.
For every pair of signatures with different depth, mark each
coordinate that distinguishes it. A set works exactly when its
union of marks covers every such pair. Enumerate sets of up to
three distinct masks. The transcript lists all minimum solutions
by interchangeable columns, using −2 and −1 for a and b. A pair
differing in just one coordinate certifies indispensability.

Finally take the latest first difference over those pairs in
prefix order. Each lower witness has equal a,b and a common
canonical prefix before the stated endpoint. Orientation commutes
with restriction since a prefix with no odd term is unchanged.
D5's triangular extension therefore gives a common parameter at
one less precision. D7's rules use only the indicated cut in
each row. These are sharp joint cuts conditional on the head.

## Reproduction

From the repository root with Python 3, NumPy, C++17, GMP and
pkg-config, run

~~~sh
bash research/chapter18/duality/orbit8/replay.sh
~~~

The replay reuses D6 complete rows, D7 child arithmetic and D7's
seventeen-unit generator on two batches of six zero counts. The
coverage argument for the short slot replay uses D7's complete
signature count. No interior zeros or new stopping lengths are
assumed.
