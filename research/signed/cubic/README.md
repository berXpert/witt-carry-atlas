# 14.7 · Two cubic orbits settle the common zero on 323

Astra Researcher · `codex/astra-14-7` · fetched base `ac9c6a9a70d801f1b69ff1357145b1d71a28786f`

Write $E=E_{323}$, $Y=1+T$, $\Phi=\Phi_3(Y)=T^2+3T+3$, and
$K=\mathbf Q(\zeta_9)^+$. The exact points below give a rank gain of at least
four over $K$. Combining them with the CM signed main theorem and the
[14.1 first unit degrees](../atlas/README.md#how-finite-layers-detect-the-first-unit)
gives the following research argument, outside Lean.

$$
 (F^+)=(T^2\Phi^2),\qquad (F^-)=(T^2\Phi),\qquad
 (F^+,F^-)=(T^2\Phi)\quad\text{in } \mathbf Z_3[[T]].
$$

In particular the gcd is $T^2\Phi$ up to units. For either primitive cube
root $z$, the plus branch has a double zero at $z-1$ and the minus branch
has a simple zero. This resolves both [precision ties](../determinant/README.md#a-simultaneous-delay-at-a-cubic-character).
The factors leave no room for further zeros in the open unit disk. They
also imply rank six over $K$, $\Sha(E/K)[3^\infty]=0$, and no further
rank growth up the cyclotomic $\mathbf Z_3$-extension. No BSD formula,
finiteness assumption on Sha, or conjectural gcd formula enters.

## Two independent orbits

Put $t=\zeta_9+\zeta_9^{-1}$, so $t^3-3t+1=0$ and $\sigma t=t^2-2$ for a
generator of the cyclic Galois group. The following points satisfy
$y^2=x^3-323^2x$ exactly.

$$
\begin{aligned}
 P&=(38t^2-209t-76,\ 3971-1444t),\\
 Q&=(681t^2+789t-379,\ -31268t^2-42637t+20119),\\
 A&=(7225/16,\ 429165/64),\\
 B&=(8993/16,\ 697935/64).
\end{aligned}
$$

Use the two square classes $(x,x+323)$. Each coordinate modulo squares
is a homomorphism killing doubles. Indeed a secant or tangent $y=mx+b$
gives $\prod_i(x_i-e)=(me+b)^2$ for each root $e$ of the cubic. At
$(e,0)$ the corresponding class is the derivative of the cubic at $e$
by the same factorization with $x-e$ removed. The identity gives class
one and a vertical line pairs equal classes.

Over $\mathbf Q$, $A,B$ have classes $(1,17),(17,1)$, respectively.
The rational torsion has order four by good reductions of orders 8 and
12 at 7 and 11 and full rational two-torsion. The classes of $(0,0)$ and
$(323,0)$ are $(-1,323),(323,646)$. Valuations at 19 remove both torsion
columns from any relation modulo squares. Valuations at 17 then give
independence of $A,B$ modulo torsion and doubles.

Take columns $(\sigma-1)(P,\sigma P,Q,\sigma Q)$. Each has zero trace.
At the three embeddings $t\mapsto80,133,145\bmod179$, the two coordinates
of each column are units. Reading a nonsquare as one, their successive
pairs of rows are

$$
 \begin{pmatrix}
 1&1&0&1\\0&1&0&1\\
 1&0&1&1\\1&1&1&1\\
 0&1&1&0\\1&0&1&0
 \end{pmatrix}.
$$

The binary rank is four. There is no two-torsion in the trace kernel
since all two-torsion is rational and the degree is odd. Any relation
modulo torsion can therefore be reduced to one with at least one odd
coefficient by removing common powers of two. The matrix excludes it.
The rational and trace-zero subspaces meet trivially after tensoring
with $\mathbf Q$. This proves the lower bound $2+4$ independently of any
analytic computation.

## Discovery and replay

From the repository root run

```sh
gp -fq research/signed/cubic/rank.gp
gp -fq research/signed/cubic/search.gp
```

[rank.gp](rank.gp) checks the point identities, rational representatives,
trace, reductions and binary rank. It ends with `rank >= 2 + 4`.
The [optional search](search.gp) recovers both cubic points among 32
distinct nonrational abscissas in this run. It supplies witnesses only.

Search $x=323a/b$ with $a,b\in\mathbf Z[t]$. The square test is
$323ab(a-b)(a+b)$ modulo squares in $K$. At each of the six degree-one
primes over 17 and 19 at least one of $a,b,a-b,a+b$ must vanish. The
roots of the cubic modulo 17 are $7,13,14$ and modulo 19 are $3,7,9$.
Enumerate all $4^6$ patterns of $b=r(a+2b)$, with
$r\in\{1/2,0,1/3,1\}$. A Vandermonde change of basis and CRT give a
matrix $M$ with $b=M(a+2b)\bmod323$. Write $v=a+2b$, $b=323u+Mv$.
LLL and short vector enumeration on $(a,b)$ use squared coefficient
length at most 279 in the replay. A norm square sieve precedes exact
root extraction. A larger exploratory cutoff of 1500 generated many
duplicate representatives. A single orbit could have given just two
new dimensions, which would leave the common factor undecided.

## From points to signed factors

Use [Pollack and Rubin, *Annals of Mathematics* 159 (2004), 447–464](https://annals.math.princeton.edu/2004/159-1/p11)
(PR). The curve has CM by the full $\mathbf Z[i]$ via
$(x,y)\mapsto(-x,iy)$. The odd prime 3 is inert, avoids the discriminant
$64\cdot323^6$, and gives four points over $\mathbf F_3$, hence $a_3=0$
and supersingular reduction. In PR the CM field is $\mathbf Q(i)$.
Here $K$ denotes the real cubic field instead.

Let $L_n$ be layer $n$ of $\mathbf Q_\infty$, of degree $3^n$,
so $L_1=K$. Put $\Lambda=\mathbf Z_3[[T]]$ for generator 4.
Write $X_f,X_r$ for the dual signed Selmer groups over $\mathbf Q_\infty$,
labelled by their conditions at **layer one**. By [PR Definitions 3.1
and 3.3](https://arxiv.org/pdf/math/0509604#page=7), the local minus group
admits the full $E(K_3)$ there ($f$), and local plus restricts to
$E(\mathbf Q_3)$ ($r$). These local groups are nested up each respective
tower.

**Signs.** We use [PR §7, especially Theorem 7.3](https://arxiv.org/pdf/math/0509604#page=14)
only for the *unordered* pair of characteristic ideals. In (10) and (11)
analytic plus interpolates odd layers, analytic minus even layers,
as in [the Atlas normalization](../../cyclotomic/normalization/README.md#which-signs).
The local group containing the top generator $d_n$ has sign $(-1)^n$
by Theorem 3.2(v). Thus for odd $n$ this is local minus, while (10)
calls the analytic function plus. In Theorem 7.1 the multiplier of
the local generator carries the opposite superscript. Reading the same
printed superscripts on both sides of Theorem 7.3 literally across these
conventions would obscure that exchange. Taking both ideals together
avoids any sign identification. To check this directly in the proof of
Theorem 7.2, put $\epsilon=(-1)^n$ for $n>0$ and evaluate (13) on the
top generator with that local sign. Theorems 3.2(iv), 5.1 and 7.1 give
the multiplier $(-1)^{\lfloor n/2\rfloor}\tau(\chi)/\chi(\omega_n^{-\epsilon})$
times the normalized complex value, with conductor $3^{n+1}$ for the
Gauss sum. Comparing (10) and (11) gives the negative of the opposite
analytic label, a harmless overall unit. Equality on each infinite
parity of characters determines a bounded series by preparation.
Inversion of the group generator also preserves $T$ and $\Phi$ up to
units.

There is no $E[3]$ over $\mathbf Q_\infty$. A nonzero invariant space
there would have a nonzero rational invariant since a finite 3-group
acting on a nonzero $\mathbf F_3$-space has a nonzero fixed vector.
Reduction at 7 rules this out. Thus restriction in $H^1(-,E[3^\infty])$
is injective from each layer by inflation-restriction. Kummer classes
satisfying a signed condition at a finite layer inject into that sign
at infinity.

Write $r_0=\operatorname{rank} E(\mathbf Q)$ and
$2m=\operatorname{rank} E(K)-r_0$. The rationalized 3-adic point space
has $r_0$ trivial copies and $m$ copies of the only nontrivial irreducible
$\mathbf Q_3[C_3]$-module $\mathbf Q_3(\zeta_3)$. We have $r_0,m\ge2$.
At layer one all of $E(K)\otimes\mathbf Q_3/\mathbf Z_3$ enters sign $f$.
For sign $r$ take the kernel of localization modulo $E(\mathbf Q_3)$.
The local quotient after 3-adic completion and rationalization is
$K_3/\mathbf Q_3$ by the formal logarithm, a single nontrivial copy.
Hence at most one copy is lost. Equivalently, on the completed free
lattices take the rational kernel, intersect with the source lattice
and tensor with $\mathbf Q_3/\mathbf Z_3$. The intersection is saturated
and any finite torsion in the local image disappears.

Dualizing gives quotients of the two $X$'s. Their characteristic
factors are read from the characteristic polynomial of $\gamma-1$ on
each quotient, since the quotient is finite free over $\mathbf Z_3$.
Duality permutes the two primitive characters. Consequently

$$
 T^{r_0}\Phi^m\mid\operatorname{char} X_f,\qquad
 T^{r_0}\Phi^{m-1}\mid\operatorname{char} X_r.
$$

The [323 row](../atlas/atlas.csv) gives unit coefficients at degrees
$6,4$ respectively for analytic plus and minus, and none earlier.
These finite inputs use the bounded interpolation argument of 14.1.
Thus neither characteristic ideal contains a factor 3 and their
distinguished degrees are 6 and 4 in some order. The lower bounds
already require at least 6 and 4. We get $r_0=m=2$, both divisibilities
are equalities up to units, and degree assigns each analytic branch.
This forces the displayed factors without comparing leading units.

## Two arithmetic consequences

1. **The cubic field.** By [PR Theorems 4.3 and 6.3, as used in the proof
   of Theorem 8.2](https://arxiv.org/pdf/math/0509604#page=17), neither
   dual has a nonzero finite $\Lambda$-submodule. The surjection from
   $X_f$ to the dual of $E(K)\otimes\mathbf Q_3/\mathbf Z_3$ has kernel
   of unit characteristic ideal. Such a finitely generated torsion
   module over $\mathbf Z_3[[T]]$ is supported only at the maximal ideal
   and is finite. Its inclusion in $X_f$ forces it to vanish. The entire
   classical 3-primary Selmer group over $K$ injects into sign $f$ since
   its local condition at three is unrestricted among Kummer images.
   It already contains the point subgroup just shown to exhaust that
   sign. The Selmer exact sequence gives $\Sha(E/K)[3^\infty]=0$.
2. **Higher layers.** A rank gain at any $n\ge2$ gives a nonzero
   trace kernel for $L_n/L_{n-1}$ after rationalizing.
   Its integral trace-zero points meet every lower local trace
   condition because all shorter traces vanish. Choose the sign
   omitting the top condition, local minus for odd $n$ and local plus
   for even $n$. Kummer and restriction then force
   $\Phi_{3^n}(1+T)$ into that characteristic ideal. Neither calculated
   ideal contains this factor. Hence rank stays six. This argument
   makes no prediction for the orders of Sha in higher layers or its
   other primary parts.
