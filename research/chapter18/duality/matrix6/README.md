# D6 · A third word breaks the common matrix

Base `7cdce93296cfdcdda6d155769062822e25d3fe10`,
`codex/astra-18-dual6`. [Forecast](prediction.md) committed at
`61913d5` before replay. All cuts are exclusive.

The other [delayed seed](../../delay15/README.md) gives the third
control **21112212211**. The [D5 matrix](../matrix5/README.md)
works for all three histories through N = 4868. At degree 4868 its
prediction for the new word is short by 1 in the ternary field.
No replacement matrix can fit them. A filtered linear map over the
ternary field still works for every triple in the six-word sample
through N = 5022. With four words even unrestricted linear recovery
fails within the window.

## Word window and test

Use $w=0^z$ followed by `2111e212211`, with e = 1,2 and z = 0,1,2.
Simultaneously observe X below N−1458 and T below N for
$4374\le N\le5022$. As in [D4](../boundary4/README.md) let
$p=A(w),q=B(w),Y=A(w2),Z=B(w2),X=A(w21),V=B(w21),T=A(w212)$.

The [D4 window argument](../boundary4/prediction.md#proof-of-the-comparison-window-before-replay)
applies to these six words. The orders used at the three backward
positions are lower bounds for all such unit runs. The last digits
at rows 11 and 12 are unchanged, and the scalar comparisons cover
both earlier signs. In particular the auxiliary corrections at rows
11 and 12 are retained. The replay checks the resulting Y,V,T below
5022 and Z,X below 3564 against direct integer ghosts. In all six
cases p and q start at (486,1) and (972,1), $q-p^2$ vanishes below
1134, and the first noncube terms of Y and X are (1216,2) and
(2431,1). These checks establish exactly the input conditions for
D4's difference estimates on this sample.

For $u=t^3$, omit $D=t^{1458}d(u)$ from q, with $\deg d<162$,
holding p and the preceding rows fixed. The corrected minus omitted
classes are therefore $[YD]$ and $[-XYD]$. Indeed the Z change
starts no earlier than 3564 and the V change is a cube below 5022.
In the square difference for T, D4 bounds all discarded noncube
terms from 5104 onward. No wider V calculation is needed.

Take d = 1 and strip the cube factors $t^{2673}$ and $t^{4131}$
in the two classes. Denote their vectors in the basis $t,t^2$
over the cube series by a and b. The two residue rows each have
297 slots at maximum precision. The other 161 monomial tests are
simultaneous u-shifts. Number the words as follows. The error is
the first nonzero coefficient of actual minus D5 prediction in
absolute output degree.

| ID | e | z | Constant of a | First matrix error |
|---:|---:|---:|---|---|
| 0 | 1 | 0 | (2,1) | D5 control |
| 1 | 1 | 1 | (2,2) | D5 control |
| 2 | 1 | 2 | (2,2) | (4873,2) |
| 3 | 2 | 0 | (2,1) | (4868,1) |
| 4 | 2 | 1 | (2,2) | (4868,2) |
| 5 | 2 | 2 | (2,2) | (4868,2) |

To test any added column v with target w′, solve
$v=a_0s+a_1r$ by the two determinants divided by
$\det(a_0,a_1)$, a unit. Compare w′ with $b_0s+b_1r$.
The solve is in cube series truncated to 297 slots. D5 proves
that the first two columns uniquely force this answer and that it
respects every earlier synchronized cut. The first mismatch for
d = 1 is sharp since shifting can only delay an error. Thus the
forecast of agreement through 4780 and eventual failure held.

## What changes when arbitrary linear maps are allowed

A matrix commutes with the u-shifts on its full domain. A general
filtered linear map need only satisfy the 162 specified columns per
word and preserve the degree filtration. The two requirements differ
because s,r above can have coefficients past index 161. For example
on word 3 the first such indices are 165 and 166.

At maximum precision interleave each pair of rows by increasing
degree. Position i, starting at zero, reads absolute output degree
$4132+3\lfloor i/2\rfloor+(i\bmod2)$ and input degree 1458 earlier.
For a set of words form the paired columns of these two 594-dimensional
vectors on all shifts. Eliminate in increasing input position,
applying every operation to both components. Keep one normalized
pivot for each leading position and retain zero-input relations.

A filtered map requires every combination to have output order
at least its input order (zero has infinite order). This test on
the reduced generators suffices. In a combination of distinct
input pivots the earliest pivot cannot cancel. When the order
condition holds, sending those pivots to their partners and filling
missing pivot positions with coordinate vectors mapped to zero
extends the rule to the entire filtered space. The same argument
works on truncation. A zero-input relation with a visible output
rules out even an arbitrary linear map, whether filtered or not.

| Histories | Cases | Input rank at N = 5022 | First filtered failure | First output of a full zero-input relation |
|---|---:|---:|---:|---:|
| Any triple | 20 | 486 | None | None |
| Four except 1245 | 14 | 594 | 4868 | 4868 |
| 1245 | 1 | 593 | 4871 | 4871 |
| All six | 1 | 594 | 4868 | 4868 |

The last two columns give degrees. For example 1245 admits a
filtered map through exclusive N = 4871 and has no linear map at
N = 4872 or later in this window. The stored relations for 0123
and 1245 list four strings of 162 trits each, in subset order
and increasing powers of u. A second check by direct convolution
sums the four inputs to zero at full precision. The corresponding
outputs begin at (4868,1) and (4871,2).

## Replay and limits

[Code](check.py) · [Output and relations](expected.txt). From the
repository root use standard Python, or pass the compiled integer
ghost driver for a faster replay.

```sh
python3 research/chapter18/duality/matrix6/check.py | diff -u research/chapter18/duality/matrix6/expected.txt -
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual6-fast
python3 research/chapter18/duality/matrix6/check.py /tmp/witt-astra-18-dual6-fast | diff -u research/chapter18/duality/matrix6/expected.txt -
```

The matrix argument uses D5 and the window uses D4's paper proof.
Word jets and elimination are finite computational evidence. Only
the corrected evaluations are asserted to be words. A zero-input
relation combines formal differences across histories and supplies
no collision between two arithmetic words. No unrestricted family
or new Lean theorem is claimed.
