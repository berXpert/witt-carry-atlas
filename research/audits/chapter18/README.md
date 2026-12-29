# Chapter 18 review · K13, D13 and the next synthesis

Reviewed 29 December 2026 UTC on `codex/vela-review-18`. The fetched,
integrated base was `f6cada44dcc91eb8c6c5d8a6cb4a4ed7340060e9`
(Cycle 47), including K13 `48b6977` and D13 `665e3a0`.
[Manuscripts](../../chapter18/papers/README.md) ·
[New checks](expected.txt) · [Reproduction](#reproduction)

**Recommend a short S2 synthesis now.** Close the four-parent question
in V. Close the finite result in III after correcting its stop list.
Keep the five-common-reading problem in IV open, with a stronger
restriction on where to look. None of these decisions requires another
increase of the contact horizon.

| Paper | What changes at this review | What still needs research |
|---|---|---|
| [III §§4–8](../../chapter18/papers/III.md) | Even without a supplied ratio, the answers at 13 through 27 units distinguish all 291 states. The decoder omits 11. | Extending the cancellation argument to every length and deciding four fixed readings on the full cut. |
| [IV §§7–9](../../chapter18/papers/IV.md) | A full common five-trit solution cannot retain even one nonzero centered direction from **any** of the three witnesses tested. | Existence with entirely new directions and direct seven-output decoding under reversal. |
| [V §2](../../chapter18/papers/V.md) | A single final reading first separates all four futures at **14 pairs**. Observing intermediate stops reduces this to **10**. | Which predictive quotients carry transitions on a specified larger domain? |

The new results below are research deductions with finite checks,
conditional on the cited arithmetic models. Only the published D13
formal chain received a fresh Lean replay here. No manuscript, decoder,
Lean source or S1 snapshot was changed.

## V · A shortest single continuation

Use the four thirteen-unit parents of V §2, arbitrary initial zeros, no
interior zeros, original word parameter and strict later pair stops.
Write `x=s` for the sign and `τ` for the graded trit. Keep the
normalized offset and centered trit, with a separate nontie answer.
The additional normalized contact is determined by the offset.

A single continuation answering the [S1 handoff](../../chapter18/synthesis/series.md)
is **`2112122222211121121122122111`**. At its final stop the
[pulled row](../../chapter18/contact-class/k11/parent.py) gives

| Sign x | Order k of g | Leading multiplier | Offset divided by M | Centered trit |
|---|---:|---:|---:|---|
| 1 | 5 | 2 | 1/531441 | 2τ modulo 3 |
| 2 | 6 | 1 | 1/177147 | τ |

Thus the offset determines x and then the trit recovers τ. By
[primitive transport](../../chapter18/contact-class/k11/transport.md)
the result holds for every initial zero count. At the 41-unit stop
the argument only needs the pulled row and the parent theorem.

**Why 14 is minimal.** For a fixed x, nonties and negative hits
forget τ. A separating final test must therefore be a silent return
for *both* signs. Even that would fail if the two orders k were equal,
since each multiplier permutes the two nonzero trits. The first
intersection of the two return sets occurs at 14 pairs. All six
strings in that intersection separate. The [transcript](expected.txt)
lists them.

[The enumeration](returns.py) splits each length 1 through 14 into
halves differing by at most one. In the notation of III §4, set
$u=1/T$. Represent the column projectively, starting at
$(1+u,-1+u)$. For a final nonzero sign b the kernel of the final
row has representative $(1+xb\,u,-xb+u)$. Push the first column by
the successive matrices
$$
  N/T=\begin{pmatrix}1+c(1+e)u&eu\\c&1\end{pmatrix}
$$
and pull the last one by the adjugates in reverse order. Use
$c=px$, $e=q(s-p)$ at a forward step and recover the preceding
s by adding p at a reverse step. Include both possible b and match
the intermediate s. The determinant $1+cu$ is a unit at zero.

Both first components have constant one and every component has
degree at most eight at the join. Equality of the two ratios Y/X
through degree 16 is exact since the cross product has degree at
most 16. This proves there are no lost matches. The script checks
each recovered return with the K11 decoder and reproduces the K11
census through eight pairs. The result uses the same arithmetic
theorem as K11, with a separate enumeration of its return sets.

**A different observation changes the minimum.** Along
`11211111112121121212` the ninth stop is silent for x = 1 and
the tenth for x = 2. The pair of answers separates all four.
A first separating trace must end at a return of one sign and
contain a return of the other. Checking prefixes of the return
lists excludes lengths below ten and gives four shortest traces.
This assumes observation continues after a nontie. With two tests
that restart at the parent, S1's `11211221` and `22122112` still
attain four pairs each. No shorter test sees τ. Keep these three
observation rules separate in V.

This settles the single-test question for contact. It does not
collapse the 1,024 next-orbit states to four. The S1 joint count
remains 48, since the 30 unlabeled orbits supply τ and the zero
class, while the strict future supplies x and τ. The split at
five versus six initial zeros after `12` still witnesses the
additional next-orbit information.

## III · A sharp finite quotient and one domain correction

**Correct §6 before closing.** The phrase “all unit-pair stops
through 27 units” includes 11 after the nine-unit entrance.
[The K13 API](../../chapter18/contact-class/k13/contact27.py)
delegates one pair to [K5](../../chapter18/contact-class/k5/lookup.py).
All 291 × 4 calls return `outside domain`. The inherited
[K11 domain](../../chapter18/contact-class/k11/README.md) starts at
13. Enumerate 13, 15, 17, 19, 21, 23, 25 and 27 explicitly, with
K2 recognition beyond, or add the following eleven-unit case.

At eleven units $M=243$. Across all $2^{11}$ unit words the sparse
column gives 704 nonties and 940, 264, 90, 42, 8 first hits at
respective negative depths 0 through 4. There are no silent ties.
For depth i return $r/M=-3^{-i}$ and the corresponding C trit.
[states.py](states.py) compares the K3 sparse and K8 signed-ratio
computations on every word and checks all 118 × 4 ratio/pair keys.
The sparse law is independent of the initial zeros. No added state
is required. K8's helper uses its own scale $3^{10}$, so rescale
the offset before using it here.

**The 291-state conclusion is stronger than currently stated.**
Start with all reachable K13 labels in a single class. Refine by
the actual answers to every suffix of two, three and four pairs,
without including the ratio in the signature. Continue through
nine pairs on the remaining nonsingleton classes.

| Last unit stop included, starting at 13 | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Distinct cumulative response functions | 96 | 122 | 146 | 187 | 231 | 260 | 272 | 291 |
| Classes containing different signed ratios | 16 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

At 17 each surviving class already determines its ratio. Hence
nonties and negative hits agree within it by K4. At subsequent
stops the script checks equality of silent suffix sets within each
class and refines by the decoder's answers on all of them. Even
just the tested suffixes give 291 distinct signatures. Conversely
K13 supplies an encoding with 291 states on genuine words at the
inclusive A254, B416 cut, including K2 recognition for later stops.
Thus **six arbitrary stored trits** suffice and are necessary
without external labels ($243<291\le729$). With the ratio supplied,
the maximum fiber of twelve still requires three additional trits.
Five fixed linear readings *beyond the ratio* suffice. The number
of measurements and the size of the stored label are different
optimization problems. Intermediate columns here omit later K2
questions, which explains why 260 at 23 need not equal K11's 265.

**Where the proof stops.** The [K13 replay](../../chapter18/contact-class/k13/README.md)
reproduces 112,780 silent words at 27 units, $M=1594323$, exclusive
graph cut $15M+118098$, maximum offset 111537. The forward and
backward corrections agree on 8,230 zero-count and 5,482 positive-count
boundary misses. Of these, 1,104 and 128 respectively require work
beyond twice the boundary. The old `22121201` label yields distinct
offsets 56862 and 45927 after `221121122221212111`. A single
overflow flag cannot replace this deeper calculation.

For arbitrary lengths the forward test proves sufficiency on
392/512 prefixes without initial zeros and 404/512 with positive
counts. Its state graph admits paths that may never end in silence.
The other 120 and 108 are unresolved by this test. A reachable
cancellation alone is insufficient evidence of failure. Four
readings remain open on the full cut despite the eleven excluded
first lines and the failed two-column repairs.

## IV · Replace the single-direction moment test by exact counts

Keep the [D13 orbit domain](../../chapter18/duality/orbit13/README.md).
Supply the labeled parent, use projected E in word coordinates below
relative cut 1305 from absolute degree 2916, and ask for the next
full projected orbit or nontie for every supplied pair. Center each
of the four suffixes at 257 initial zeros. The restriction here is
on functions of these histories, so changes of output basis and
suffix translations are immaterial.

On each saturated parent there are 244 rows at z = 14 through 257,
with 242 distinct predictions. A successful five-trit map has room
for 243 codes. It must merge one or both of (251,252) and (254,255).
Delete the second row of each merged pair. For a double merger append
the negative sum of the remaining rows, the unique missing vector.
This is the [D11 completion](../../chapter18/duality/orbit11/README.md).

A nonzero direction of any such completed map takes each trit
**exactly 81 times** on each suffix. The first two moments modulo
three can miss a failure of this integer constraint. For each of
the 121 projective directions of each witness, [balance.py](balance.py)
allows all three merger patterns independently per suffix. It checks
agreement on merged rows and exact counts after completion.

| Old five-output space | Directions passing on 0 suffixes | 1 | 2 | 3 | All 4 |
|---|---:|---:|---:|---:|---:|
| D12 | 64 | 32 | 23 | 2 | 0 |
| D13 Gram | 54 | 49 | 14 | 4 | 0 |
| D13 relaxed | 87 | 29 | 5 | 0 | 0 |

Each old space has dimension five since 220 distinct outputs already
occur on one tail. A full solution therefore has **zero intersection**
with each old centered function space separately. Even after a basis
change its correction must have rank five. This strengthens IV §8
and resolves the proposed D14 test for retaining a D12 line. It does
not exclude a new five-dimensional space or all combinations drawn
from the sum of the old spaces.

**An exact test for a candidate.** Fix one merger pattern per suffix,
common to all directions, and enforce its merged equalities. Balance
in every direction is also sufficient on the four large classes.
On 243 completed rows, each direction contributes $3\binom{81}{2}$
unordered equal-output pairs of scalars. Across all directions this
totals $121\cdot3\binom{81}{2}=40\binom{243}{2}$. Two distinct
five-vectors coincide in exactly 40 directions, the projective
hyperplane perpendicular to their difference. Equal vectors would
contribute 121. Hence no two completed vectors coincide. Check small
parent fibers separately and retain D12's stationarity argument for
larger z. The value of the criterion is that it can reject a partial
span before a fifth output is chosen.

**Other D13 boundaries.** The relaxed five readings leave 25
ambiguous keys out of 1,003. A conditional bit gives 1,028 keys
for 1,024 answers since it still splits 251 and 252 once per
suffix. This is V's example of a strict refinement. Freezing D12's
centered tail from 67 allows one extension to 37 and none to 36.
Neither observation decides five unrestricted common forms.

[Orientation](../../chapter18/duality/review13/README.md) uses
jointly normalized A,B with absolute exclusive cuts 2915 and 4859.
Seven outputs on 65 B slots use a nonlinear sign lookup. On 24
slots seven even forms and a squared odd reading suffice. Direct
linear decoding with seven outputs on both signs remains open.
[Matrix repair](../../chapter18/duality/matrix13/README.md) concerns
six histories. The four-repair asymmetry is 4/60 versus 54/60,
and five residual tests are an upper bound. The [Lean count](../../chapter18/duality/formal13/README.md)
is for the entire window at widths at least four. At width three
$2b+a^2=0$ can replace linear vanishing. IV §9 treats the smaller
widths by a paper argument with finite checks.

## Proposed next cycle · S2 alongside K14, D14 and Cycle 48

1. **S2 first.** Have a second reader verify the two pulled rows and
   the enumeration in V. Add the 4, 10, 14 comparison to V §2, the storage
   theorem to III §6 and V §4, and the zero-intersection result to
   IV §8. Resolve the eleven-unit API wording. Preserve S1 as the
   dated baseline. Close these claims once the three checks reproduce.
2. **[K14](../../chapter18/contact-class/ROADMAP.md#next-independent-cycle-k14).**
   Prioritize the 120 and 108 surviving prefixes. Include corrections at
   51 and 53, then test compatibility with a terminal silent row before
   expanding through $3D$. Record a realizable witness or an exclusion
   for each new class. Independently freeze the 29-unit run at
   $M=4782969$, exclusive $15M+354294$. Compare old labels, five
   readings and full cuts separately. A split at one level need
   not force a split at the next. A finite extension alone leaves
   the all-length question open.
3. **[D14](../../chapter18/duality/ROADMAP.md#d14-candidates).**
   Replace the proposed fourth-moment check on old lines by a search
   for new spans. For each of the $3^4$ patterns, impose D11's linear
   constraints, then require exact balance on every direction in
   each partial span. For two or three outputs this means joint
   multiplicities 27 or 9. Accept only a common matrix verified on
   every parent. If a search covers only selected supports, report
   those supports and leave global existence open. Reducing the number of keys needing the conditional bit
   remains a separate goal.
4. **[Cycle 48](../../chapter18/ROADMAP.md#resume-here--cycle-48) and V.**
   For the [one-interior-zero family](../../chapter18/contact47/README.md)
   bound the separating precision at fixed initial count before
   asking whether a single opposite-sign pair agrees to all orders.
   The 28 classes currently allow pairs varying with precision.
   Test the paired head after a second continuation. For a genuine
   transition theorem specify a domain closed under extension,
   then prove equal states have equal successors or give a pair
   whose successors differ. The four D6 parents alone leave their
   domain after one pair.
5. **Formal work.** First isolate III §5's inversion
   $f=ca-d,\ b=d-ef$ and preservation of tightness exactly when
   $b\ne0$ under the pulled-row hypotheses. Separately finish
   widths zero through three in IV §9. The exact frequency
   double count above is a small independent target for IV.

## Reproduction

Run from the audited checkout with assertions enabled, Python 3
with NumPy, C++17, GMP and pkg-config. The review script regenerates
D6 rows or accepts an absolute path to the same data.

~~~sh
bash research/audits/chapter18/replay.sh
~~~

The review used fresh K6 and D6 rows, sharing the D6 file across
the orientation, orbit and frequency checks. The following commands
reproduce the underlying checks. For the formal replay supply a
built Lean 4.30.0 cache matching `lean/lake-manifest.json`. The
local replay used a separately built cache with all package revisions
matching. All nine Count13 axiom reports used only propext,
Classical.choice and Quot.sound.

~~~sh
set -eo pipefail
C=research/chapter18
D=$C/duality
tmp=$(mktemp -d)
bash "$C/contact-class/k13/replay.sh"
(cd "$C/synthesis" && python3 -B check.py | diff -u expected.txt -)
bash "$D/orbit13/replay.sh"
python3 -B "$D/orbit13/windows.py"
bash "$D/review13/replay.sh"
c++ -std=c++17 -O3 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/fast"
python3 -B "$D/matrix13/check.py" "$tmp/fast" | diff -u "$D/matrix13/expected.txt" -
bash "$D/formal13/replay.sh" "$PWD/lean/.lake"
~~~

The K13 transcript and decoder table matched, including all 225,560
silent-word column checks and the four scalar searches. The S1,
D13 extension tree, orientation and repair outputs matched. The
window script reported 4,872 cases. These replays check the cited
implementations. They do not independently derive the upstream
arithmetic transfer, zero-chain stationarity or error bounds.
