# Cycle 38 · The 57-unit visibility tests

Base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8` · [Forecast](prediction.md)

The [alternating construction](../delay15/README.md) supplies the
inclusive lower bound **118055546249062**. We extend the projected
descent and test precision separately from the arithmetic reduction.
The sharp upper bound remains open.

## Minus descent

[The driver](generate.py) specializes the [55-unit recurrence](../cost35/README.md#sparse-tests).
Fix the first digit at 1 and use sign reversal. Split by the next
three binary choices, so each worker handles $2^{42}$ extensions
including orientation and the two free binary choices in the
initial gate. Compute 16 prefix pairs, then five tabulated suffix
pairs. The three low-slot tests and two refinements on the last
five pairs are unchanged. Take D through index 15, which uses
sparse slot 20. At a nonzero local second constant v divide only
for $qv=1$ and $C_1=(-1)^j$. At zero v test the remaining
$15-j$ entries at depth j.

[The totals](descent.txt) record the initial delay, then delayed,
opposite and matching counts by first nonzero slot (index zero
counts midpoint paths), an exhaustion row, then unit and delayed
stops by division depth. [The check](summarize.py) recovers the
[previous full census](../cost35/counts.txt) and its depth rows
on 20 pairs. On 21 pairs it checks all three first gates against
[the independent dynamic program](../cost37/gates.txt) and compares
the emitted row counts with the signed midpoint totals.

## Local derivative comparison

Use n=21 for the new scale and n=20 for the control. In the
[preceding ledger](../cost36/ledger.md#sparse-descent) put
$b=2\cdot3^{n-1}$ and $M=3^n$. The first derivative upper
bound and second derivative lower bound at depth j specialize to
$$
 40a+4 < 45a-1 < B=54a,\qquad a=3^{n-4-j}.
$$
Indeed the starting bound uses the earlier endpoint in the
first response and each step down removes one power of three
from its scale. The additive 4 and the lower bound's loss of 1
remain unchanged. Here $0\le j\le14$ so $a\ge27$. Thus the
strict comparisons survive even in the last row. The earlier
error comparison in that ledger uses the increasing derivative
bounds when restoring divisions. The local estimates give
$3b+5165606524<4M$ and
$$
 160\cdot3^{22}+2(4M)<6213449802586
 =118055546249062-91507169819844-20334926626632.
$$
[Integer checks](ledger.py) print the [depth table](ledger.txt)
with B, the two bounds and cap $M/3^{j+1}$. These verify the
numerical margins assuming the transferred derivative inequalities.
They do not rederive every upstream branch of the 57-unit transport.

## Forms and input precision

[The pullback](routes.py) keeps degrees 0 through 19, including
the direct terms at every division. It verifies the [depth bound](../cost37/README.md#a-depth-bound-independent-of-the-census)
and uses 64-bit arithmetic for the cap, weights and multiplicities.
Sum the trits of all nonlinear ties before testing. Include the
positions $(2-3^{-j})K$ for $0\le j\le18$ when integral and
inside the search window. A tied X input stops strictly before K.
Otherwise stop before twice K, subject to the plus cap.

Each histogram row gives depth, K, a possible input guard, last
nonzero combined correction index in that window (−1 for none)
and signed multiplicity. The guard records whether some h with
$330\cdot3^h$ inside the window has
$(1+mz)x_h+y_{h-1}\ne0$, where m is the last row-15 digit and
z its second constant. This is a worst-case warning. [The scan](scan.py)
checks the same condition only on reaching offsets 330 through
485, after testing all earlier coefficients. A −2 result means
uncertified input and −1 means silence up to the exclusive stop.
[Identical forms](pack.py) retain their full multiplicities. The
two output blocks give the unprefixed result and the total over
403 complete initial states. The columns are depth, K if reached
(zero for earlier hits), position and count.

## Plus filter

For the nonzero branch of the [plus comparison](../cost36/ledger.md#independent-plus-comparison)
take 15 prefix pairs followed by five pairs, then p.
[The filter](filter.cpp) excludes zero $\sigma=p-Q_0$, solves
for the normalized q and tests $Q_j+p\ell P_j=0$ for sparse
slots 2 through 20. Reversal changes p and the sign together.
The prospective central index is $k=3^{19}=1162261467$.
Use $0<d\le3^{15}=14348907$ for the gap test at $k+d$.
The search cap $3^{16}$ is three times that allowance. Indeed
$2k+\lfloor(k+3^{15})/3\rfloor<8k/3$, so the second term
cannot reach the next slot. The associated gap $9d$ is below
$3k$. This is a sufficient local target under the preceding
comparison. A complete endpoint proof must also justify its
transport to this scale.

## Results and the wide boundary

No path exhausted the sparse window. Division depth reached
**seven**, with 452 unit and 48 delayed stops there. The forecast
of eight was high. Midpoint paths reached depth two, also one
less than forecast. The 4,141,600 representatives give the
following [minus histogram](minus.txt) after sign reversal.

| Depth | Paths | Largest K | Last nonzero correction index |
|---:|---:|---:|---:|
| 0 | 7890032 | 129140163 | 14 |
| 1 | 391792 | 129140163 | 14 |
| 2 | 1376 | 4782969 | 8 |

The last column counts potentially contributing terms before
any earlier hit. Slots 15 through 18 of the combined correction
array are unnecessary on this census. The [plus histogram](plus.txt)
has 358484 paths, maximum K of 14348907 and last index 9.
[The plus scan](plus-scan.txt) resolves all 59942623 qualifying
tests by 1594323, within the proposed allowance.

[The minus scan](minus-scan.txt) tests 3338129600 weighted inputs.
For every tied X cutoff equal to a power of three, repeat
the calculation through K inclusive. These are exactly the wide
X ties since the other X cutoff has factor 410. Use the
[previous boundary identity](../cost36/README.md#the-last-boundary)
to read degree 2916 with the additional auxiliary term. The
[wide driver](wide.py) includes corrections at K. Its
[output](wide.txt) records any remaining silence as eleven-unit
index, four following digits, negative K and multiplicity.

Both the unprefixed and combined sweeps leave the same 240
cases on the two known prefixes. [Direct ghost readings](boundary.py)
recompute every tied input over these prefixes without assuming
which will remain silent. For $K=729\cdot3^h$ the first h
dilations vanish. Add all contributions at multiples of $3^h$
through normalized offset 730. The first nonlinear correction
is at 729 and the next possible one at 1215. All surviving
cases have a nonzero trit at 730. [The output](boundary.txt)
gives prefix, K, actual hit, trit and signed multiplicity.
[The accounting check](report.py) matches the original silent
counts at each K against those resolved precisely at K,
the direct exceptions and the separate Y stops below. It rejects
any input guard failure. See [the summary](report.txt).

The 55-unit [minus](control.txt) and [plus](plus-control.txt)
controls use the same histogram convention. The 20-pair driver
also reproduced the old minus word stream byte for byte.
[The forward audit](audit.py) compares both orientations on
the first two records per shard and sign, branch and depth,
or per shard and final digit triple for plus. [It checks](audit.txt)
140 minus and 128 plus forms. The proof of the upstream transport
remains distinct from these finite comparisons.

## What remains at twice K

The X boundary does not exhaust the silent cases. [Logging](stops.py)
the unprefixed sweep gives [40 other packed forms](silent.txt)
with multiplicity 16 apiece. Exactly 320 have $K=531441$ and
320 have $K=1594323$. All have d zero and first dilation orders
$(h+1,h)$ on X,Y respectively for $K=729\cdot3^h$, h six or
seven. Thus the Y input ties K. These histories are silent
strictly below $2K$ and were never included in the X extension.
[The positive-start list](positive.txt) contains 32 of those same
forms. The [state comparison](states.py) checks each of the 402
positive representatives byte for byte. Thus 512 unit prefixes
remain silent on every positive start as well as the unprefixed
start. The remaining 128 stop only without initial zeros. In total
$640+402\cdot512=206464$ weighted tests are unresolved. Neither
branch triggered the input guard.

[Recovery](recover.py) matches all these keys back to the actual
[640 oriented prefixes](residual.txt), with columns word, sign,
g, depth, K and a flag for silence also on positive starts. At $2K$ the leading Y path would need offset
1458 and X would need 486. The error table was proved only
strictly below twice its first cutoff. Compute the missing
nonlinear terms on the individual paths before combining forms
at this boundary. A longer direct Y jet alone cannot justify
a continuation of the existing calculation.

## Replay

Use Python 3.9+ with assertions, POSIX fork, a C++17 compiler
and scratch space. The direct ghosts also use GMP with C++ headers. Run from this directory. The eight workers
can take several minutes. For the 55-unit plus control use the
jobs file from the [previous replay](../cost36/README.md#replay)
or regenerate it below. Reuse the degree-814 rows if available.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ledger.py | diff -u ledger.txt -
for n in 20 21
do
    mkdir "$d/$n"
    python3 -B generate.py "$n" > "$d/$n/m.cpp"
    (cd "$d/$n" && c++ -std=c++17 -O3 m.cpp -o m && ./m)
done
python3 -B summarize.py "$d/20" "$d/21" | diff -u descent.txt -
c++ -O3 -std=c++17 ../cost36/filter.cpp -o "$d/oldfilter"
"$d/oldfilter" > "$d/oldjobs"
python3 -B routes.py 20 > "$d/check.cpp"
c++ -O3 -std=c++17 "$d/check.cpp" -o "$d/check"
cat "$d"/20/part? | "$d/check" 2>"$d/control"
diff -u control.txt "$d/control"
"$d/check" plus < "$d/oldjobs" 2>"$d/plus-control"
diff -u plus-control.txt "$d/plus-control"
c++ -O3 -std=c++17 filter.cpp -o "$d/plus38"
(cd "$d" && ./plus38)
python3 -B routes.py 21 emit > "$d/form.cpp"
c++ -O3 -std=c++17 "$d/form.cpp" -o "$d/form"
python3 -B audit.py "$d" 2>"$d/sample-hist" | diff -u audit.txt -
cat "$d"/21/part? | "$d/form" 2>"$d/minus" | python3 -B pack.py > "$d/m"
cat "$d"/jobs? | "$d/form" plus 2>"$d/plus" | python3 -B pack.py > "$d/p"
diff -u minus.txt "$d/minus"
diff -u plus.txt "$d/plus"
python3 -B ../scale13/rows.py "$d/rows"
python3 -B scan.py "$d/rows" "$d/m" 403 | diff -u minus-scan.txt -
python3 -B scan.py "$d/rows" "$d/p" 403 | diff -u plus-scan.txt -
awk 'substr($2,46,1)==1 && $3%5!=0' "$d/m" > "$d/tied"
python3 -B wide.py "$d/rows" "$d/tied" 403 | diff -u wide.txt -
c++ -O3 -std=c++17 ../ghost33/ghost.cpp -lgmpxx $(pkg-config --cflags --libs gmp) -o "$d/ghost"
"$d/ghost" > "$d/ghost.txt"
python3 -B boundary.py "$d/tied" "$d/ghost.txt" | diff -u boundary.txt -
awk 'substr($2,46,1)==0 && ($3==531441 || $3==1594323)' "$d/m" > "$d/y"
mkdir "$d/logs"
python3 -B stops.py "$d/rows" "$d/y" 403 "$d/logs" >"$d/ystats"
python3 -B states.py "$d/logs"
python3 -B recover.py "$d" 2>"$d/hist" | diff -u residual.txt -
python3 -B report.py | diff -u report.txt -
~~~
