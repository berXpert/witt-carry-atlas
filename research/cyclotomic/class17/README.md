# 13.10 · The class number at 17 by explicit units

Vela integration · `codex/vela-13-10` · base `a80cf82d8279d482973dc569573fae3e38f5813e`

**Independent research proof.** Let $L/K$ be the [13.9 point field](../five/README.md) at 17, with $K=\mathbf Q(i)$. Write $h,R$ for its class number and regulator. We obtain
$$
 v_{17}(h)=1,\qquad \mathrm{Sha}(E_{34}/\mathbf Q)[17^\infty]=0.
$$
The second assertion follows from C13.17. The multiplicity of the specified character in $\mathrm{Cl}(L)[17]$ is at most one, and the two rational generators already account for the two Selmer dimensions. Any nonzero element of 17-power order would yield an element of order 17. This route is independent of the [ordinary two-variable argument](../seventeen/README.md), GRH and BSD. It uses analytic class field theory and finite interval calculations. It is outside Lean.

## A ratio with controlled numerator

[units.gp](units.gp) reconstructs $L$ by the division polynomial, checks the maximal order, signature $(0,16)$, $|D_L|=2^{72}17^{23}$ and $w_L=4$. An exploratory general class group computation was stopped. We need only the 17-part.

To find units, search short combinations of integral basis vectors with small prime norm factors. For an automorphism $r$ over $K$ of order 16 use $s=r^8$. A kernel among valuations of $v/s(v)$ above $53,73,281,313,349$ supplies candidate products. The search also tries the first sixteen basis vectors. Its size filter is approximate. For every selected vector the code verifies **integrality and norm one exactly**, making completeness of this search irrelevant.

The prime $q=19381$ splits completely. At its 32 primes take $u\mapsto u^{(q-1)/17}$ in the residue field, expressed in the cyclic group of order 17. The resulting matrix on fifteen selected units has rank 15 over $\mathbf F_{17}$. These maps kill seventeenth powers and torsion. Dirichlet's unit theorem therefore gives finite index $I$ prime to 17 in the units modulo torsion. The absolute determinant $R'$ of $2\log|\sigma(u)|$ for fifteen of the sixteen complex pairs is $IR$.

[certify.py](certify.py) evaluates the exact rational power basis expressions returned by GP using [Arb complex root enclosures](https://python-flint.readthedocs.io/en/latest/acb_poly.html), 1200-bit working precision and root tolerance $2^{-1050}$. It takes one root of positive imaginary part per pair. It computes $hR$ separately at 480 bits as follows.

## The Gaussian characters

Choose the line on which $i$ acts by 4. Either line gives an isomorphic abstract point field by conjugation. On ideals $(a)$ prime to 34 choose the associate $b\equiv1\bmod(1+i)^3$. This is unique since the four units give the four invertible residues. The character cutting out $L/K$ is
$$
 \chi((a))=(136/N(a))\, b\bmod(4-i)
 \quad\text{in }\mathbf F_{17}^{\times}.
$$
The first factor is Kronecker. Identify 3 in the residue group with $\exp(2\pi i/16)$.

Here is a check of the CM normalization. On $E_1:y^2=x^3-x$, all of $E_1[(1+i)^3]$ is rational over $K$. Besides the four 2-torsion points, take $x=i,y=\pm(1-i)$ and their $i$-translates. They double to $(0,0)$, killed by $1+i$. At any prime away from 34 the residue Frobenius commutes with $i$, hence belongs to $\mathbf Z[i]$ by the endomorphism algebra classification (even in the quaternion case the centralizer is $\mathbf Q(i)$). It has norm the residue cardinality and vanishing differential. Since $i$ acts on the invariant differential by $i$, Frobenius lies in the prime being reduced modulo and thus generates it. Its action on the eight points forces the primary associate. Now twist by 34, whose discriminant is 136. This proves the ideal formula by multiplicativity. Inverting the Artin convention permutes the factors below.

For $1\le j\le15$ use the following primitive moduli for $\chi^j$.

| $j$ | $f$ | $m$ with $m/f\in\mathbf Z[i]$ |
|---|---|---:|
| odd | $68$ | 68 |
| $2\bmod4$ | $2(4-i)$ | 34 |
| $0\bmod4$ | $4-i$ | 17 |

Indeed the exponents on the two residues above 17 are $9j,8j$ modulo 16 by the norm twist. At 2 the primary correction depends modulo $(1+i)^3$. For odd $j$ the additional $(8/N(a))$ depends modulo 4, and is nontrivial on $1+(1+i)^3=-1+2i$ of norm 5. For $j=2\bmod4$ the correction squared distinguishes a real odd from an imaginary odd component modulo 2. Fourth powers kill it. This also explains how to evaluate at residues divisible by a prime omitted from the modulus. The product of the fifteen modulus norms is $2^{40}17^{23}$, consistent with the relative discriminant.

## Computing the derivatives at zero

By abelian factorization $\zeta_L=\zeta_K\prod_{j=1}^{15}L(s,\chi^j)$ with the primitive factors just described. The [analytic class number formula](https://www.rnta.eu/SA2018/lecture3.pdf#page=2) and functional equation give $|\zeta_L^*(0)|=hR/4$ and $\zeta_K(0)=-1/4$. Each nontrivial factor has a zero at zero by its complex gamma factor. Consequently
$$
 hR=\prod_{j=1}^{15}|L'(0,\chi^j)|.
$$
We include the derivative normalization since a lost factor in the regulator or the sum over generators would change the recovered ratio.

Let $Z(z,s)=\sum_{w\in\mathbf Z[i]}|w+z|^{-2s}$ for $z=x+iy$ off the lattice, coordinates taken modulo one. Summing principal generators gives
$$
 L(s,\chi^j)=\frac{N(f)^{-s}}4
 \sum_{a\bmod f}^{*}\chi^j((a)) Z(a/f,s).
$$
The script enumerates $z=(x_0+iy_0)/m$ on the grid modulo one with $fz$ integral. This enumerates residues exactly once. Reflecting either coordinate and swapping them preserve $Z$ and allow $0<y\le1/2$.

For clarity, apply Mellin integration and Poisson summation along each horizontal row. The zero frequency is
$$
 \frac{\sqrt\pi\,\Gamma(s-1/2)}{\Gamma(s)}
 \big(\zeta(2s-1,y)+\zeta(2s-1,1-y)\big).
$$
It vanishes at zero with derivative $2\pi B_2(y)$ by the [Hurwitz special value](https://dlmf.nist.gov/25.11.E14), $B_2(y)=y^2-y+1/6$. For row $n$ and frequency $k\ne0$ the term is
$$
 \frac{\sqrt\pi e^{2\pi ikx}}{\Gamma(s)}
 \int_0^\infty t^{s-3/2}e^{-(n+y)^2 t-\pi^2 k^2/t}\,dt .
$$
The integral at zero is $e^{-2\pi |k(n+y)|}/(\sqrt\pi |k|)$ by the Gaussian integral. Exponential decay permits termwise differentiation near zero (reserve half of each exponent for a summable bound). Pairing opposite frequencies and summing the logarithmic series gives $Z(z,0)=0$ and
$$
 Z'(z,0)=-2\left[-\pi B_2(y)+
 \sum_{n\ge0}\sum_{v=y,1-y}\log|1-e^{-2\pi(n+v)}e^{2\pi ix}|\right].
$$
The inner sum counts both rows even at $y=1/2$. The bracket is `siegel` in the script. For $q_0=e^{-2\pi}$ the absolute tail starting at $n=50$ is bounded by $2q_0^{50}/(1-q_0)^2<10^{-120}$, added as a ball. Evaluate $j=1,\ldots,8$ and pair conjugates, counting $j=8$ once.

## Exact separation

Minkowski gives an integral ideal of norm at most $M=(4/\pi)^{16}(32!/32^{32})\sqrt{|D_L|}$ in each class. Thus $h\le M^2\zeta_L(2)\le M^2\zeta(2)^{32}<10^{39}$, checked with $\pi>3,\ \zeta(2)<2$. The [replay](replay.txt) computes $R'\approx5058310559838.122$ and $hR\approx1343613742457.001$. The test on the unrounded balls is
$$
 10^{39}\left|17\frac{R'}{hR}-64\right|<1.
$$
Hence the integer $17I-64h$ has absolute value below one. This proves $I/h=64/17$. As $17\nmid I$ we get $v_{17}(h)=1$. The other factors of $h$ remain undetermined.

Run from the repository root using PARI/GP 2.19.1 and Python with `python-flint==0.9.0`. The search uses the basis and kernel choices of this PARI version.

```sh
python3 -B research/cyclotomic/class17/certify.py "$(command -v gp)"
```
