# K7 · Contact after five more pairs

Paper III research note · [Forecast](prediction.md) · [Roadmap](../ROADMAP.md)
· [Decoder](decoder.py) · [Replay](replay.sh) · [Positive steering](steering.md)

**Nine-unit theorem with finite checks.** Allow any number of initial
zeros, nine units, then pairs of units in the original word parameter.
Use the [K1 entrance](../README.md) and add **every nineteen-unit tie**
and the corresponding nontie test to [K6](../k6/README.md). Thus
13, 15, 17 and 19 units have complete coverage. From 21 units use
[K2 eligibility](../k2/README.md) with recognition as before.
The response is the normalized offset r/M, centered C trit and
$J/d=(9+r/M)/378$. There are no interior zeros.

At the same sharp inclusive cut A through 254 and B through 416,
give the signed ratio (x and coefficients zero through four) for
free. Read before the continuation is known.

| Cost beyond the signed ratio | K6 | With nineteen |
|---|---:|---:|
| Arbitrary stored trits | 2 | 2 |
| Fixed individual coefficients | 7 | 9 |
| Fixed ternary linear forms | 4 | 4 to 5 |
| Minimum joint support of four forms | **10** | at least 12 if possible |
| Distinct saved states counting ratio keys | 175 | 216 |

The last row counts within-fiber response classes with the supplied
ratio retained. Global minimization across ratios is a separate
question. The common surplus 11 remains necessary by restriction
to K6. No uniform theorem on later ineligible paths or intrinsic
cohomological class is assumed. The calculations are outside Lean.

## The same storage budget needs a new index

Consider the words below with no initial zeros. Each pair shares
its final ten digits. The first column of keys is the old saved
state. The second is the signed ratio followed by the K6 readings.

| Word | Saved | Measured | r | C |
|---|---|---|---:|---:|
| 1111211111121122111 | 20110200 | 2011022121 | 135 | 2 |
| 1111211121121122111 | 20110200 | 2011022022 | 81 | 2 |
| 1121112212112122112 | 21100000 | 2110000000 | 54 | 2 |
| 1121221112112122112 | 21100000 | 2110000000 | 81 | 1 |

Thus even the readings before compression can lose depth.
Yet [the table](table.json) still stores only two local trits.
From the contact-class directory use Python with PYTHONPATH=k7:k5.

~~~python
from decoder import save, decode
saved = save(A,B)   # indexed by absolute degree
answer = decode(saved,suffix)
~~~

For each history take its old state and append its dictionary of
silent nineteen-unit continuations with their (r,C) answers.
[K4](../k4/README.md) determines silence, nonties and all negative
answers from the signed ratio. Distinct old states within one
fiber have a separating continuation by [K5](../k5/README.md).
Different dictionaries there disagree on a common silent tie.
This proves necessity and sufficiency of these labels. The
[build](build.py) checks all 118 fibers. Their maximum size stays
nine. One old saved state splits five ways, so retaining the old
index unchanged would require two additional trits in the worst
case. Reindexing avoids that cost. The [controls](controls.py)
check all 216 states on all 1,024 new continuations and verify
the old state recovered for the previous stops.

### Comparison with D7

[D7's 12807](../../duality/orbit7/README.md) is a sharp relative
cut on the simultaneous projected pair at seventeen units.
We use the ancestor in word coordinates and reuse D7's complete
state computation for the deepest tests. The cuts measure different
data. For [D7's four thirteen-unit parents](../../duality/review7/README.md)
all 64 three-pair continuations per parent give either a nontie
or a negative hit. Direct sparse rows and ratio transport agree.
The new answer vectors coincide within each sign, independently
of the initial zeros. Hence the **two strict future contact states**
survive the extension, with D7's 1122 still separating the signs.
The 1,024 states for the next full projected orbit or nontie answer
a different question.

## Certifying the nineteen-unit table

At $M=19683$ freeze the exclusive H cutoff $15M+1458$.
The [check](check.py) enumerates all $2^{19}$ unit strings with
the sparse test and finds 928 negative-silent ties. Use the
[K6 pair update and centered formula](../k6/README.md#why-degree-647-suffices-for-the-answer-check).
The following argument explains when zero padding is legitimate.

At scale m call stripped errors of orders at least $m+e,m+f$
surpluses e,f. For the next pair p,q put $y=b-pa^2$ and
$z=y(0)$. The map below stripped order $6m$ is
$$
 X=a^3+t^{2m}(pa^4-qy^2)+t^{4m}a^5,\qquad
 W=y^3+qt^{4m}y^4.
$$
For $0<e\le f$ the next surpluses are at least e and
$\min(3e,2m+e)$, capped by the window $3m$. In particular,
when $e\le m$ the second reaches $3e$. If $f\ge3e$,
$2e\le2m/3$ and $qz=-1$, both reach $3e$. Indeed below
$m+3e$ the error in y is $px\Delta a$ by the gap $2m/3$ in a,b,
and the error in the parenthesized expression is
$px(1+qz)\Delta a=0$. Quadratic errors start at $2(m+e)$ or
later. The cubes and the shift by $4m$ respect the claimed bound.
Equal surpluses propagate whenever the requested output fits.

1. **First pass.** [K6 complete rows](../k6/rows.py) at nine
   units stabilize at 319 zeros through degree 647. Take 324
   stripped terms at m = 81, giving 486 exact terms at eleven
   units. This starts e = 243 at m = 243. Subsequent computations
   request surplus 729, padding only at eleven. At fifteen units
   the second surplus is at least 729. For every apparent hit
   at or above 243 or clear through 728, [the evaluator](hit.cpp)
   checks cancellation at m = 2187 or 6561. Thus every reported
   decision below 729 is valid. All 296,960 cases reduce to
   107,288 distinct row and suffix evaluations. The 56 strings
   needing more precision use 28 eleven-unit prefixes.
2. **Second pass.** [D7 complete rows](../../duality/orbit7/machine.cpp)
   through degree 1943 stabilize at 967 zeros. Start with 972
   stripped terms at m = 243. This gives 1458 exact terms at
   thirteen units, hence e = 729 at m = 729. Request surplus
   1458 thereafter. At m = 2187 the true W error has surplus
   at least 2187 before truncation. The cancellation test at
   this step suffices for all hits at or above 729. Equivalently
   the proof can use the untruncated intermediate polynomial
   and discard terms beyond surplus 1458 by ordinary propagation.
   The same convention applies to the first pass. The 20,200
   distinct evaluations agree with the first pass where they
   overlap. All hit by 1377, attained by twelve strings for each
   zero category.

Both passes check constancy over all positive zero representatives
per string. This conclusion uses equality of complete states at
the endpoints, independently at the two precisions. The final
centered calculation needs only offsets below $M/3=6561$.

## Support certificates

Number the K6 active positions from zero in the order
A at 216,234,240,242 through 254 then B at 378,396,402,405,408,411,414.
The [build](build.py) takes the 186 raw coefficients, differences
of differently labeled histories within each signed ratio, and
normalizes by the first nonzero entry. The same 23 columns are
active in both instances. There are 3,648 and 4,747 projective
directions respectively. Separation means that no such direction
maps to zero. Inactive columns cannot help.

For each row below match the indices to the column codes in
order. Read the code in base three, least significant trit first.

| Instance | Column indices | Codes |
|---|---|---|
| K6, four forms | 12 6 15 13 14 1 9 7 22 20 | 1 3 2 9 18 27 1 15 26 24 |
| Enlarged, five forms | 10 22 13 2 14 12 15 11 20 | 1 3 9 27 2 29 81 125 128 |

The [search](support.cpp) checks every smaller candidate support
through nine columns for K6 and eleven for the extension. Singleton
directions force their columns. Each support must meet every
direction. This alone rules out eight individual readings on the
extension. Exactly four size-nine supports qualify.

For a fixed support order columns greedily for early exclusions.
If previous images span the first j target axes, try every nonzero
vector in that span and, when j is below four, just the next
standard basis vector outside. A target automorphism fixing the
span pointwise sends any outside choice to that vector. Zero
columns belong to smaller supports. For every direction with last
supported nonzero coefficient at k, exclude its unique cancelling
image for column k as in [K6](../k6/README.md#decoder-and-proof-of-optimality).
This enumerates every possible solution up to target basis change.
[Counts](support.txt) include 480 size-eleven covers, all excluded.
The larger search was stopped without a certificate. Neither that
experiment nor heuristic failures establish that five are necessary.

**Retrofitting K6.** Its original four forms leave exactly twenty
new directions unresolved. One more linear reading suffices,
$$
 A_{240}+A_{249}+2A_{250}+2A_{253}+2A_{254}.
$$
The build tries all supports of sizes one through four with all
nonzero coefficients up to a scalar. None works for this fixed
map. The five-coordinate supplement is therefore sharp.

## Reproduction

Run `bash k7/replay.sh` from research/chapter18/contact-class with
Python 3.9+, NumPy, C++17, GMP and pkg-config. Leave assertions on.
Allow several minutes. An optional absolute path to the K6 binary
row file reuses that first computation. The script extracts the
unchanged K6 arithmetic, generates the two representative sets,
rebuilds the table and direction lists, runs the exclusions and
checks the positive words. [Build transcript](build.txt).
