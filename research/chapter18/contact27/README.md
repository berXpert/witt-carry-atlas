# Why the first zero removes winners

Base `536c036e222338e3afb6a20a9cffad9ac38b3f85` · [Forecast](prediction.md) `4a873f1` · [Paths and contributions](expected.txt)

Use [cycle 26](../contact26/README.md) at 8/7, in word coordinates.
After z zeros and nine units append N unit pairs, $N\ge6$.
Measure graph offsets in units of $3^{N-2}$, so the record is at
51. Among the old winners that disappear, the **eighth unit c**
gives the new first coefficient. The entire change through the
record for N = 6,7,8 is
$$
 C_z-C_0=c(T^{18}+T^{36})\qquad(z>0),
$$
where T here denotes the normalized series variable. The old
term $T^{51}$ survives. Earlier terms now determine the contact.

| N | Old winners | Lost | Remaining | All surviving negative tests |
|---|---:|---:|---:|---:|
| 6 | 12 | 4 | 8 | 224 |
| 7 | 14 | 2 | 12 | 640 |
| 8 | 12 | 4 | 8 | 640 |

The [insertion argument](../contact25/README.md#the-remaining-paths-and-the-positive-comparison)
preserves terms strictly before normalized 51, with the same
eighth digit, for the induction from 7 and 8. Thus the first hit
18 and its sign persist on all these lost paths. The preceding
derivative and transfer hypotheses are unchanged.

## The cancellation

Write A and B for the centered rows after nine units, with
coefficients at absolute degrees $243+i$ and $405+i$. Pull the
final graph row back along **all** N pairs. Remove the common
Frobenius power $N-2$ and call the resulting polynomials U,V
in Frobenius F. The [reverse path test](../contact25/tails.py)
leaves $U_0=0$ and $V_0\ne0$. The negative slots are fixed by
[support](../support/README.md#initial-zeros-and-coverage).
Through offset 51 the nonlinear contributions also agree, as
verified below. Thus on changing z the graph changes by
$U(F)\Delta A+V(F)\Delta B$.

For every lost word, at 6 and 12 the nonzero weighted changes
are 2 from A and 1 from B. They cancel. At 18 the sum is
$$
 U_1\Delta A_6+U_2\Delta A_2+
 V_0\Delta B_{18}+V_1\Delta B_6 .
$$
For example on `122111112221221212111` from zero to one initial
zero these terms are 2,1,1,0. On `122111121112112121222`
only the second term survives, with value 2. The replay prints
the nonzero contributions for all ten lost base paths and tests
the entire series through 51 at every zero state.

In detail, at pair i starting from zero, the incoming scale is
$m=81\cdot3^i$. For a monomial of degree k in the remaining
Frobenius row, $i+k\ge N-2$ on the first component and
$i+1+k\ge N-2$ on the second. By the
[error formulas](../blocks/README.md#endpoint-check-for-the-errors)
strict inequality puts the first possible error at 81 or later
in normalized units. At equality, only the products of the first
sparse slot with slots 1,2,3 and the corresponding linear terms
enter at 27,45,51. Higher slots start at 53. In particular no
centered constant is needed in these errors. The separate injections
have negative degree. This gives the three corrections in
[check.py](check.py) and explains why all z dependence is linear.

## A smaller state

The direct seed cutoffs are A through 260 and B through 456.
The [two-unit windows](../realize/README.md#two-unit-steps) let
us do better. In stripped degrees (subtract the two baselines),
set $U=B-aA^2$. Modulo $t^{6m}$ the output is
$$
 X=A^3+t^{2m}(aA^4-bU^2)+t^{4m}A^5,
 \quad Y=U^3+bt^{4m}U^4.
$$
At m = 27, X through 98 and Y through 132 need only inputs through
44. At m = 9 both outputs through 44 need inputs through 26.
Thus [seeds.py](seeds.py) starts after five units with actual
degrees 44 and 62. The complete degree-62 state is fixed at z = 26.
This is a sufficient precision for projection. We claim no minimum
and retain the degree-814 proof for the derivative tests.

Among 1,504 paths, 176 change first offset, and 352 change first
offset or trit. Those readings stabilize at z = 1. The full series
through 51 can change later, with 64 paths changing last at z = 5.
Thus the winning lists stabilize earlier than the measured series.
An independent review compared the smaller seed calculation with
direct degree-456 states at z = 0,1,2,5 on all 512 seeds. All
2,048 comparisons matched.

## Replay

Run here with Python 3.9+ and assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

The output includes the complete old and new first-offset table
and last-change histograms. This finite research check reuses the
reverse paths and compares the resulting lists to cycle 26.
