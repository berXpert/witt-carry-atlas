# The silver step, rational suffixes and the Frobenius operator

[Roadmap](../ROADMAP.md) · [Proof for legal suffixes](projective-blocks.md) · [Runnable checks](operator_bridge.py) · [Computed words](operator-results.txt)

**Research conclusions.** There are two exact connections. First, the silver transformation and the rational blocks act on pairs of exponents, where adding two is represented by $S=(1+F)^2$. Second, two actual legal suffixes reproduce **any** invertible projective action to any fixed ternary precision. The second fact does not depend on our choice of encoding or on the centered-word conjectures.

The operator argument is algebraic for any positive-order starting series. Interpreting its orbit as the limit of the centered Witt words uses the [two-rate research proof](../frobenius/two-rates.md). The new deductions have not been formalized.

## 1. Separate the transformations

Use the order column $(e,d)^t$ so $r=e/d$. This reverses the coordinate order of the [original silver note](../../exploration/silver-ratio.md). Put

$$
T=\begin{pmatrix}1&2\\0&1\end{pmatrix},\quad
J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
M=TJ=\begin{pmatrix}2&1\\1&0\end{pmatrix}.
$$

The silver map is $M(r)=2+1/r$, with positive fixed point $1+\sqrt2$. It is the proposed first-zero update at descending words when the auxiliary bound holds. The verified example 1022 takes $(e,d)=(12,13)$ to $(37,12)$. Applying the same matrix to every subsequent zero is invalid because the order comparison changes.

In contrast $T(r)=r+2$ does occur repeatedly on specific genuine families. For example, [the verified even family](../../lean/WittCarryAtlas/Ratios/Tails.lean) gives

$$
r(12011\,0^j)=2j\quad(j\ge2).
$$

The rational blocks have their own admissibility conditions. Even at the level of unrestricted fractional linear maps the silver step can be built from them. Using the [affine formulas](../../lean/WittCarryAtlas/Ratios/FixedRatios.lean) and the reciprocal rule,

$$
G_2\circ F_2^{-1}(r)=\frac3r,\qquad
E_1\circ F_4^{-1}\circ E_2(r)=2+\frac r3.
$$

Their composition in that order gives $M$. Here inverses are algebraic. They are not instructions to remove digits from an arbitrary word. In fact no nonempty positive string of the four central blocks can equal $M$ throughout the admissible interval. Its output lies below two, whereas $M(r)>2$ there.

## 2. How an order pair acts on functions

Let $F(P)=P^3$ on positive-order series in characteristic three. Algebra of operators uses addition and composition. Define $C=1+F$ and

$$
\Gamma(z)=C^z,\quad z\in\mathbb Z_3,\qquad S=C^2=1-F+F^2.
$$

For $z=\sum z_i3^i$ with digits $z_i\in\{0,1,2\}$ the precise definition is

$$
\Gamma(z)=\prod_{i\ge0}(1+F^{3^i})^{z_i}.
$$

Each bounded operator degree uses finitely many factors. On a series of positive order, each bounded series degree also uses finitely many operator terms. The rule $C^{3^i}=1+F^{3^i}$ proves the composition law $\Gamma(z)\Gamma(w)=\Gamma(z+w)$ by integer approximation. The first nonzero digit of a difference survives, so the encoding is injective.

In this representation **composition by $S$ is addition of two**. If $L=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ is an integer matrix and $(U,V)=(\Gamma(u),\Gamma(v))$, define

$$
L\cdot(U,V)=(U^a V^b,\ U^c V^d).
$$

These products and powers are compositions of commuting invertible operators. The result is exactly $(\Gamma(au+bv),\Gamma(cu+dv))$. This is a faithful action of the integer matrix monoid by endomorphisms of the pair space. The same formula extends to 3-adic entries on this subgroup by continuity. In particular,

$$
T\cdot(U,V)=(UV^2,V),\qquad M\cdot(U,V)=(U^2 V,U).
$$

On the denominator-one chart $V=C$, the first formula composes $U$ with $S$. The second swaps the two entries before applying the shear. The rational matrices act on this same pair space. Passing to projective coordinates requires separately dividing out common factors and choosing a chart. Reading $\Gamma(e)$ alone would retain the unreduced scale.

### What is intrinsic to the centered words?

Take the order-one series $W$ from the [profile derivation](../frobenius/profiles.md), and let $\Phi(z)=S^z W$. For an integral 3-adic slope $r$, the observable

$$
\Psi(r)=\Gamma(r)W=\Phi(r/2)
$$

satisfies $\Psi(r+2)=S\Psi(r)$. This is an explicit choice of observable. For any order-one series $W$ the same operator identity holds. The specific content of the centered calculation is the identification of a particular $W$ and the growing agreement window. In the notation of that calculation, for $j\ge2$,

$$
o\big(P_j-\Psi(r(12011\,0^j))\big)\ge2\cdot3^{2j-1}.
$$

This follows by matching the parameter $j$. It does not equate the raw Witt polynomials of the even family and the centered family.

## 3. A connection using only forward digits

Use A and B for the two suffixes $G_4 F_2 F_5$ and $G_6 F_2 F_5$ in append order. They are legal on every admissible input. The [group proof](projective-blocks.md) shows that at each modulus $3^n$ a finite string of A and B acts as any prescribed element of $\mathrm{PGL}_2(\mathbb Z/3^n\mathbb Z)$.

| Desired action | Modulo 3 | Modulo 9 | Modulo 27 |
|---|---|---|---|
| $M(r)=2+1/r$ | AAABA | AABAB | AABBBAAABABBA |
| $T(r)=r+2$ | BAAA | ABBABBBAAA | BAAAABBBBAAA |

One word works for all admissible input slopes at the specified precision. For example the five-label string AABAB has matrix $\left(\begin{smallmatrix}1&5\\5&0\end{smallmatrix}\right)$ modulo nine after unit normalization. Multiplying the silver matrix by five gives the same matrix modulo nine. The output for seed 121 has ternary projective value $5/2\equiv7\bmod9$, while its real value remains between $4/3$ and two.

Here is a coefficient prediction. If $r$ is integral at three and a suffix realizes $T$ modulo $3^n$, its output $r'$ is also integral at three. Then

$$
o\big(\Psi(r')-S\Psi(r)\big)\ge3^{3^n}.
$$

Indeed $r'-(r+2)$ is divisible by $3^n$ and $\Gamma(3^n)=1+F^{3^n}$. In particular the four-label suffix BAAA matches the encoded action below degree 27. The ten-label suffix ABBABBBAAA matches below degree 19,683. These cutoffs refer to the encoded functions. They do not specify agreement of the output words' original responses.

## 4. A second connection through cycles

There is also a dynamical equivalence which does not use $r/2$. For $X=M,A$ or $B$ the [cycle theorem](projective-blocks.md#3-a-single-suffix-cycles-through-all-slopes) gives one cycle of length $4\cdot3^{n-1}$ on the projective line at every level $n$. Fix one of the four mod-three classes and a base point $v$ therein.

At level $n$, $X^4$ visits its entire class in $3^{n-1}$ steps. Every point in that class therefore has a unique step index modulo $3^{n-1}$ measured from $v$. These indices agree under reduction, so in the inverse limit they define a coordinate $z\in\mathbb Z_3$. Conversely every such index defines one compatible point. The map between a class and $\mathbb Z_3$ is a homeomorphism since each finite-level test requires only finitely many digits. In this coordinate,

$$
X^4:\ z\longmapsto z+1,\qquad \Phi(z+1)=S\Phi(z).
$$

Thus **four steps of a legal suffix, four formal silver steps and one profile step are conjugate** on the chosen class and the profile orbit closure. The choice of base point fixes the origin of the index. For two different indices $a,b$ the projective points agree through level $1+v_3(a-b)$, while their profile difference begins at degree $3^{3^{v_3(a-b)}}$. This uses the separation formula from the profile note. The conjugacy is topological. The trace invariant rules out matrix conjugacy of A and M.

## 5. What the evidence distinguishes

The ternary periods alone do not characterize $S$. For example $1-F$ has the same leading displacement, and taking $3^m$ iterations gives $1-F^{3^m}$. It yields the same separation degrees on any order-one starting series. Yet it is not $S^z$ for any $z\in\mathbb Z_3$. Matching the coefficient of $F$ would force $z\equiv1\bmod3$, making the coefficient of $F^2$ equal to one instead of zero. Distinguishing operators requires signed higher coefficients.

The remaining intrinsic question is whether the genuine centered response of a different word family realizes this same operator after a normalization derived from its own coefficients. The group and exponent constructions explain how to transport order data, but that question requires new polynomial comparisons.
