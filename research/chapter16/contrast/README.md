# Two ways to measure the same excess before the six endings

Base `993a4173789309bfd8948ce642afe3ea7faf02cb`.
Take $w=u0$, $u=vb$ with b a known sign. Put $r=d(u)=d(w)$,
$s=d(v)=5r/9$. The [earlier traversal](../cover/README.md) uses
four long endings 11122, 11222, 22111, 22211 and two short endings
12201, 21102 after w. Apply opposite digits on the negative side.

For all five tested pairs, the larger signed order after a short ending
is $39r+J$, after a long ending $45r+3J$, with the following values.
Each entry is shown as representative / negative.

| w | r | Corrected J | Naive reading at v |
|---|---:|---:|---:|
|12220220|54|18 / 24|6 / 6|
|122112220220|486|54 / 18|60 / 18|
|12220220220220|972|0 / 0|0 / 0|
|12221222220220|1458|54 / 81|54 / 81|
|12222222220220|1458|54 / 81|54 / 81|

Thus the seven-step reading at v already separates the two outcomes
seen at length 19, though it cannot distinguish the two equal successful
families by J alone. The sign b is supplied. The readings are retrospective
and do not choose the continuation.

## Contact transport

Write $A_x=A(x), B_x=B(x)$. Three expressions give J here.

$$
\begin{aligned}
J_v &= \operatorname{ord}(A_v^9+(B_v-bA_v^2)^5)-9s,\\
J_u &= \operatorname{ord}(B_u^3+A_u^5)-5r,\\
J_w &= \operatorname{ord}((B_w-A_w^3)^3-A_w^{11})-11r.
\end{aligned}
$$

These comparisons have simple sufficient hypotheses. Use the
[ghost comparison](../transfer/README.md) and assume $e(v)=9s/5$,
$W_0(v)\ge4s$, $e(u)=5r/3$ and $W_0(u)\ge4r$. The unit update
gives $A_u=B_v-bA_v^2$ and $B_u=A_v^3+O(4s)$. Cubing in characteristic
three gives $J_v=J_u$ whenever $J_u<3s$. The naive reading omits the
quadratic correction in $J_v$. This is safe below excess $s/5$ since
the first correction has order $4(9s/5)+2s$. The first two families
show why the threshold matters.

Write $a=A_u$, $h=B_u$ and $X=A_w=a+h$. The zero update gives
$B_w-A_w^3=-ahX+O(4r)$ since $C(u)=a^3+O(4r)$ and $h^3=O(5r)$.
Thus
$$
(B_w-A_w^3)^3-A_w^{11}
=-X^3a^3(h^3+a^5)+O(11r+2r/3)
$$
using $X^8-a^8=O(8r+2r/3)$. Hence $J_w=J_u$ below excess $2r/3$.
The replay checks the contacts by direct coefficient arithmetic.
These comparisons alone do not establish the continuation formulas.

## Controls and replay

Scan all 3,267 zero-ended words of lengths 4 through 8, including
leading zeros. Of these 2,136 have $e(w)=3d(w)$. Retain those with
$\operatorname{ord}(B_w-A_w^3)=11d(w)/3$. This leaves 64 oriented
roots, including 32 with zero excess. On all 384 tested endings the
orders tie at the endpoint and the delayed orders match the formulas
using $J_w$. This is a selected finite domain. The length-13 example
already belongs to it.

Run from the repository root with the ancestry census through 13,
Python 3.10+, C++17 and GMP. The contact scanner uses precision
$4d+1$ or higher at the measured prefix. It factors out each leading
power before multiplication and checks that a surviving coefficient
is found by relative degree d. The last two columns of the named
[results](results.txt) are corrected and naive excess.

```sh
D=research/chapter16/contrast
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/contrast.cpp" -lgmp -o "$T/contrast"
python3 "$D/check.py" "$T/contrast" "$CENSUS"
```
