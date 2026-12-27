# Chapter 17 · Three objects, one shadow

*What must survive when the number itself can disappear?*

[Roadmap and return points](ROADMAP.md) · [Reproduce the experiments](../../CHECKS.md#chapter-17) · [Chapter 16](../chapter16/README.md)

Start with a ternary word. Read a few coefficients of its Witt carry
response. The same readings can tell us which word we saw, whether a
child carry was delayed, or whether we can still recognize that delay
after losing readings. A single rank measurement can hide all three
distinctions. The goal of this chapter is to find which structure
each question really requires.

## Shared multiplication and depth

**Two coefficients that agree within all 78 short pairs reduce the
twelve-digit repair to one product.** Degrees 729 and 954 change the
weights applied to the differing readings. Six raw inputs are necessary
and sufficient at this cost. With [the original four inputs](circuits/README.md),
the published map costs four products, a different quadratic triple
needs three, and a cubic triple needs two.

The [scaling study](scaling/README.md) tests the two seed families at
every even length from six through twenty. With only readings that
change on a short pair, minimum depth reaches two at sixteen and
twenty. Admitting the full window reduces both to one. The exact
multiplication counts at these two lengths remain open.

From the repository root, run both finite checks with Python 3.10+,
NumPy, g++ and GMP development libraries. Keep assertions enabled.

```sh
sh research/chapter17/circuits/replay.sh
sh research/chapter17/scaling/replay.sh
```

## Cycle 6 · The 68 ancestors and the final two

**The first three digits disappear from the rule selecting 68 stems.
They decide the last tie.** In the two seed families, write the
twelve-digit stem as 120 or 210, one digit b, then four pairs
$p_i q_i$. Put $g_0=b$ and subtract each p in turn modulo three.

The [digit rule](stems/README.md) requires b = 2, two ones and two
twos among the p digits, and a zero weighted sum of the q digits
with weights $g_1$ through $g_4$. This gives 34 stems per branch.
On these stems the new difference is a leading monomial minus the
cube of the old difference through 80595. [Lean](formal6/README.md)
proves how the change indices shift given precision and no overlap.

The [next cancellations](last/README.md) reduce 68 to 22, 10 and
then four. The remaining pattern is 12022?121122 or 21022?121122.
Digit six is free because the first running residue is zero. At
80190 the 120 contributions sum to one and the 210 contributions
cancel. This leaves **210221121122 and 210222121122**. Append
11211211 versus 11221121 to each. Both pairs differ at 78732,
80352, 80514 and 80568.

The [global exclusion](exclusion/README.md) keeps just 87 positions
through 80567 to leave only those two pairs. Adding 80568 removes
both. The wider suffix test covers all 1,470 previous misses, whose
last fourth difference occurs at 80316. These are finite results
on the 262,144 words at twenty digits. The [three costs](forecast/README.md)
stand unchanged. At 80568 there are 251,112 distinct transcripts,
scalar flag rank three and zero extra symbols for three known losses.

## Cycle 5 · The fourth difference

**The digits predicted the last vulnerable pair's exit while missing
1,470 earlier pairs.** In the two families starting 120 and 210
followed by units, a pair with opposite flags stops being vulnerable
to three known erasures exactly when its fourth difference arrives.
The [Lean proof](formal5/README.md) turns coverage and a final witness
into a sharp threshold.

At eighteen digits the [six-digit carry](fourth/README.md) explains
the nine-degree gap. Both singleton families change at 26856. The
210 branch skips 26811, making 26856 its third change. Two cubings
send adjacent seed offsets 8 and 9 to 72 and 81 from degree 26784.
The second branch therefore needs degree 26865.

At twenty digits the [frozen forecast](forecast/README.md) predicted
80136, 80352, 80514 and 80568 for zero through three erasures.
The [full census](twenty/README.md) confirmed all four. It found
4,577 short pairs at 80136, including all 3,107 predicted pairs.
The last missed pair exits at 80316. For the two final survivors
a new leading term moves the previous fourth difference to fifth.

| At twenty digits | First flag separation | First protection against three losses |
|---|---:|---:|
| Last degree | 80136 | 80568 |
| Distinct transcripts out of 262,144 | 250,172 | 251,112 |
| Direct scalar flag rank at the middle | 3 | 3 |
| Minimum extra linear symbols for three losses | 4 | 0 |
| Minimum with arbitrary functions | 3 | 0 |

The [repair schedule](forecast/README.md#fixed-window-cost-for-three-known-erasures)
also separates the point where three linear symbols suffice (80244)
from the point where they can all be copies of one sum (80271).
The calculations are finite. A prediction at a new length still
needs a way to exclude every later competitor.

## Cycle 4 · Where the words can still differ

**Every vulnerable pair shares exactly thirteen digits.** At the
first flag cutoff 26784, the 27 pairs in the eighteen-digit family
split at digit 14. Twelve digits give a natural starting point
because the final six digits are three two-unit steps. The first
digit of those six agrees too.

The [prefix proof](prefix/README.md) keeps degrees divisible by 27,
then 9, then 3. Each finer set exposes differences hidden at the
coarser scale. The candidate count falls from 462 to 30 to 27.
All changes of the survivors are on the coarsest scale.

The [suffix calculation](suffix4/README.md) derives four patterns
from eight-digit seeds and the two-unit recurrence. The patterns
give eight ways for a pair to differ. Requiring exactly one changed
summand in each forces the ternary sum

$$C=a_{26568}+a_{26649}+a_{26784}.$$

Two other minimum triples work with restricted signs. [Lean](formal4/README.md)
certifies the exact choice and repetition argument given coverage
and base separation. The arithmetic exclusions are finite computations.

**Protection can finish while reconstruction is still impossible.**
With three known erasures, the [optimal appended count](prediction/README.md)
falls from three to two, one and zero at 26838, 26856 and 26865.
Only 62,836 transcripts distinguish the 65,536 words at that last
cutoff. The scalar flag still has middle rank three over the ternary
field. Across the nine-digit cut each side attains all residues,
so the nonzero flag contains a permuted three-by-three off-diagonal
ones matrix of determinant 2, and factors through three states.

## Cycle 3 · A third residue and its limits

**A third ternary residue predicts a partner for a particular pattern.
One extra ternary register cannot classify vulnerability in general.**
Both statements refer to the two seed families unless a narrower
prefix is specified. In this cycle a vulnerable word has an opposite
flag partner within three coefficient differences.

[Partner proof](signs/README.md) · [State lower bound](memory/README.md) ·
[Interior coefficients](interior/README.md) · [Eighteen-digit test](holdout/README.md) ·
[Lean verification](formal3/README.md)

Start with 2101 and append unit pairs p,q. Initialize
$(\beta,h,c)=(1,0,0)$. Update β first. Then subtract
$\beta(p-q\beta^2)$ from h and $q\beta^2$ from c in the ternary field.
Take a ten-digit prefix with β = 2 and append either 112122 or 211212.
The flags are opposite and the first response minus the second is

$
t^{8748}+h t^{8874}+c t^{8892}
$

through degree 8892. Thus the digits determine the locations and signs
of all differences for this construction. The scaled law extends to
longer prefixes. A second construction proves the scaled cutoff itself
has opposite-flag collisions from length eighteen on, for even lengths.
This explains why a cutoff for computation must be checked separately.

| Length and first flag cutoff | Vulnerable words | Minimum extra register values | Linear checks for three losses |
|---|---:|---:|---:|
| 12 at 990 | 80 | 3 | 4 |
| 14 at 2970 | 140 | 4 | 3 |
| 16 at 8892 | 1,614 | 12 | 4 |
| 18 at 26784 | 42 | 3 | 3 |

The extra register is measured in a one-pass reader with seed, position,
β and h free. It can use fitted transitions. A separate [Lean obstruction](formal3/README.md)
excludes one extra trit given the fourteen-digit table. The two types of
cost in the last columns answer different questions.

At eighteen digits, all 27 short pairs differ at exactly one of 26568,
26649 and 26784. Repeating the sum of those three readings once per
loss protects flag and gap for up to three known erasures. At the same
cutoff word identity and delayed sign can still be ambiguous. Return
to the [roadmap](ROADMAP.md) for the question this leaves open.

## Cycle 2 · Predicting the 80 words

[Direct digit test](digits/README.md) · [Localization and the sixteen-digit test](localization/README.md) · [Last-digit law](flip/README.md) · [Lean scope](formal/README.md)

The block test selects all 80 endpoints without evaluating a response.
It was fitted to the twelve-digit census. A separate calculation from
shorter prefixes reproduces the 78 pairs, predicts a first flag endpoint
of 8892 in the sixteen-digit family, and identifies six extra degrees
which remove 1,107 of the 1,278 vulnerable pairs. The arithmetic reason
for the two-prefix restriction is still open.

## Start with nine words

Choose three coefficients. For each of the six choices below, the
two numeric cut ranks are (3,3). Remove any one reading and they are
(3,2). Even the ranks of the three individual readings agree position
by position. Yet the answers change every time we change one degree.

| Degrees | Recover the word now? | Detect cancellation now? | What survives any one loss? |
|---|---|---|---|
| 2, 9, 19 | No | No | Neither |
| 2, 14, 19 | Yes | Yes | Neither |
| 2, 14, 18 | No | Yes | Neither |
| 3, 14, 18 | No | Yes | Flag only |
| 3, 14, 19 | Yes | Yes | Flag only |
| 11, 14, 19 | Yes | Yes | Both |

For example at 3, 14, 18 the words 12 and 21 both read 012.
They have the same flag. The two positive words read 110 and 200,
each separated from every negative word in at least two positions.
Lose any one position and the flag still survives. The [nine-word
experiment](geometry/README.md) checks all 969 triples. Here the
common shadow is the collection of ranks under *all* deletions.

## Three mathematical objects

Write $R_S(w)$ for the numeric parent coefficients in a schedule S.
Let $p,q$ be the orders obtained by appending digits 1 and 2. The flag
is $F(w)=[p\ne q]$ and the gap is $G(w)=|p-q|$.

1. **Reconstruction.** The fibers of $R_S$ partition the words.
   Can two different words give the same transcript? Injectivity
   requires singleton fibers.
2. **Computation.** The scalar tensor F assigns a value directly to
   each digit tuple. Can F be decoded from the readings? It must be
   constant on every fiber. Its cut ranks instead measure the cost of
   computing that tensor in a specified layout.
3. **Protection.** Join two words when their labels differ. Mark
   each edge with the positions and values of its reading differences.
   Which short edges remain? For nonlinear repairs retain the endpoints
   too. Differences alone can lose information about the repair.

For a target L let $d_L$ be the minimum Hamming distance of transcripts
over pairs with distinct L. Any r known erasures are tolerable exactly
when $d_L>r$. Erasing all differing positions proves necessity. For
sufficiency every surviving transcript has a unique label. This uses
the [Chapter 16 distance criterion](../chapter16/protect/README.md).
The new calculations below have no Lean verification.

## How much redundancy buys protection?

At twelve digits keep degrees 2 through 990 inclusive. A check is
computed before the losses and can itself be erased. All 531,441
words are allowed. The flag and gap have the same minima in this table.

| Known erasures | Extra raw coefficients from 991–1151 | Linear checks | Quadratic checks | Minimum linear map rank |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 1 |
| 2 | 3 | 3 | 2 | 2 |
| 3 | 4 | 4 | 3 | 3 |

- [Full census](twelve/README.md). Only 78 unequal-gap pairs have
  distance at most three. All 78 change the flag. Two partitions
  reproduce this list using a shared arithmetic generator. The middle
  numeric cut still has rank 729 after any three deletions. The direct
  flag rank is 23. Even full rank can coexist with a lost flag.
- [Projective plane](protection/README.md). Three coordinates support
  every ternary projective direction in three variables. This forces
  linear checks to carry independent information. The optimal schedules
  use only four original readings. The [quadratic search](protection/quadratic.md)
  removes the extra symbol using those same four inputs. The locality
  restriction matters because a decoder allowed to use the entire window
  could always repeat the flag itself.
- [Origin of 162](ancestry/README.md). All 80 endpoints start with
  120 or 210 followed by nine units. A research proof gives the positive
  gap $2\cdot3^k$ after a four-digit seed and k unit pairs. Why all
  short differences land in this family remains open.
- [Fourteen-digit test](scale/README.md). Restrict both lengths to
  those families. The direct flag rank stays three and the gap triples,
  but the linear minima fall from (1,3,4) to (1,2,3). This is a family
  test on 4,096 words at fourteen, not a census of the full tree.

The comparison with arithmetic tensor geometry motivates the cut
measurements. The arguments here use matrix factorization, finite
field arithmetic and Hamming distance. They do not invoke an adelic
comparison theorem.

**Return point.** [Which short differences can the arithmetic produce?](ROADMAP.md)
This connects the projective obstruction to its origin in the digits.
