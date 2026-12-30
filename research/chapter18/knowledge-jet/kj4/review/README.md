# KJ4 review · Six tangent obstructions from three pairs

Base `d37490ec2070022e292a1b300975f07e2d68fa5a`. Take the
[KJ2 parents and exclusive cuts](../../kj2/README.md) with **one
tangent substitution** on all projected inputs. Triples are in H,E,A
order with origins 2268,648,324. All parents below have x=2,s=1.

## Witnesses

For each row, the [certificate](expected.txt) gives two units U
constant coefficient first. Each substitution $tU(t)$ takes the
source to the target modulo cubes through the indicated windows.

| k | Source | Target | First match | Second match | Free coefficients |
|---:|---|---|---|---|---|
| 190 | `21121012212` | `012212012211` | (324,311,298) | (311,324,298) | All zero |
| 191 | `011122012211` | `011211012212` | (324,310,299) | (310,324,299) | $U_1=2$ |
| 191 | `011111012212` | `011122012211` | (299,324,310) | (299,310,324) | $U_1=2$ |

The first and third sources give (6804,2) on child 21 and (7128,2)
on child 22. Their targets give (7128,1) and (6804,1). Reverse those
answers for the second row. Thus even depth alone fails at all six
triples. The first pair comes from [Cycle 41](../../../contact41/README.md).
The [KJ2 pair](../../kj2/windows/README.md) already matched
(324,302,299) but fell short of the second row's E cut of 310.

## Consequences for the whole box

A match persists at every coordinatewise smaller triple, since terms
above a cut cannot affect lower terms under substitution. To escape
all six obstructions within the box from 0 through 324 inclusive,

* If H is below 300, the last row forces E and A at least 311.
* If H is at least 300 and A is at least 300, no further cut is forced.
* If H is at least 300 and A is 299, the middle row forces H and E at least 311.
* If H is at least 300 and A is below 299, the first row forces H and E at least 312.

The [replay](tangent.py) also counts the complement directly by
partitioning on the boundary planes. Exactly 312652 triples remain,
with minima (0,311,311), (300,0,300), (311,311,299), (312,312,0).
Proving these four suffice requires separate upper bounds.

## Independent calculation

The [KJ2 ghost reader](../../kj2/review/witness.py) obtains both
response coordinates from integer ghosts through degree 971 for
parents and 2915 for each child. It reconstructs the projected
parents and measures both unprojected child hits directly. The
[precision bounds](../../review/README.md#checks-and-precision) apply
unchanged. No census output or child lookup is used.

Fit the input with cut 324 using the [KJ3 routine](../../kj3/review/check.py).
At offset i from a projected head at degree d, varying $U_i$ changes
the current coefficient by $dX_d U_i$. Solve uniquely at noncube
degrees and use the free choices in the table at cube degrees, zero
unless specified. Verification expands every monomial with that one
unit, projects again and compares all three inputs. First mismatches
in the certificate are absolute degrees and source/target trits.

The last two controls fit E or A on `12212012212` to `12212012211`
with $U_2=1$ at k=190, and `12111012212` to `12111012211` with
$U_4=1$ at k=188. The shorter of the E,A matches reaches cuts
307 and 305 respectively. These are redundant for the six global
obstructions but check the separate strata.

Run from the repository root with Bash, Python 3.9+, C++17, GMP
and pkg-config.

~~~sh
bash research/chapter18/knowledge-jet/kj4/review/replay.sh
~~~
