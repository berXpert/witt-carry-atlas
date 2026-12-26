# The opposite sign and the first possible descent coefficient

Base `58305b2bbe3a7b4c47c7f0ea7ef418df39657de3`. This formalizes
the coefficient argument in the [forward rule](../guard/descent.md)
using Lean 4.30 and Std.

[Series.lean](../../../lean/WittCarryAtlas/Descent16/Series.lean)
models ternary series as functions from natural numbers to `Fin 3`.
Products use the Cauchy sum. The theorem `Head.mul` proves the
leading coefficient rule directly from the sum. A head at degree
$d$ records vanishing below $d$ and permits a zero coefficient at
$d$, so it can describe a cancellation without assuming its depth.

[Forward.lean](../../../lean/WittCarryAtlas/Descent16/Forward.lean)
takes series $a,f$ of orders $m,2m$ with $m>0$. Write
$\beta=[t^{2m}]f$. For the signed child expression $f-ba^2$,
`delayed` proves strict delay beyond $2m$ exactly at $b=\beta$.

Put $x=a+f$. The inputs in `Window` require that $x^3-j$ agrees
with $afx$ through degree $4m$ and $u$ agrees with $f^3$ through
degree $6m$. Under those assumptions `leading` proves that

$$
u+x^2(x^3-j)-bj^2
$$

vanishes below $6m$ and has coefficient $-\beta-b$ there.
The theorem `unique_sign` assumes the two first responses agree
with this expression through $6m$, that their orders are finite,
and that both second orders equal $6m$. It proves strict descent
for $-\beta$ and equal orders for $\beta$.

The interpretation for a Witt stem uses $a=A(s)$, $f=B(s)$ and
$(x,j,u)=(A,B,C)(s0)$. Deriving these series hypotheses from the
actual Witt identities and ghost windows remains separate. The
proof does not establish that every descent has this suffix.
