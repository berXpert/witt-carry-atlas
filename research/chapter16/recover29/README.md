# The right central rank at thirteen is 372

Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.
[Minor entries](minors.txt) · [Determinants and source hashes](results.txt)
· [Checker](minors.py)

Ten of the twelve internal cuts now attain the [triangular
bound](../middle/reduction.md) for the numeric vector at length
thirteen. The results for cuts one through four use integer arithmetic.
The later minors combine exact elimination with [randomized product
checks](../signed29/scan.md) during table generation.

| Cut | Lower bound | Upper bound | Evidence |
|---|---:|---:|---|
| 1–4 | $3^j$ | $3^j$ | 81 independent rows at cut four |
| 5 | 58 | 243 | Fix $X_6=0$ |
| 6 | 130 | 729 | All sampled prefixes |
| 7 | 372 | 372 | Independent columns on 390 rows |
| 8–12 | 130, 50, 24, 16, 14 | Same | Propagation from cut seven |

The output cut has rank thirteen. Summing the logarithms to base
two gives between 66.028 and 70.583 bits on the unit-spaced line.
This is between 45.77% and 48.94% of full cost at this length.
The [one-half limit](../central/limit.md) remains open.

## Why the sample suffices

At cut $j$ take the constant, $f_1,\ldots,f_j$ and then for
$i>j$ all intercepts of $f_i$ at $X_i=0$, ordered by the intervening
digits. These columns span by triangularity. For cut four use only
$i\le9$. [The early scan](early.cpp) computes the first nine probes
on all 6,561 eight-digit prefixes with later digits zero. It keeps
all ghost rows through fourteen but only coefficients through
$h_9=19693$. Stopping at ghost row nine gave incorrect intercepts.
The full capped calculation agrees with the first nine readings
on all 31,590 sampled triples after accounting for the slope in
$X_9$. The first 81 of 126 columns already suffice.

The [signed scan](../signed29/README.md) has all suffixes for
108 prefixes of length six. At cut seven these give only 324 rows.
[Add](extra.py) the 22 missing three-digit prefixes followed by
three zeros. Order the resulting 130 six-digit prefixes numerically
and vary the seventh trit within each. This gives 390 rows for all
372 generators. The generator family remains independent on these
rows. The [propagation proof](../middle/reduction.md) gives all
later internal ranks. At cut six test full row rank on the 130
prefixes. Restricting to prefixes ending in zero gives 58 independent
rows already on the columns with $X_6=0$ at cut five.

## Recover the omitted terms

The signed scan discards shifts which disappear in balanced
contractions but may affect individual intercepts. To restore
$f_{12}$ add the contributions of rows $b=0,\ldots,10$. For
$f_{13}$ use $b=0,\ldots,9$. Use the [reversed coordinates](../signed29/recurrence.md)
$Y_b$, with $Y_0=1+z$, $m=14$, $h=h_i=3^i+2(m-i)$ and $s=m-b$.
Both slots are prime to three. Differentiating before reduction,
the missing term for one row equals
$$
 -h^{-1}[z^h]\,zY'_b\,Y_b^{3^s-1}.
$$

Define the Cartier section $S_c(\sum a_k z^k)=\sum a_{3k+c}z^k$.
Over the ternary field the large power is the product of the
$s$ polynomials $Y_b(z^{3^k})^2$ for $0\le k<s$.
Begin with $v=zY'_b$ and $l=h$. Replace $v$ by
$S_{l\bmod3}(vY_b^2)$ and $l$ by $\lfloor l/3\rfloor$.
This consumes the first factor because $S_c(AB(z^3))=S_c(A)B(z)$.
Repeat $s$ times and read $-h^{-1}[z^l]v$.
The degree after each section is at most $3^b$.
[The implementation](restore.cpp) uses GMP with 32-bit slots for
the reduced products. Every coefficient is at most $4(3^{10}+1)$.
The integral residuals use the earlier [packing routine](../ancestry/scan.cpp).
The same procedure restores every triple at lengths six through
eight against the previous full tables.

## Replay

For a quick verification run `python3 -B research/chapter16/recover29/minors.py`.
It checks the four saved square matrices over the ternary field.
Their sizes in order are 81, 58, 130 and 372. This checks elimination
only. The [output](results.txt) records zero-based selections or omissions.

For a full replay use Bash, Python 3.10+, C++17 and GMP, with
assertions. Set `B` to the [Cycle 28 tables](../balanced28/README.md)
and `S` to the directory with `table13` and the mode-3 binary `scan`
from the [signed replay](../signed29/README.md). Adjust GMP include
and library paths as needed. The supplement can use a scanner built
with `-DEXACT` for a slower deterministic run. The recorded large
tables used the checked FFT path, including 62,365 verified products
for the 22 extra prefixes. The early scan was also replayed
entirely with GMP.

```bash
set -eo pipefail
D=research/chapter16/recover29
T=$(mktemp -d)
cp "$S/table13" "$T/"
python3 -B "$D/extra.py" "$S/scan" "$T"
sed '/^    void end(/,$d' "$D/../balanced28/scan.cpp" > "$T/core28.h"
echo '};' >> "$T/core28.h"
c++ -O3 -std=c++17 -DEXACT -I"$T" -I"$D" "$D/early.cpp" -lgmpxx -lgmp -o "$T/early"
"$T/early" 0 6561 > "$T/early13"
c++ -O3 -std=c++17 "$D/restore.cpp" -lgmpxx -lgmp -o "$T/restore"
for n in 6 7 8; do
    seq 0 $((3**(n-3)-1)) | "$T/restore" "$n" > "$T/offset$n"
    "$S/scan" "$n" 3 0 $((3**(n-1))) > "$T/raw$n"
done
export PYTHONPATH="$D:$D/../signed29"
python3 -B -c 'from jobs import prefixes; print(*(81*x+k for x in prefixes(13) for k in range(81)))' |
    "$T/restore" 13 > "$T/offset13"
python3 -B -c 'from extra import extra; print(*(81*x+k for x in extra() for k in range(81)))' |
    "$T/restore" 13 > "$T/more13"
python3 -B "$D/minors.py" "$T" "$B" | diff -u "$D/results.txt" -
cmp "$D/minors.txt" "$T/minors.txt"
```
