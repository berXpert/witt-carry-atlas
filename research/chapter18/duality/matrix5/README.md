# D5 · A common matrix after the scalar obstruction

Base `b760d5453bd9503b6c3511f47042190de7446653`,
`codex/astra-18-dual5`. [Forecast](prediction.md) committed at
`329cb41` before replay. All cutoffs are exclusive.

**One filtered matrix works for both D4 controls throughout
$4374\le N\le5022$.** The two corrections determine it uniquely
on the synchronized tails. At N = 4868 its first nonscalar row
appears, exactly when a common scalar fails. Its entries depend on
the parameter. A fixed matrix works under all tangent changes through
N = 4868 and under both signs through N = 4861. After these cuts the
matrix and its transpose still transport.

## The two columns

Let $u=t^3$, $R=\mathbf F_3[[u]]$. In the quotient by cubes write
each series as $t v_1(u)+t^2 v_2(u)$. Use the [D4](../boundary4/README.md)
words `21111212211` and `021111212211`, in that order, with
$Y=A(w2)$, $X=A(w21)$ and $T=A(w212)$ in D4's response notation.
For the same 162 formal omissions $D=t^{1458}d(u)$, $\deg d<162$,
D4 proves
$$
 [\Delta X]_{N-1458}=[YD]_{N-1458},\qquad
 [\Delta T]_N=[-XYD]_N.
$$
Strip $t^{2673}$ from the input class and $t^{4131}$ from the output.
These are cube factors. The first observed degrees are 2674 and 4132.
For $d=1$ call the resulting vectors a and b, and assemble the two
word columns into matrices A and B. General d gives ad and bd.
The normalized tails have identical lengths
$$
 l_i=\lceil (N-4131-i)/3\rceil,\qquad i=1,2.
$$
Each row i is read modulo $u^{l_i}$. The first length equals the
second or exceeds it by one.

A matrix M over R acts by multiplication on the normalized vectors,
equivalently with shift $t^{1458}$ on the original classes. It preserves
the filtration by absolute degree after this shift exactly when
$M_{12}(0)=0$. Indeed the only term that can lower degree is that
constant sending $t^2$ to t. This condition also makes all truncations
well-defined, including when $l_1=l_2+1$.

## All choices

D4's leading data and direct replay give
$$
 A(0)=\begin{pmatrix}2&2\\1&2\end{pmatrix},\qquad
 B(0)=\begin{pmatrix}1&1\\2&1\end{pmatrix}=2A(0).
$$
The first determinant is 2, a unit. For a **single control**, choose
$h_i=M_{i2}$ freely modulo $u^{l_i}$ with $h_1(0)=0$. Then
$$
 M_{i1}=(b_i-h_i a_2)/a_1\pmod{u^{l_i}}.
$$
Here $a_1$ is a unit and the constraint on $h_1$ removes dependence
on any missing last coefficient of $a_2$. These are exactly
$3^{l_1+l_2-1}$ distinct maps on the tails. The invertible choices
have $h_2(0)\ne0$ since $M_{11}(0)=2$.

For **both controls**, lift the columns arbitrarily beyond their cuts.
The answer is
$$
 M=BA^{-1},\qquad M(0)=2I,
$$
with each row taken to its own length and all higher coefficients free.
This is filtered and invertible. Any other solution differs by a matrix
whose product with A vanishes to the two row precisions. Right
multiplication by the inverse preserves that vanishing. This proves
uniqueness and lift independence because every filtered solution is
insensitive to changes beyond the input cuts. The same argument gives
compatibility across cuts. If acting on the whole ambient quotients,
higher entries invisible on the tails may still change earlier inputs.
The classification concerns matrices with the specified shift. The
finite omission space need not itself be an R-module. The first column
for each word suffices because all its other tests are u-shifts.

Let s be the prefixed word's [repaired scalar](../boundary4/README.md)
after stripping the shift. The first difference is
$$
 M-sI=u^{245}\begin{pmatrix}2&1\\1&0\end{pmatrix}+O(u^{246}).
$$
Indeed at degrees 4867 and 4868 D4 gives the two residual columns
$(2,2)$ and $(0,2)$ relative to s. For the unprefixed column the
individual scalar differs by 1 at the relevant index and contributes
$(2,1)$ in addition to its residual $(0,1)$. Multiply the residual
matrix by $A(0)^{-1}$. The resulting first row acts at 4867 and the
second at 4868. The off-diagonal terms account for the scalar failures.
On each original correction image this map agrees with triangular
recovery by construction. It additionally extends to all normalized
tail inputs, including mixtures of the two controls.

## Transpose and changes of parameter

In [residue coordinates](../README.md#1-representing-readings) let
$\lambda_{i,r}$ read degree $4131+i+3r$ and interpret missing entries
as zero. The pullback at degree $2673+j+3k$ is
$$
 (M^*\lambda)_{j,k}
 =\sum_{i=1}^2\sum_{r=k}^{l_i-1}(M_{ij})_{r-k}\lambda_{i,r}.
$$
This is the coefficient of that input in the evaluated output.
The upper right constraint ensures that an absent input slot is
never used. Thus transpose uses reversed convolution, or ordinary
matrix transpose on reversed lists padded to a common length.

For a substitution $f=\epsilon t+O(t^2)$ write $\sigma(u)=f^3$.
Let G have columns the two residue vectors of f and $f^2$.
Its constant matrix is lower triangular with diagonal
$\epsilon,1$. For origin e equal to 2673 or 4131 the induced map is
$$
 L_e v=(f/t)^e G\sigma(v).
$$
This follows by substitution into $t^e(tv_1+t^2v_2)$, since both
the extra factor and substituted coefficients are cubes. The resulting
filtered maps are invertible. On transporting the two observations
by the same parameter change, uniqueness gives
$$
 M_f=L_{4131}M L_{2673}^{-1}
 =(f/t)^{1458}G\sigma(M)G^{-1},\qquad
 M_f^*=(L_{2673}^{-1})^* M^* L_{4131}^*.
$$
In particular a simultaneously transported output reading
$(L_{4131}^{-1})^*\lambda$ pulls back to the simultaneously
transported input reading $(L_{2673}^{-1})^*M^*\lambda$.
These are transformations of observed classes. Substitution need
not preserve the chosen 162-dimensional polynomial space of d.

### When the entries themselves are fixed

This additional cutoff calculation uses the replayed support of s
below index 245, namely $(0,2),(216,2),(240,2),(243,2),(244,1)$.
For $f=t+kt^2+\cdots$ write $v=f^3/u=1+ku+\cdots$.
A scalar term $s_j u^j$ acquires the factor $v^{486+j}$.
At indices 0,216,240 the exponents are respectively
$2\cdot243,26\cdot27,242\cdot3$.
The first possible changes all occur at 243. Each contributes k
there, so they cancel. None contributes at 244 or 245 by divisibility
of the shifts. Index 243 has exponent 729, and index 244 has
exponent 730, contributing k at 245. Conjugating the displayed
nonscalar matrix by $G(0)=\left(\begin{smallmatrix}1&0\\k&1\end{smallmatrix}\right)$
and adding this scalar change gives
$$
 [u^{245}](M_f-M)=\begin{pmatrix}0&0\\2k-k^2&2k\end{pmatrix}.
$$
Thus the first possible tangent change is the second row at 4868,
attained for $f=t+t^2$. For $f=-t$ the first three scalar exponents
are even and 729 is odd, so the first change occurs in the first
row at $4132+3\cdot243=4861$. Factoring any sign-reversing change
through this sign and a tangent change proves the asserted full-group
cutoff. By uniqueness no different common extension can restore fixed
entries beyond the respective cutoffs.

## Evidence and limits

From the repository root run

```sh
python3 research/chapter18/duality/matrix5/check.py | diff -u research/chapter18/duality/matrix5/expected.txt -
```

[Code](check.py) · [Expected output](expected.txt). Integer ghosts
through 3563 regenerate Y and X. The script compares 324 shifted
columns at maximum precision, tests truncation and transpose at all
649 cuts, and recomputes the matrix from directly substituted
monomials for $f=\pm t+t^2,\pm t+t^4$. It checks the dual identity
on three readings for each substitution. D4 supplies the arithmetic
window and interpretation of the formal differences. No assertion
about an omitted word, a larger V window, other histories or a Lean
proof is made here.
