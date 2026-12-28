# K8 · Four forms through nineteen and the next contact test

Paper III research note · [Forecast](prediction.md) · [Roadmap](../ROADMAP.md)
· [Decoder](contact.py) · [Positive rotations](rotation.md) · [Replay](replay.sh)

**Theorem with finite checks.** Start with any number of initial
zeros and nine units, then supply unit pairs. Use the
[K1 entrance](../README.md) and report the normalized offset r/M,
the centered C trit and $J/d=(9+r/M)/378$. Keep the signed sparse
ratio for free, represented at nine units by x and ratio coefficients
zero through four. All additional readings are in word coordinates,
chosen before seeing the continuation and fixed across ratio fibers.

**Four linear forms are necessary and sufficient for [K7](../k7/README.md).**
We also extend the nine-unit decoder to every tie and nontie at
21 units. Earlier stops at 13, 15, 17 and 19 units are unchanged.
Keep [K2 eligibility](../k2/README.md) at later stops. The old
recognition answer at 21 units remains available separately.

| Cost at the sharp common inclusive surplus 11 | K7 | Extended through 21 |
|---|---:|---:|
| Fixed linear forms | **4** | 4 to 5 |
| Individual coefficients | 9 | **10** |
| Minimum coordinate covers | 4 | 9 |
| Forms needed if confined to any minimum cover | 5 | 5 |
| Stored trits above the ratio | 2 | 2 |
| Total states retaining the ratio | 216 | 251 |

The last two rows describe arbitrary encodings. On the new domain
five forms suffice on each minimum cover. Four on ten coordinates
are excluded already by [K7's support search](../k7/support.txt).
We stopped the exploratory four-form search for the new domain
without a certificate. Interior zeros and later ineligible ties
remain outside the result. These are research proofs using the
cited chapter windows and finite arithmetic, outside Lean.

## Readout and separation

From the contact-class directory, with PYTHONPATH=k8:k7:k5, use
genuine A and B indexed by absolute degree through 254 and 416.

~~~python
import contact, decoder
small = contact.save(A,B,extended=False)
old_answer = decoder.decode(small,suffix)  # K7, four linear readings
saved = contact.save(A,B)
answer = contact.decode(saved,suffix)      # all 21-unit stops included
recognition = contact.decode(saved,suffix,legacy=True)
~~~

In [K6 column order](../k6/README.md#decoder-and-proof-of-optimality)
use A at 216,234,240,242 through 254 then B at
378,396,402,405,408,411,414. The four entries of each column
are the following integers read in base three, low digit first.

~~~
57 16 49 64 31 6 26 23 31 64 39 34 6 27 68 25 | 65 35 30 20 64 14 48
~~~

Simulated annealing reached a single remaining conflict. The
successful search changed input basis before assigning output
columns. Working backwards, remove a linear functional supported
on one or two current axes that vanishes on many remaining
directions. Restrict to its kernel and repeat. In forward order
this brings constraints into the search early. For each direction
whose last nonzero entry is k, exclude the unique cancelling
value of column k and branch over the other outputs.
Sufficiency is checked directly in the original basis.

The [assembly](assemble.py) regenerates the entire 186-coordinate
difference set within each signed ratio from K6 rows. Retain
differences between distinct K7 labels, dividing by the first
nonzero trit. Exactly 23 coordinates are active. The displayed map
kills none of the 4,747 directions. Thus its 1,024 observed keys
map unambiguously to K7's 216 states. Necessity follows from
[K6's three-form exclusion](../k6/lower.txt) by restriction.

There are four minimum supports of individual coefficients. They
use indices 10,11,13,14,15,20,22 and one pair from
$(1,21),(2,12),(12,17),(12,19)$, counting from zero.
[Explicit codes](covers.txt) verify five-form readout on each.
The K6 retrofit in K7 uses a different fixed map and still needs
its extra reading. Thus the improvement comes from using more
of the same cut.

## What changes at 21 units

The [integer-ghost controls](controls.txt) use no initial zeros
in these two comparisons. Each pair has identical last twelve
units. All four old saved states equal 21000000.

| Word | K7 measurement | r | C |
|---|---|---:|---:|
| 111111122122221212111 | 21000022020 | 162 | 2 |
| 111112111122221212111 | 21000002000 | 486 | 2 |
| 112221111122221212111 | 21000002100 | 486 | 1 |
| 122111111122221212111 | 21000002100 | 1701 | 1 |

The saved index and even the old five readings lose answers.
The full cut survives. For each history append the silent
21-unit dictionary to its K7 label. By [K4](../k4/README.md)
all nonties, negative hits and silent membership are determined
by the ratio and sign. The assembly checks the silent suffix
set over all 4,096 continuations on every ratio. Distinct K7
states remain distinguishable on their old stops, including
common eligible witnesses. Unequal new dictionaries within a
ratio have an actual common tie witnessing the difference.

Twelve old states split, one into eight. Reindexing still needs
only two local trits since the [maximum fiber size](build.txt)
remains nine. Necessity of surplus 11 persists by restriction.
There are now 6,201 projective conflicts. A support must meet
every one. The replay forces all singleton supports, exhausts
the remaining choices through size ten, and tests the nine
resulting five-form maps. The [table](table.json) uses the first
size-ten map in [the list](covers.txt). Alternatively keep the
displayed four global forms. Their eighteen unresolved directions
are separated by
$$
 A_{245}+B_{396}+2B_{402}.
$$
No one- or two-coordinate linear supplement succeeds, by the
exhaustive coefficient test. This last minimum holds with the
four forms fixed.

## D8 comparison on the four parents

[D8](../../duality/orbit8/README.md) integrated at `81c7010`
after the forecast. Predicting the next full projected orbit
or nontie requires five extra trits above a labeled parent
and six above an unlabeled one. The strict contact question
has a different answer. **The two K7 futures become four.**
The unique negative-silent eight-digit continuation of each
parent returns its original centered trit at offset 243.

| Parent after any initial zeros | Continuation | C |
|---|---|---:|
| 1211111121222 | 11211221 | 2 |
| 1211112121222 | 11211221 | 1 |
| 2122221212111 | 22122112 | 1 |
| 2122222212111 | 22122112 | 2 |

The [controls](controls.py) compare all 256 continuations per
parent against direct sparse rows and the positive table. The
precision checks below remove the zero bound. Thus sign and
parent trit suffice by K7's strict-future result. Within each
sign the displayed branch separates the two trits. Opposite
signs are separated by D7's common 1122. Hence above the D6
labeled orbit no supplement is needed. Above its unlabeled
orbit one trit suffices and is necessary, since its mergers
retain the parent trit and can forget the sign. In particular
the D8 split between 256 and 257 zeros does not split strict
contact on this domain.

## Precision audit

Freeze $M=59049$ and the exclusive H cutoff $15M+4374$.
The sparse enumeration finds 3,028 silent strings among
$2^{21}$. Exactly 224 use the K2 answer in each zero category.
The last overall hit is 4131. All 2,804 remaining strings in
each category have a hit by 2268.

Strip by $2m,4m$ as in [K7](../k7/README.md#certifying-the-nineteen-unit-table).
For pair p,q write $y=b-pa^2$, $z=y(0)$ and $x=a(0)$.
Let errors in a,b start at $m+e,m+f$. Normally $e\le f$.
The [pair window](../../realize/README.md#two-unit-steps) gives
next surpluses at least
$$
 E=e,\qquad F=\min(3g,2m+g),\quad g=\min(e,f),
$$
capped at $3m$ and the requested surplus. When $qz=-1$ use
$E=\min(3e,f,e+2m/3,m+2e)$ instead. Indeed the first variation
of $pa^4-qy^2$ at the constants is
$px(1+qz)\Delta a+qz\Delta b$. Products with nonconstant
factors gain $2m/3$ by the gap and quadratic errors gain at
least $m+2e$ in surplus. The cubes triple surplus. In the one
asymmetric step below with $f<e$, z is zero. The b error in
$y^2$ then gains the gap, enough for $E=e$.

For requested surplus at most $m/3$ put $a_r^*=a_{m+r}$
and similarly for b. The [evaluator](hit.cpp) uses
$$
 X_r^*=[3\mid r]a^*_{r/3}+px(1+qz)a_r^*+qz b_r^*,\qquad
 W_r^*=[3\mid r](b^*_{r/3}+px a^*_{r/3}).
$$
Two positive factors start at $4m/3$. At larger requested
surpluses use the full K6 pair arithmetic. Finally use the
[K6 centered C test](../k6/README.md#why-degree-647-suffices-for-the-answer-check)
only below the smaller proved surplus.

1. At nine units start with 324 terms of both rows from the
   K6 machine, fixed at 319 zeros. The first pair gives 486
   exact terms, hence initial surplus 243. Request 729 thereafter.
   All 968,960 tests leave 448 strings needing refinement in
   at least one zero category.
2. Read 972 terms at eleven units from the D7 complete machine,
   fixed at 967 zeros, on 164 prefixes. The first pair gives
   1458 exact terms, hence surplus 729. Request 2187 thereafter.
   Check every overlap and use the established K2 signed answer
   wherever eligible. Twelve strings still need a deeper test.
3. On their six thirteen-unit prefixes extend **only a** to length
   1486 with [complete rows](high.cpp) through absolute degree
   2943. This gives $e=757,f=729$ at m = 729. The next z is
   zero in all cases. Request 2271 thereafter within each window.
   All cases hit, including the exceptional 2268. The additional
   [integer controls](controls.py) start with both rows through
   length 1486, independently checking the exceptional strings
   and the two collision pairs at zero and one initial zeros.

For the last machine use [exact finite rows](../../../../exploration/finite-coverage.md#exact-finite-rows)
as in D7 with scale 2187, modulus 6561 and fifteen rows since
the run weights at 14 and 15 are 2916 and 4374. Repeated cubing
uses the same lift precision and GMP packing as D7. The entire
state agrees at 1467 and 1468 zeros. Pair with D7's state
indexed by the lesser of the zero count and 967, checking all
1458 common A terms. Determinism extends each reduction beyond
its endpoint. The [verifier](verify.py) checks equality of the
results for every positive zero count within each reduction.

## Reproduction

Run `bash k8/replay.sh` from research/chapter18/contact-class
with assertions enabled, Python 3.9+, NumPy, C++17, GMP and
pkg-config. Allow a long run and about 500 MB of scratch disk.
An optional absolute path to K6's binary row file skips its
generation. The search heuristics are unnecessary for replay.
[Separate simultaneous rotation proof](rotation.md).
