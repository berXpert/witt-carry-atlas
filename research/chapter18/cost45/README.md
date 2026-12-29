# 59 units · From sparse descent to a row-17 restart

Cycle 45 · base `0367447fe00c8e105fc1801ef653cbce8228963c` ·
[Initial forecast](prediction.md) · [Restart forecast](restart.md)

The inclusive alternating bound **354166638747178** is still a
lower bound. These finite results use the earlier derivative
transport and terminal equations. They close the local plus
screen and reduce the open minus work. They give no unconditional
upper bound.

## Descent and route checks

Use [the 57-unit comparison](../cost38/README.md) with 22 pairs
in the minus branch. [The generator](generate.py) keeps 16
descent entries from sparse slots through 21. During the first
17 pairs a zero destination makes either second letter identical
on the sparse lists. Store both as one star with weight two
when branching after the first two pairs. At a starred pair
the backward descent stops at zero before consulting that letter.
The implementation asserts this and restores **each actual
letter** before the nonlinear coefficient tests.

The [descent](descent.txt) reproduces the [six-slot totals](../cost44/gates.txt)
in all three classes. There is no exhaustion. Eight unit stops
reach division depth nine. Only the following signed multiplicities
reach the midpoint calculation.

| Depth | Signed histories |
|---:|---:|
| 0 | 29750720 |
| 1 | 1629560 |
| 2 | 7680 |
| 3 | 448 |

[The independent forward filter](plus.py) tests the plus branch
through all 21 slots, restoring every starred choice and sign.
Its 585924 jobs agree with the five-pair inverse calculation.
[The ledger](ledger.txt) checks the strict derivative inequalities
at all depths, restoration below the remaining budget 18640349407750,
and the plus comparison for $k=3^{20}$ and gap $0<d\le3^{16}$.
Here $2k+\lfloor(k+3^{16})/3\rfloor<8k/3$ and $9d<3k$.
The [earlier exclusions](../cost44/README.md#restart-depth-and-inherited-exclusions)
are inherited.

[Route generation](routes.py) retains dilation degrees 0–20,
including division terms, with nonlinear corrections 0–19.
The [minus](minus.txt) and [plus](plus.txt) tables follow the
[previous conventions](../cost38/README.md#forms-and-input-precision).
Tied first inputs stop strictly before K and the others before
twice K. The plus search is also limited to offsets below
$3^{16}$. The largest required positive hit is 3188646, strictly
inside. The [plus scan](plus-scan.txt) omits cases failing the
required constant test. Its 95454177 positive searches all hit.

The [complete row calculation](../scale13/rows.py) gives 403
representatives, zero through 402 inclusive, the last stationary.
The forecast counted one too many. [The full minus scan](minus-scan.txt)
and [summary](report.txt) distinguish guards from silence. To
identify every silent form, take candidates from states zero and
one and [retest those candidates](residual.py) on all states.
Each positive state has exactly the state-one candidate counts.
Equality to the exhaustive silent counts at each depth and K
rules out any missed forms. The [zero](zero.txt) and
[positive](positive.txt) records give prefix, form, K, status
and weight. Form fields are four raw digits, two 21-trit rows,
depth, tie bit, 20 error trits and a plus bit.

## Restart and remaining cases

[Recovery](recover.py) reroutes the matching raw prefixes and
checks each multiplicity. [The 266 patterns](pending.txt) give
depth, K, g, orientation s, positive-state flag and raw history.
Each star independently takes 1 or 2. All 11536 histories
require the zero state, and 7040 also require each positive state.

For the 11360 depth-zero cases without initial zeros, compute
both responses through 34992 from [integer ghosts](ghost.cpp)
on the 48 distinct seventeen-unit prefixes. At row 17 the midpoint
origins are 19683 and 32805. [Pull back](restart.py) the delayed
terminal row through all subsequent ordinary steps. By the
[order identity](../cost43/README.md#exact-first-possible-error-scale)
the first possible later error is at $2187\cdot3^u$, where u is
the common dilation order at row 17. This requires both inputs
through relative 2187 inclusive. Sum every tied leading error
there using the [pair formulas](../cost42/audit.py), converting
back from normalized to raw trits with s. All earlier positions
use the exact inputs alone. This window lies strictly inside
the depth-zero cap. A window may end at K itself and need not
improve every prior test.

[The histogram](restart.txt) gives K, positive-state flag,
boundary, first hit (−1 if silent) and count. This resolves 9856
additional zero-state cases. For the next restart use
[1504 depth-zero words](left.txt) with s, K, flag and boundary,
plus the 176 depth-one histories from pending. For positive
states use the original flagged patterns, including those resolved
only at zero. The positive-state flag does not extend a direct
ghost computation to initial zeros.

## Replay

Use Python 3.9+, C++17, POSIX fork, GMP and assertions enabled.
Allow several minutes and a fresh scratch directory. Run here.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ledger.py | diff -u ledger.txt -
for f in generate plus routes
do
    python3 -B "$f.py" >"$d/$f.cpp"
    c++ -O3 -std=c++17 "$d/$f.cpp" -o "$d/$f"
done
(cd "$d" && ./generate && ./plus)
python3 -B summary.py "$d" | diff -u descent.txt -
cp "$d/routes" "$d/form"
cat "$d"/jobs? | "$d/form" plus 2>"$d/hist" | python3 -B pack.py >"$d/positive"
diff -u plus.txt "$d/hist"
python3 -B fold.py "$d" | diff -u minus.txt -
cat "$d"/packed? >"$d/minus"
python3 -B ../scale13/rows.py "$d/rows"
python3 -B scan.py "$d/rows" "$d/positive" 403 | diff -u plus-scan.txt -
python3 -B scan.py "$d/rows" "$d/minus" 403 | diff -u minus-scan.txt -
python3 -B residual.py "$d"
python3 -B report.py | diff -u report.txt -
python3 -B recover.py "$d" | diff -u pending.txt -
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/ghost"
python3 -B - <<'PY' | "$d/ghost" >"$d/direct"
from itertools import product
print(*sorted({w[:17].replace('*','%s')%p for d,k,g,s,b,w in map(str.split,open('pending.txt')) if d=='0' for p in product('12',repeat=w[:17].count('*'))}),sep='\n')
PY
python3 -B restart.py "$d/direct" "$d/left" | diff -u restart.txt -
diff -u left.txt "$d/left"
~~~
