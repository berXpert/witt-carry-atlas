# D7 · Why 1245 is late, and what the words themselves show

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41`,
`codex/astra-18-dual7`. [Initial forecast](prediction.md) `62831f3`
and [arithmetic follow-up](arithmetic.md) `56e15a7`. Use exclusive
cuts and [D6 IDs](../matrix6/README.md) throughout. In order 0–5
these are $0^z$ followed by `2111e212211`, with e = 1 then 2 and
z = 0,1,2 within each group.

**The exceptional quadruple loses one input dimension at the first
two slots.** The next two slots determine the error that usually
obstructs at 4868. Its first obstruction occurs at 4871. On the
actual words two histories suffice to rule out a cube scalar, four
to rule out a filtered matrix. All six admit a common filtered
ternary linear map on their actual differences.

## Formal omissions · a three-step test

Keep the [D4 windows](../boundary4/README.md) and formal omissions
$t^{1458}d_i(u)$ with $u=t^3$, $\deg d_i<162$. Use normalized
input and output columns $a_i,b_i$ of [D5](../matrix5/README.md)
in the ordered basis $t,t^2$. Thus row r at u-index k reads input
degree $2673+r+3k$ and output degree $4131+r+3k$. Write
$g_i=(a_i)_2-(a_i)_1$. The first three input differences on the
exceptional indices are

| ID | $a_i(0)$ | $[u^0,u^1,u^2]g_i$ |
|---|---|---|
| 1 | (2,2) | 0,0,0 |
| 2 | (2,2) | 0,0,1 |
| 4 | (2,2) | 0,2,2 |
| 5 | (2,2) | 0,2,0 |

Only 0 and 3 have leading vector (2,1). Hence only quadruple
1245 lies in the hyperplane of equal constant coordinates. This
explains the upper bound 593 on its input rank among 594 slots.
[D6's elimination](../matrix6/expected.txt) attains it even on the
finite shifts. Locally the determinant of columns 1 and 4 has order
one in u, so with unrestricted shifts the missing constant difference
is the only constraint as well. Indeed eliminating the unit first
entry leaves a unit times u on the other row.

Let $M$ be D5's matrix, $E_i=b_i-Ma_i$ and write $c_i=d_i(0)$,
$h_i=[u]d_i$. To avoid inversion the replay computes
$F_i=\det(a_0,a_1)E_i$ via two determinants. The factor has constant
2. Through u-index 246 the only nonzero residuals are

$$
 F_4=F_5=(2u^{246},u^{245}+u^{246})\bmod u^{247}.
$$

Thus the unweighted error at 4868 is $2(c_4+c_5)$, exactly the
coefficient of u in the second minus first input coordinate.
The first-row error at 4870 is $c_4+c_5$. Both are already known
from earlier input slots, so adding these two readings to M gives
a filtered linear recovery through 4870. Degree 4869 is a cube.

For a zero input, $c_4+c_5=0$. The next coefficient of the same
input difference gives $c_2+2c_4+2(h_4+h_5)=0$. Consequently
the output at degree **4871** is
$$
 2(h_4+h_5)=2c_2+c_4.
$$
The [saved relation](../matrix6/expected.txt) for 1245 has
$c_2=0,c_4=2$. Direct convolution checks full zero input and
first output (4871,2). This explains the delay on actually allowed
formal directions. Combining omissions does not give a word pair.

## Arithmetic differences · a separate experiment

Use the unmodified words with $Y=A(w2)$, $X=A(w21)$ and
$T=A(w212)$. Compare $[X_i-X_j]$ to $[T_i-T_j]$ with the same
shift 1458, in fixed word coordinates. Integer ghosts supply X
below 3564 and T below 5022. Their first noncube terms are
(2431,1) and (3889,2) in every word. Strip $t^{2430}$ and
$t^{3888}$ from the projected differences. Thus both rows have
378 slots at maximum precision. This comparison includes earlier
coefficients than D5 and fits new maps without prescribing M.
No response window for V is extended.

### A common linear map survives

Enumerate the 121 nonzero vectors of six coefficients with zero
sum up to sign. The same combination of X and T always has first
terms $(j,c)$ and $(j+1458,-c)$.

| j | 2432 | 2435 | 2437 | 2438 | 2441 |
|---|---:|---:|---:|---:|---:|
| Count | 81 | 27 | 9 | 3 | 1 |

Thus both difference spans have dimension five and the induced
map preserves the shifted filtration. An adapted echelon basis
extends the map to the full tails by sending the unused coordinate
vectors to zero. The same extension works at every earlier cut.
The predicted linear failure was wrong.

### A scalar fails for every pair, a matrix for every quadruple

A scalar acts by the same series on both rows. A filtered matrix
over $\mathbf F_3[[u]]$ has its upper right constant zero. For
each subset subtract the first word from every other one and solve
the coefficient equations in increasing output degree, including
the earlier slots just described. A leading failure at degree n
means solvability at exclusive cut n and impossibility from n+1.
The first failures are earlier than the D4 range 4374–5022.

| Test | Histories | First failure |
|---|---|---|
| Scalar | 12 and 45 | 4147 |
| Scalar | Other 13 pairs | 4141 |
| Matrix | All 15 pairs and 20 triples | None below 5022 |
| Matrix | 0123 and 0345 | 4142 |
| Matrix | 1245 | 4145 |
| Matrix | Other 12 quadruples | 4139 |

The triple forecast failed. In particular even the four-word
matrix obstruction leaves the filtered ternary linear map intact.
The matching exceptional subset in the two experiments is a finite
observation. The formal three-step calculation alone does not prove
the arithmetic cutoff.

Here are short witnesses independent of the linear solver. For
01 let a,b denote the normalized actual X,T differences. The
determinant $\det(a,b)$ starts at $(84,2)$ in u. The second
entry of a is a unit, so the second equation determines the scalar
and the first fails precisely at $3889+3\cdot84=4141$.

For a quadruple write $a,b,c$ for the three normalized input
differences from its first member. Use weights
$(\det(b,c),\det(c,a),\det(a,b))$, dividing all three by the
largest common power $u^k$. Before division the weighted input is
identically zero by expansion. With 378 slots the divided relation
is therefore certified below u-index $378-k$. Apply the same
weights to the targets.

| IDs | k | First terms of divided output rows in u | First absolute degree |
|---|---:|---|---:|
| 0124 | 3 | (84,2), (83,1) | 4139 |
| 1245 | 4 | (87,2), (85,2) | 4145 |

A matrix must preserve these relations at the displayed precisions.
The weights are tests of module linearity on actual differences,
without any assertion that the weighted sums are themselves words.

## Replay and scope

[Code](check.py) · [Expected](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual7-fast
python3 research/chapter18/duality/matrix7/check.py /tmp/witt-astra-18-dual7-fast | diff -u research/chapter18/duality/matrix7/expected.txt -
```

For target row r at index k, the solver uses the reversed input
coefficients through k as coefficients of the unknown multiplier.
It keeps separate pivot systems per matrix row, sharing one for the
scalar. The first inconsistent augmented equation gives the sharp
failure. The arithmetic tests cover these six histories only.
The proofs use D4–D6 and finite computations. No Lean theorem,
parameter orbit comparison or arithmetic collision is asserted.
