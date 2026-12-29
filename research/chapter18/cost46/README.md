# 59 units · Row 19 and the second boundary

Cycle 46 · base `f8682965edac8ab642cac62745936e7a855e812f` ·
[Forecast](forecast.md) at `e6e7633`

All remaining depth-one cases resolve. At depth zero the open
list now has **896 histories without initial zeros** and **192
per positive representative**. The 59-unit inclusive alternating
bound 354166638747178 remains open as an upper bound.

| Initial state | Incoming per state | Row 19 resolves | Additional hits at twice K | Remaining |
|---|---:|---:|---:|---:|
| Zero | 1680 | 624 | 160 | 896 |
| Each of 402 positive representatives | 7040 | — | 6848 | 192 |

The 403 states are those of the inherited degree-814 calculation.
The transfer to arbitrary positive counts holds only within the
certified input reduction. The forecasts on depth one and on
positive agreement held. Row 19 alone fell short of half.

## Later restart

Start with [the saved lists](../cost45/README.md#restart-and-remaining-cases).
For zero initial zeros we use all 1504 depth-zero words and the
176 depth-one words. [Direct integer ghosts](ghost.cpp) on the 88
distinct nineteen-unit prefixes give both responses through 104976.
At row 19 the midpoint origins are 59049 and 98415. The code checks
all ten sparse pairs and the packing bounds.

[Transport](transport.py) uses the [cached row](../cost33/forms.py)
and [terminal equation](../cost32/forms.py). With F denoting dilation,
a normalized pair p,q and second constant v after it, an ordinary
pullback sends the terminal coefficients x,y to
$$
 (Fx+p\ell(1+qv)x+p\ell Fy,\ qvx+Fy).
$$
For the one-division branch evaluate the terminal expression on
both input basis columns. If C is the undivided expression, the
last pair replaces it by
$$
 p\ell((1+qv)C+c(-\ell P+q(Q+p\ell P))).
$$
Here P,Q are the columns **before** the final pair and the descent
checks $c=1$ and a zero second constant after pulling back one
step. This includes the direct terms even when the terminal
expression vanishes. For an error inserted after that final
pair the earlier columns are zero.

With common dilation order u at row 19, the
[ordinary order identity](../cost43/README.md) gives the inclusive
boundary $6561\cdot3^u$. [The replay](restart.py) explicitly
checks every error scale, including the division, and checks
that none from a dividing step can enter. Add the leading errors
at equality with the same signs as in the [previous audit](../cost42/audit.py).
The input arrays suffice through relative 6561. The boundary is
strictly below the cap $3^{21-d}$ for the actual depth d.
[Histogram](restart.txt) columns are depth, K, boundary, hit
(−1 for silence), trit and count. This leaves [1056 cases](left.txt).

## At twice K

For the 7040 flagged histories the previous scan already certified
silence below $2K$ for each positive state. Their unprefixed copies
also have the same untied form. Use $K=729\cdot3^h$. The
[tie audit](ties.txt) includes a new five-term pattern extending
to stage three. Stage one starts from row 15. The comparison
remains below the inherited cap and within the derivative windows
of the [depth ledger](../cost45/ledger.txt).

For each tie use [the local correction at increment zero](../cost39/README.md#local-correction).
To evaluate those corrections even at stage three, propagate
the midpoint constants by
$$
 T=Y+p\ell X,\quad (X',Y')=((1+p\ell)X+qvT,T).
$$
All prior nonlinear errors have strictly positive offsets, so
they do not enter these constants. For sparse first slots a,b
put $t=b+p\ell a$. The two local contributions are
$q(tT+vpaX)$ and $paX+qvT$, respectively. Multiply each by
its pulled-back coefficient. Other errors start at least at
$3K$ since their scales are powers of three. The trits of the
midpoint inputs are raw, and the sparse slots and pair data are
sign-normalized. The conversion signs on the two factors cancel.

The [coupled input calculation](inputs.py) uses 16 prefixes
and the same guarantees as [cycle 39](../cost39/README.md#dilation-and-the-exposed-coefficients).
The direct terms at order h use Y at 1458. Those at h+1
use X and Y at 486. The verified cancellation
$(1+q_{15}v_{15})x_{h+1}+y_h=0$ removes the unknown input,
and all later reads are at most 162. The code checks $x_h=0$
and the cancellation per word. [Boundary counts](boundary.txt)
give depth, h, unprefixed trit, positive trit and multiplicity.
Equality of the positive trit is tested on all 402 states for
each history, not inferred from equal totals.

The [cross-check](audit.txt) compares the unprefixed nonvanishing
decision on all 6784 flagged histories whose row-17 or row-19
calculation reaches $2K$. Of the 256 short windows, 160 now
hit and 96 extend their silence. This audit shares the inherited
terminal comparison.

## Next inputs

* [No zeros](remaining.txt) gives word, orientation, K, depth,
  last inclusive silent offset. Keep the larger tested window.
* [Positive starts](positive.txt) gives word, orientation, K,
  depth. All remain silent through $2K$ inclusive. There are
  64 at h seven and 128 at h eight. The latter need the new
  stage-three correction before extending the lattice test.

## Replay

Run here with Python 3.9+, C++17, GMP and assertions enabled.
Reuse the cycle 45 degree-814 rows and direct row-17 ghost stream
if available. The first two commands after scratch setup recreate
those inputs.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
c++ -O3 -std=c++17 ../cost45/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/oldghost"
python3 -B - <<'PY' | "$d/oldghost" >"$d/old"
from itertools import product
print(*sorted({w[:17].replace('*','%s')%p for d,k,g,s,b,w in map(str.split,open('../cost45/pending.txt')) if d=='0' for p in product('12',repeat=w[:17].count('*'))}),sep='\n')
PY
python3 -B transport.py | diff -u ties.txt -
python3 -B inputs.py "$d/rows" >"$d/inputs"
python3 -B boundary.py "$d/inputs" "$d/positive" | diff -u boundary.txt -
diff -u positive.txt "$d/positive"
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/ghost"
python3 -B words.py | "$d/ghost" >"$d/direct"
python3 -B restart.py "$d/direct" "$d/left" | diff -u restart.txt -
diff -u left.txt "$d/left"
python3 -B audit.py "$d" "$d/remaining" | diff -u audit.txt -
diff -u remaining.txt "$d/remaining"
~~~
