# After the last sparse comparison

Base `0fe2294786c639faedcc27391ef48c581d814ca4` · [Forecast](prediction.md) `08ca38f` · [56 tests](expected.txt) · [Five precursor checks](comparison.txt)

The predicted common offset 81 fails. Take $m=3^7=2187$ and
$D=m/3=729$. Of 21,760 ties among length-15 unit words, the
[unit recurrence](../support/README.md) leaves 56 with all slots
silent. Here are the first terms of $H=g^7+E^3+g^5E$ and separate
contact measurements on the lexicographically first word in each row.

| $\operatorname{ord}H-15m$ | Words | Representative | J for that representative |
|---:|---:|---|---:|
| 0 | 12 | `121111111212121` | 19683 |
| 3 | 8 | `121121112212121` | 19686 |
| 9 | 4 | `121121121211221` | 19692 |
| 27 | 24 | `121211212222111` | 19710 |
| 51 | 8 | `121221212222111` | 19734 |

The five measured J values equal $27D$ plus the offset. This is
evidence for an extended transfer. The earlier theorem stops before
$27D$. No J is assigned to the other 51 words. At $d=1134D$ the
cycle-nine ratio requires $J=19764$, above all five measurements.

## Two independent windows

[check.py](check.py) reads the defining ghosts through $5m+243$.
Put $G=g/t^{2m}, F=E/t^{4m}$. Through relative degree $m+243$
the B contribution to g is absent, since $m+243<2m$. Direct
multiplication gives $H/t^{14m}=G^7+G^5F+t^{-2m}F^3$. The cube
uses only indices $(2m+i)/3$ when integral. The check also reproduces
all four previous offsets of 27 at level six.

[compare.cpp](compare.cpp) appends the sign-directed seven digits
to each representative and computes both precursor responses to
$265D$. As in the [previous measurement](../support/README.md#independent-measurement-beyond-the-transfer-cutoff),
the orders are $234D,216D$. [compare.py](compare.py) uses the
double-zero comparison of $x^{26}$ with $y^{24}$, stripping the
common degree first. Here $y=A(v)$ and $x=A(v00)$ can be replaced
through the requested degree by $A(v)+B(v)$ since the next second
order exceeds $432D$. The available $49D$ relative coefficients
cover all five first differences. This uses the earlier
[entrance argument](../entrance/README.md), outside Lean.
Both calculations use the same integer ghost engine.

## Replay

From here with Python 3.9+, assertions enabled, C++17 and GMP, run

~~~bash
set -eo pipefail
dir=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$dir/ghost"
python3 -B check.py "$dir/ghost" | diff -u expected.txt -
c++ -O3 -std=c++17 compare.cpp $(pkg-config --cflags --libs gmp) -o "$dir/compare"
"$dir/compare" <expected.txt | python3 -B compare.py | diff -u comparison.txt -
~~~
