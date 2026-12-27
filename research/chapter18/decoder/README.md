# Recovering the incoming digit at (162,324)

Base `a4e410d9f16498f7df819639036f8dcb15ce10c4`. The [scaled prediction](prediction.md)
fails. The [follow-up](extension.md) succeeds with the **order** of the
discrepancy. One correction to its premise is needed. The eight ambiguous
keys have zero $g_{240},g_{242}$, but $g_{234}$ can be nonzero.

For a tie word $T$ let $s$ be the leading coefficient of $B(T)$,
$g=s(A(T)+B(T))$, $E=sB(T)-A(T)^2$. Read 2 as −1. The following tuple
determines the last digit in the finite product covering all lengths.

$$
(s,g_{162},g_{216},g_{234},g_{240},E_{378},E_{396},\min(\operatorname{ord}E,412)).
$$

Use the [table](expected.txt) with columns $g_{242},E_{402},E_{404}$
omitted. The remaining eight input columns have 161 distinct keys.
The order column 412 means zero through 411, allowing infinite order.
The eight inputs are the unique minimum among **fixed subsets** of
the eleven input columns, counting the clipped order as one query.
The script checks every smaller subset and every size-eight subset
for a pair agreeing there with distinct digits. This cost convention
does not count the coefficient probes needed to evaluate an order.

## Separations

The four tripled readings $g_{162},g_{216},g_{234},E_{378}$ give 47 keys,
all ambiguous. Including s gives 94 keys, 50 ambiguous. For instance
`111111121` and `111211112` agree even with s. Including all of g through
242 and E through 404 with s gives 148 keys, eight ambiguous. With
the order added through 405, 407 and 411 there are respectively four,
two and zero ambiguous keys. The words `111212111` and `122211212`
have identical signed windows even through E degree 410. Their first
ten input columns are $(1,2,0,1,0,0,0,0,0,0)$, with orders 411 and
at least 412 respectively. This proves the cutoff sharp at fixed g
through 242.

In the original parameter, test every pair of inclusive endpoints
in $[242,251]\times[404,411]$, always including s. The minimal
sufficient pairs under componentwise comparison are
$(242,411),(243,407),(245,405),(251,404)$. The claim is restricted
to this rectangle.

## Invariance

The full original windows have possible support only at the five g
and four E degrees listed in the table. For each such exponent n
the first possible change under $t\mapsto u t+O(t^2)$ over
$\mathbf F_3$, $u\ne0$, occurs at or above $n+3^{v_3(n)}$ by
Frobenius, since n is even and $u^n=1$. These bounds are at least
243 for g and 405 for E. The trigger is unchanged at even degree 324,
so g and E transform by composition. Order is invariant and hence
so is the eight-input decoder. Extending raw windows can lose this
property. For `212212121` only $g_{162}=1$ contributes below 243,
and $t\mapsto t+t^2$ adds 2 to $g_{243}$ by expanding
$(t^{81}+t^{162})^2$.

## Coverage and replay

Use the [incoming-edge reduction](../paths/README.md#depth-162-and-a-clipped-order)
and its archive and safety assumptions. Only the two unit edges from
709 produce these ties. Write A,B for the parent responses, of orders
108 and 162. Then $A(T)=B-bA^2$ for digit b. The bound in
[Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
at $P=324$, $n=432$ gives $B(T)=A^3$ strictly below 432.
Thus $s=A_{108}$. For $242\le k\le269$, through k use
$g=sA(T)$, and through $162+k$ compute E by subtracting the square
of that truncated g from $sA^3$. The missing square terms start at
$163+k$ or later. The cube needs parent coefficients only through
$\lfloor(162+k)/3\rfloor$.

[deep.py](deep.py) visits the reverse closure of 709 from the root,
keyed by vertex and **all** finite machine rows, using lossless
compression and no parameter alignment. Equal keys have identical
successor keys, so exhausting this finite queue covers every path
to 709. Both outgoing units are measured before projection.
[transition.cpp](transition.cpp) widens the [spectra implementation](../spectra/transition.cpp)
to 16-bit slots for modulus 729. At k = 242 and 251 respectively
the traversals visit 31,556 and 33,510 states, inspecting 17,552
and 19,140 unit edges. Projecting the second run gives exactly the
same 156 window-and-digit records as the first. The digest uses
sorted unique ASCII trit strings for s, g degrees 162–242, E degrees
378–404 and b, joined by newlines without a final newline.

[check.py](check.py) also replays all 161 representatives through
411 via the defining integer ghost equations. These finite checks
and the coverage argument have not been formalized in Lean.
Run from this directory with Python 3 and a C++17 compiler.

```sh
python3 -B check.py | diff -u expected.txt -
```
