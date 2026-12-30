# Proposed chapter 18 · Choosing the next coefficient after a loss

**How much of the surviving transcript must we consult to choose a
single replacement coefficient?** The six-bit example below forces one
bit of dependence on the observed values. The same amount of feedback,
measured in field symbols, suffices at every feasible binary and ternary
length under the Chapter 15 prefix and tail results.

This is a proposal with a pilot research argument. It has no assigned
chapter number in the claim register and no Lean certification.

## The experiment

A reader has access to the response polynomial of an unknown length-$m$
word over $\mathbb F_p$. Request the $m$ distinct [Chapter 15 pivots](../../chapter15/README.md#151-reconstruction-at-infinity)
$D_i=p^n-p^i-(p-1)(n-i)$, $n=m+1$. Write $a_j=[t^j]A_w$. At most one request can be erased,
and its location is known. If a pivot is lost, request **one other
ordinary degree** from the same polynomial. The loss budget has been
spent. Repeating a degree is forbidden. Decoding can use all received
values. Count attempted readings, including the lost one, separately
from the number of degrees one must be prepared to read.

For each erased index, preselect up to $s$ surviving pivots whose
values determine the replacement address. Let $s$ be as small as
possible in the worst case. At $s=0$ the erased index alone selects
the address. With $s=1$, one further field value can select among
at most $p$ addresses. For fully adaptive selection $s\le m-1$.
A fixed extra degree, the subject of C15.9, cannot even depend on
the erased index. An installed set with no access to further
coefficients remains a separate [fixed-schedule problem](../../chapter15/erasure/README.md).

For a given loss there are $p$ possible words per surviving pivot
transcript, by C15.2. A candidate address works precisely when its
column is a permutation on those $p$ words. Intersect the sets of
working addresses over all transcripts agreeing on the selected $s$
values. Each intersection must be nonempty. This tests dependence on
the selector values while preserving the decoder's full information.

## Six bits settle the first separation

The following schedule uses the **raw** surviving values. The
[replay](feedback.py) checks every fiber of all 64 words against
all ordinary slots 0 through 127.

| Lost degree | Read next |
|---:|---|
| 120 | 118 |
| 119 | 82 if $a_{120}=0$, otherwise 103 |
| 116 | 107 |
| 109 | 106 |
| 94 | 91 |
| 63 | 60 |

For loss 119 the intersection over all 32 fibers is empty. Thus
$s=1$ is exact for these pivots. Seven attempts suffice, and erasing
the first answer leaves at most $2^{q-1}$ transcripts in any
deterministic decision tree of depth $q$, forcing $q\ge7$.
[Fixed schedules](../../chapter15/sixbit/README.md) need nine readings
with replacement allowed and ten retaining all pivots. This policy
uses **thirteen possible addresses** including the six pivots. It
saves attempts when the polynomial remains accessible. The larger
set of possible addresses matters if each must be installed.

## Why one survivor suffices at all binary and ternary lengths

**Research deduction with a finite check.** For $p=2$, $m\ge3$ and
$p=3$, $m\ge1$, the worst-case query count is exactly $m+1$ and $s\le1$.
The lower bound follows by erasing the first answer as above. The
impossibility at one and two binary digits follows from the
[pairs differing at just one degree](../../chapter15/erasure/README.md#cost-in-the-measured-range).

1. For the first $t$ digits use the following finite checks on all
   $p^t$ prefixes. The offsets are below $D_1$. In both rows the
   width is $D_1-D_{t+1}$, so by C15.1 later digits affect none
   of these readings.

   | $p$ | $t$ | Pivot offsets | Width | Levels tested | State return |
   |---:|---:|---|---:|---|---|
   | 2 | 4 | 0, 1, 4, 11 | 26 | 5–64 | 32 to 64 |
   | 3 | 3 | 0, 4, 20 | 72 | 4–202 | 40 to 202 |

   For each lost prefix pivot the checker tries the index alone,
   then each single surviving pivot as selector. All intersections
   required by some choice are nonempty. It uses [direct reversed ghosts](../../chapter15/boundsreview/windows.py)
   with the zero-prefix response subtracted. The reader can subtract
   this known constant when addressing the table. The ordered lag
   returns and stable transitions in the [binary](../../chapter15/erasure/bounds.md#binary-and-ternary-prefixes)
   and [ternary](../../chapter15/minima/ternary.md) arguments extend
   these checks to later levels. For example the ternary width-72
   exceptions to $s=0$ occur at level 7 and at $11+27j$, $j\ge0$,
   for losses at offsets 0 and 4 respectively. These are restrictions
   to the prefix window. The six-bit test used the whole polynomial.
2. After a lost prefix pivot, the new reading and surviving prefix
   pivots determine the prefix. Read off the rest using C15.2. For a
   loss at $i>t$ the first disagreement between any two candidates is
   exactly $i$, by triangularity. Use the [tail proof](../../chapter15/erasure/bounds.md#slots-after-the-prefix)
   with $r=n-i$. In binary use $D_i-1$ for even $r$ and $D_i-3$
   otherwise. In ternary subtract 1, 3 or 4 according as $3\nmid r$,
   $3\mid r$ but $9\nmid r$, or $9\mid r$. These addresses distinguish
   every such pair and are strictly between consecutive pivots.
3. The full small searches cover binary $m=3$ and ternary $m=1,2$
   directly. No assertion about unknown errors or two losses follows.

## The first obstruction at a larger prime

For $p\ge5$ the [large-prime offsets](../../chapter15/erasure/bounds.md#primes-at-least-five)
reduce the one-value question to **losing the first pivot with $p\mid m$**.
At later exceptional slots $2\le i<p$ with $p^2\mid n-i$, the first
digit is already known from $D_1$. With $\ell=p-1$, use offset $i\ell$
unless $i<\ell$ and that digit is zero, or $i=\ell$ and it is one.
In those cases use $i\ell+2$. The other later slots have a fixed backup.
At the first slot with $p\nmid m$, offset one works.

A tempting conjecture is that a second permutation of the first digit
always occurs *above* $D_2$. At $m=p$ check offsets 1 through
$(p-1)^2-1$ below $D_1$, using all $p$ first digits and zero tails.
By C15.1 this is exhaustive in that interval for arbitrary tails.

| $p=m$ | Offsets giving permutations |
|---:|---|
| 5 | 9 |
| 7 | 20 |
| 11 | 17 |
| 13 | None. The largest image has size 11 at offset 88. |

The failed guess at 13 makes the next experiment specific. Use
all 169 two-digit prefixes for $p=m=13$. Erase $D_1$, group by $D_2$,
and test every other degree strictly above $D_3$. This asks for
permutations on 13 fibers of size 13. Return a menu of 13 addresses
or the first empty intersection and a witness collision for each
candidate. Failure in this interval alone would leave later degrees
and other selectors open.

## When to expand the chapter

* **Arithmetic.** Prove the one-survivor bound for the exceptional
  prime cases, or isolate a bounded window where two survivors
  provably beat one. Publish the menu size alongside attempts.
* **Geometry.** For the six-bit example minimize the union of possible
  addresses at seven attempts. Compare that set with the
  [75 compatible degrees](../../chapter16/capacity/README.md) under
  their augmented output convention. A static rank for the union
  does not measure a branching protocol's execution cost.
* **Labels.** With one known loss on a fixed initial window, require
  separation only across different flags in each fiber. Test the
  [eleven-digit control](../../chapter16/guard/README.md) before
  looking for shorter starting windows. Separate savings from knowing
  the erased index and savings from seeing values.
* **Formal track.** Prove the fiber intersection criterion and query
  lower bound first. The state tables and Witt arithmetic remain
  separate obligations.

The question is new relative to the reviewed Atlas experiments.
[Function-correcting codes](https://arxiv.org/abs/2102.03094) already
organize distances by unequal function values, and
[local erasure decoding](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2019.63)
studies query access to damaged encodings. The specific restriction
here is exact recovery from ordinary Witt coefficients with a bound
on which survivors control the next address. No claim of literature
priority is made.
