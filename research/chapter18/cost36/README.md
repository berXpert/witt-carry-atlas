# Level 27 · Twenty-first sharp endpoint

Cycle 36 · base `b14612eed364c772da6818fade787834ab8d18c2` ·
[Forecast](prediction.md) · [Comparison ledger](ledger.md)

Take any number of initial zeros followed by 55 units with
response orders $(15251194969974,30502389939948)$. Write s
for the second leading sign and d for the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{55}-A_{55}^2]\ne0\quad\text{in }H^1(C_{39351848749691}).
$$
The sharp **inclusive** endpoint given the sign and filtered
class is **39351848749690**. This is a research proof with
finite computations, in the [Paper I](../synthetic/README.md)
setting. It does not include interior zeros or settle all scales.

For necessity use the [delay construction](../delay15/README.md)
with twenty alternating pairs starting with 22 after `2111e21`,
then `212`, any unit j and four copies of any unit k. Here e
is either unit. Replacing the last k by its opposite leaves the
trigger unchanged and the discrepancy invisible through that
endpoint. In the matching case the first noncube degree is
$418\cdot3^{23}+4$. The eight matching witnesses work for each
initial zero count.

For sufficiency the [ledger](ledger.md) specializes the preceding
comparisons to this scale. At the final delay the exceptional
alternating route gives equality. The strict comparisons leave
two finite tests. Both use the original word parameter. Order-one
substitution preserves the first noncube degree by the chain rule.

## Minus comparison

[Cycle 35](../cost35/README.md) enumerated the gate and subsequent
sparse divisions. The new ledger supplies the derivative bounds to
justify the tests at this scale. At the local midpoint $M/3^d$
after d divisions the comparison cap is $3^{19-d}$. Use the
[linear pullback](../cost35/routes.cpp) with input at fifteen units.
The scalar map for each division includes the direct terms on
the two parent arrays. The first error bounds on the pair taking
$2i-1$ units to $2i+1$ are $729\cdot3^{i-8}$ and
$2187\cdot3^{i-8}$ for $8\le i\le20$. For each error polynomial
use its first nonzero dilation to scale the bound. Also include
the row-15 input bounds from the [joint precision test](../cost33/README.md#conservative-replay).
This gives K as in the [previous histogram](../cost35/routes.txt).
The local calculation fits inside the comparison windows because
$2K<3^{19-d}$ for every minus input.

The [form generator](build.py) retains both trits of the sparse
pair state at every slot needed for the [tied errors](../cost30/README.md#corrections-through-twice-the-first-cutoff).
Each route tied at K contributes its leading multiplier times
the table entries at K and at every integral $(2-3^{-j})K$
strictly below $2K$. For a nonlinear tie K is a power of three
at most $3^{16}$, so 16 positive indices suffice. No second
dilation of a tied error enters. On the direct input include
**all** dilation terms, including their contributions at zero.
The [scanner](scan.py) adds coinciding terms before testing.
We use 64-bit weights because twice $3^{19}$ exceeds signed
32-bit range. A sanitizer build reproduced both form streams
byte for byte after this correction. The [audit](audit.py)
compares 184 minus and 358 plus records against the forward
recursion. The input tag is the exact token `0x`, distinct
from the intermediate token `10x`.

Use [the corrected row reduction](../scale13/precision.md)
and the conservative check starting at 330. In detail, on a
route at dilation h, before using a potentially unknown input
at offsets 330 through 485 require
$(1+jz)x_h+y_{h-1}=0$, with the preceding y coefficient zero
at h zero. This is the joint coefficient after removing the common
unit factor. A tied X input stops the first scan strictly before K.
Otherwise the scan stops strictly before twice K. No test returned
the guard failure code −2.

| Divisions | Paths per initial state | Largest K | Largest resolved hit |
|---:|---:|---:|---:|
| 0 | 2225024 | 43046721 | 23914845 |
| 1 | 102992 | 43046721 | 9034497 |
| 2 | 288 | 531441 | 19683 |

Here and on the plus side [packing](pack.py) groups identical
inputs, including the prefix, sign-adjusted corrections and cutoff,
with exact multiplicity. The [first scan](middle.txt) covers
938306512 tests on 403 representative initial states. Each output
block gives depth, K if reached (zero otherwise), first hit and
multiplicity. The first block is for no leading zeros and the
second is the total. The exclusive stop code −1 occurs 103264
times, all at K = 531441. The forecast missed the extra ties.

### The last boundary

Restrict to the tied first-input forms at that K and repeat
through K inclusive. The [wide replay](wide.py) supplies the
degree-2916 term in X and Y as in the [53-unit proof](../cost33/README.md#results-and-the-32-exceptions).
At these inputs $1+jz=0$. Thus the uncertain A contributions
cancel, while B at 1458 needs the extra auxiliary cube term.
Include every tied correction at K. Of the original stops,
103232 now resolve there. The [wide histogram](wide.txt)
indexes residuals by eleven-unit index and four following
digits. Exactly 16 remain at each of 1068 and 1132 with tail
2212, all unprefixed.

These are the [two direct controls](../cost35/README.md#two-old-controls).
The initial dilation is $3^6$. The [independent ghosts](../ghost33/README.md)
cover the two linear inputs through the next normalized offset,
730. The correction at 729 cancels, and the next possible
nonlinear position is 1215. The [audit output](audit.txt)
gives trit 2 at $730\cdot3^6=532170$ for both. This resolves
all minus tests without reaching twice a cutoff.

## Plus comparison

Continue the [last ledger formula](ledger.md#independent-plus-comparison).
For the nonzero branch take the first 29 units, append five
pairs to row 39, then choose p. The [filter](filter.cpp) checks
the second constant, solves for q at zero and tests the sparse
slots before the midpoint 1162261467. It tabulates five slots,
refines at slot six, then uses the remaining slots on actual
words. Reversing the digits and p reverses the second sign and
first constant but preserves normalized q. Both raw readings
are included, yielding 225112 paths.

At $k=387420489+d$ read $\bar Q_d+p\ell\bar P_d$ through
twelve pair matrices. Two positive P slots cannot contribute
below 1549681956. Keep nonzero constant terms and then seek the
first positive hit with the same correction test capped at
$3^{15}$. The cap is a search limit. The ledger needs only
$d\le4782969$. The [plus replay](plus.txt) resolves all
35691695 qualifying tests by 1003833, including the unprefixed
88565. No guard or boundary stop remains. The gap is at most
$9\cdot1003833=9034497$, before the correction at 3486784401.

## Replay

Use Python 3, C++17 and GMP with C++ headers as in the
[ghost replay](../ghost33/README.md#replay). Keep the large form
streams in scratch. The prior minus output, rows and ghost file
can be reused at the same revision. The scans take several minutes.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
c++ -O3 -std=c++17 ../ghost33/ghost.cpp -lgmpxx -lgmp -o "$d/ghost"
"$d/ghost" > "$d/ghost.txt"
c++ -O3 -std=c++17 ../cost35/minus.cpp -o "$d/gate"
"$d/gate" > "$d/out" 2> "$d/depth"
diff -u ../cost35/depth.txt "$d/depth"
tail -5 "$d/out" | diff -u ../cost35/counts.txt -
c++ -O3 -std=c++17 filter.cpp -o "$d/filter"
"$d/filter" > "$d/jobs"
python3 -B build.py > "$d/form.cpp"
c++ -O3 -std=c++17 "$d/form.cpp" -o "$d/form"
"$d/form" < "$d/out" > "$d/minus"
"$d/form" plus < "$d/jobs" > "$d/plus"
python3 -B pack.py < "$d/minus" > "$d/m"
python3 -B pack.py < "$d/plus" > "$d/p"
awk '$3==531441 && substr($2,46,1)==1' "$d/m" > "$d/tied"
python3 -B scan.py "$d/rows" "$d/m" 403 | diff -u middle.txt -
python3 -B wide.py "$d/rows" "$d/tied" 403 | diff -u wide.txt -
python3 -B scan.py "$d/rows" "$d/p" 403 | diff -u plus.txt -
python3 -B audit.py "$d" "$d/out" "$d/ghost.txt" | diff -u audit.txt -
~~~
