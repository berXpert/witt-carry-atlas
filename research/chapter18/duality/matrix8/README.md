# D8 · Extending an actual word matrix by one history

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`,
`codex/astra-18-dual8`. [Forecast](prediction.md) committed as
`36cefd2` before replay. All precisions are exclusive.

**A triangle of minimum determinant order gives the sharp four-word
test.** If the matrix has already been fitted on a different triangle
through 5022, each excess unit of determinant order costs three degrees
of prediction. This occurs in 26 of the 60 extensions. The largest loss
is nine degrees. Both first obstruction degrees are invariant under
every common invertible parameter change.

## Domain and two questions

Use the [D7 arithmetic rows](../matrix7/README.md), with IDs 0–5 in
order $w=0^z$ followed by `2111e212211`, e = 1,2 and z = 0,1,2
within each group. Observe X = A(w21) below N−1458 and T = A(w212)
below N. The maximum N is 5022. Project modulo cubes and strip
$t^{2430}$ and $t^{3888}$ respectively. Earlier noncube slots vanish.
In the basis $t,t^2$ over $R=\mathbf F_3[[u]],\ u=t^3$, the resulting
vectors $x_i,y_i$ have 378 terms per row at the maximum. At smaller
cuts retain slot k in row r exactly when $3888+r+3k<N$, for r = 1,2.

Seek a matrix M taking every input **difference** to the corresponding
output difference. It is filtered when $M_{12}(0)=0$, so it respects
the slot cuts even when row lengths differ. Equivalently fit the points
by one affine rule with a common translation. No formal omission or
extra shifted word is supplied.

1. At a given N, may we choose any matrix fitting all four histories
   through that cut?
2. If M already fits a specified triple through 5022, how long does
   the same M predict the fourth word relative to the triple?

These questions can differ even though each triple fits at full cut.

## Extension criterion

For an ordered triple i,j,l let
$$
 A=(x_j-x_i, x_l-x_i),\quad B=(y_j-y_i, y_l-y_i),\quad
 k=\operatorname{ord}_u\det A.
$$
Changing the order preserves k. Every sample has $2\le k\le5$.
For each triple the entries of $B\operatorname{adj}A$ vanish below k,
and its upper right entry also vanishes at k. These are short
finite checks. For any lifts of the observed rows to R they imply
$M=BA^{-1}$ is integral and filtered, giving a fit at full precision.
Any two full fits agree modulo $u^{378-k}$ by right multiplication
by the adjugate. Only that common part is used to predict first errors.

Now fix a quadruple. Subtract one base point and write the three
input differences as a,b,c with targets p,q,r. Form
$$
 (d_1,d_2,d_3)=(\det(b,c),\det(c,a),\det(a,b)),\qquad
 h=\min_j\operatorname{ord}_u d_j,\qquad
 E=(d_1p+d_2q+d_3r)/u^h .
$$

The fourth affine coefficient is $-d_1-d_2-d_3$, up to the same
division. These four coefficients are the signed triangle minors,
as follows by expanding the third difference after a change of base.
In particular h is the minimum over all four triangles, and E
changes at most by a sign on reordering. The weighted input vanishes
identically by the two-row determinant identity.

**Fresh fit.** Given a filtered fit for a minimum-order triangle, a
quadruple fits at N exactly when E vanishes at that cut. Necessity
follows from the relation. For sufficiency take the minimum triangle
fit. Its error on the remaining point, multiplied by that point's
affine coefficient, equals E. This coefficient is a unit in R, so
its inverse preserves the filtration. This also proves the criterion
at a cut with only one row exposed at the last index.

**Existing fit.** For any specified triangle of order k the same
identity multiplies its fourth-point prediction error by
$u^{k-h}$ times a unit. Hence if E starts at absolute output degree
n, the prediction first fails at

$$
 n-3(k-h).
$$

For these data n is at most 4145, well within the common precision
of all lifts and all full fits. More explicitly, division by $u^h$
leaves E known modulo $u^{378-h}$ and a fixed prediction is known
modulo $u^{378-k}$. All displayed first slots are strictly below
these bounds. There is no extrapolation past the last observed slot.

## Results

| Four histories | First failure with a fresh fit | Count |
|---|---:|---:|
| 0123, 0345 | 4142 | 2 |
| 1245 | 4145 | 1 |
| All others | 4139 | 12 |

| First failure with an existing fit | 4130 | 4133 | 4136 | 4139 | 4142 | 4145 |
|---|---:|---:|---:|---:|---:|---:|
| Extensions | 1 | 4 | 17 | 30 | 4 | 4 |

For 025 adding 3, k = 5 and h = 2. The target minus prediction
first gives 2 at 4130. Refit using 023 and agreement holds through
degree 4138. For 1245 all four orders equal 4, so every choice
reaches the same first obstruction at 4145. Its exceptional delay
is in E itself. The order excess alone cannot explain that delay.

## Common change of parameter

Let $f=\epsilon t+O(t^2)$ with $\epsilon=\pm1$,
$\sigma(u)=f^3$ and G the residue columns of f and $f^2$.
As in [D5](../matrix5/README.md#transpose-and-changes-of-parameter),
the action at origin e is
$$
 L_e v=P_e\sigma(v),\qquad P_e=(f/t)^eG.
$$
The factors are invertible and filtered. Each input minor transforms
as $d'_j=\det(P_{2430})\sigma(d_j)$, preserving all orders. Thus
$$
 E'=\det(P_{2430})(f^3/u)^h L_{3888}E .
$$
The prefactor is a unit, so n is unchanged. For the evaluation
error of a fixed triangle use the transported matrix
$P_{3888}\sigma(M)P_{2430}^{-1}$. Its error transforms by
$L_{3888}$ alone. A first coefficient at absolute degree m therefore
scales by $\epsilon^m$. This applies also to any recomputed full
fit by agreement below the common bound. Holding matrix entries
fixed or using different parameters on different words is outside
this invariance statement.

## Replay and limits

[Code](check.py) · [Results](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual8-fast
python3 research/chapter18/duality/matrix8/check.py /tmp/witt-astra-18-dual8-fast | diff -u research/chapter18/duality/matrix8/expected.txt -
```

The replay regenerates all six actual word rows by integer ghosts.
It computes the primitive relation and separately evaluates the
triangle quotient on each omitted point. For each quadruple the
output lists the fresh degree, then (k, fixed degree, leading trit)
in order of the omitted ID. Direct substitution by $\pm t+t^2$ and
$\pm t+t^4$ repeats all 60 evaluations. The extension and covariance
proofs are algebraic. The coefficients and order bounds are finite
checks for these six histories. No additional V window, uniform word
result or Lean theorem is claimed.
