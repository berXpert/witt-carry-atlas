# RR23 · Splitting the compatibility quotient

Base `7cf8c712253acf3ecacb0788761f920e387ae3fd`.
The [Lean module](../../../../lean/WittCarryAtlas/RR23.lean) uses the
ternary quotients from [RR21](../../rr21/formal/README.md) and the
subtraction operation from [RR22](../../rr22/formal/README.md).

## Formal statement

Fix coefficient index types M, N, P, B. Let I,J be ternary subspaces
on M, K,L on N, S,T on P, and H on B. Write $V_A$ for ternary
coefficient vectors indexed by A and $Q(U)$ for the quotient of
the corresponding coefficient space by U. The two vanishing spaces
in the four blocks are assumed to have the forms
$$
G'=I\times K\times S\times V_B,\qquad
R'=J\times L\times T\times H.
$$
Projection to the first three blocks induces an additive bijection
$$
Q(G'+R')\longrightarrow Q(I+J)\times Q(K+L)\times Q(S+T).
$$

In namespace `WittCarryAtlas.RR23`, `membership` proves the equivalence
of membership in the left sum and the three component conditions.
In the reverse direction the whole last component goes into the grid
summand. The quotient lift `splitQ` is therefore well defined.
Theorems `injective`, `surjective` and `preserves_sub` prove bijectivity
and compatibility with subtraction. The argument allows arbitrary H.

## Application to the carry charts

At 33 the [RR22 theorem](../../rr22/formal/README.md) applies directly.
At 36 use the [chart coordinates](../carry/README.md)
$a=-U_{36}$ and $b=U_{36}+V_{36}+V_{12}$. At a fixed degree d reduce
powers using $a^3=a$, $b^3=b$ and discard products containing ab,
which vanish on both pieces. In homogeneous degree use $a^3=aZ^2$
and $b^3=bZ^2$ with homogenizer Z. These common relations do not
change the quotient by the sum. Split the resulting coefficients into
old terms, a terms, $a^2$ terms and all b terms. A negative remaining
degree gives an empty index set.

The grid admits all a and only zero b. The residual admits all a on
the opposite-sign depth-32805 chart O, all b on the depth-32814
chart, and includes the old zero section everywhere. Interpolation
on each ternary fiber separates the coefficients through power two.
Thus I,J are the old grid and residual equations in degree d.
K,L are the grid and O equations in degree $d-1$, and S,T are
the corresponding equations in degree $d-2$. Residual b equations
give H. This explains the two shifted copies of the grid and O
compatibility cost and the absence of any b contribution.

The chart derivation, reduction and interpolation, and the translation
of the additive bijection to a dimension formula remain outside Lean.

## Replay

Run from the repository root with the pinned Lean toolchain.

```sh
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/WittCarryAtlas"
lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
LEAN_PATH="$tmp" lean -o "$tmp/WittCarryAtlas/RR22.olean" WittCarryAtlas/RR22.lean
LEAN_PATH="$tmp" lean WittCarryAtlas/RR23.lean
```
