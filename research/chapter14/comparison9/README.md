# Cycle 9, task 2 · Which second primes give a nonzero corrected entry?

Vela · `codex/vela-14-roots9` · reviewed base `7372effe6c87ccaac31746e43c591b24042dd3a3`

**C14.111.** Fix $(b,s\bmod b)=(61,35)$ in [C14.106](../rank8/README.md). The primes $c$ admitting at least one B root with nonzero corrected residue have natural density $2/9$ among all primes. Requiring also $c\equiv5\bmod9$ gives density $1/18$. This second choice is compatible with **exact full weight $3^k+5$** on six-prime supports. The simultaneous primality of two remaining polynomial values is a separate condition.

## From roots to torsion labels

Put $E:y^2=x^3-x$, $V=E[3]$, $K=\mathbf Q(V)$ and $G=\operatorname{Gal}(K/\mathbf Q)$. For
$$
B(r)=243r^8-648r^6+54r^4-1=0
$$
the following formulas identify the eight roots equivariantly with the eight nonzero vectors $U$ of $V$:
$$
 a=-243r^7/2+1377r^5/4-81r^3+9r/4,\qquad
 U=\left(\frac{(1-3r^2)^2}{12r^2},\frac a3\right),\qquad
 r=-a^7/7776+a^3/72-a/6 .
$$
The [GP check](check.gp) verifies the curve, tripling and inverse identities in $\mathbf Q[r]/B$, with discriminant of $B$ equal to $-2^{44}3^{35}$. The formulas persist away from 2 and 3. For $J(x,y)=(-x,iy)$ the Tate line in [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) is **$C_r=\langle JU\rangle$**, because its abscissa has the opposite sign. Changing $i$ to $-i$ preserves this line.

The group has order 16. Indeed, over $\mathbf Q(i)$ the action commutes with $J$, hence lies in $\mathbf F_9^\times$, giving the upper bound 16. Irreducibility of $B$ gives an orbit of size eight. Complex conjugation fixes a nonzero vector since it is an involution with determinant $-1$ by the Weil pairing. Thus a vector stabilizer has order at least two. Equality follows and each nonidentity stabilizer element is a reflection (eigenvalues $1,-1$). There are four such elements since each fixes two nonzero vectors and every nonzero vector has just one nonidentity stabilizer element.

## Frobenius criterion and density

Write the [corrected column](../rank8/README.md#hypotheses-and-criterion) additively as $\beta=\alpha_{61}-u\alpha_{11}-v\alpha_{23}$, using precisely the two coefficients that kill the fixed rows. Use any cocycle representative. The map
$$
 \sigma\longmapsto(\beta(\sigma),\sigma|_V)
$$
has image **all of $V\rtimes G$**. On the kernel of the action on $V$ its translation image is a $G$-submodule. This contains a nonzero vector because inertia at 61 acts trivially on the good-reduction module $V$ while $\alpha_{61}$ has nonzero tame value and the two earlier classes are unramified there. Transitivity gives the entire translation module. The projection onto $G$ is already surjective.

Take $c$ outside $2,3,11,23,61$ and arithmetic Frobenius $(w,g)$ in the resulting finite extension. A root modulo $c$ corresponds to a nonzero $U$ fixed by $g$. On $V/C_r$ the action of $g$ is trivial since $U$ spans a complement. Thus $(g-1)V\subseteq C_r$. The unramified class evaluated on Frobenius projects to $w\bmod C_r$, independent of the cocycle representative. By the [Tate-label evaluation](../../signed/retention/README.md#computing-a-minor) the corrected entry is nonzero exactly when
$$
 w\notin\langle JU\rangle.
$$
Changing the Frobenius representative transports the roots and their lines together, with translation ambiguity in $(g-1)V$. Existence of a successful root is therefore conjugacy invariant.

| Linear action | Roots | Successful roots |
|---|---:|---|
| Identity | 8 | Zero if $w=0$. Otherwise exactly six because exactly one of the four Tate lines contains $w$. |
| Reflection | 2 | Both if $w$ is outside the common Tate line, neither otherwise. The line is the negative eigenspace since $g$ conjugates $J$ to $-J$. |
| Other | 0 | None |

For each $g$ there are nine translations. [Chebotarev's density theorem](https://encyclopediaofmath.org/wiki/Chebotarev_density_theorem) gives $(8+4\cdot6)/(16\cdot9)=2/9$ for success at some root. This counts **primes**, without weighting them by the number of roots.

The intersection with $\mathbf Q(\zeta_9)$ is exactly $\mathbf Q(\zeta_3)$. Every abelian quotient kills the translations since $-I$ acts by negation ($J^2=-I$ belongs to the order-eight subgroup commuting with $J$). The remaining quotient has 2-power order, and the determinant already supplies the quadratic subfield. Hence among the successful reflection cases the three lifts of $-1\bmod3$ to units modulo nine occur equally often. The subclass $c\equiv5\bmod9$ has density $(4\cdot6)/(16\cdot9\cdot3)=1/18$.

## The exact-weight progression

For such a prime $c$ choose a successful root $r$. Keep the [exact refinement of C14.107](../comparison8/README.md#a-prescribed-weight-on-the-quotient), with $L=3^{k+1}$, $n^8\equiv L-11\bmod3L$, $6\mid m$ and $2\cdot3^{\lceil(k+1)/2\rceil}\mid m$. Choose $n$ also prime to $61c$ by adding multiples of $3L$. Impose $s=m/n$ congruent to $4,5,35,r$ at $11,23,61,c$ respectively. This multiplies the old progression step by $61c$. Put
$$
p=A_h/11,\qquad d=B_h/(23\cdot61c).
$$
Then $v_3(p-1)=k+1$, and $61cd\equiv4\bmod9$ gives $d\equiv5\bmod9$. When $p,d$ are prime and the six primes distinct, only $p$ contributes more than one. Hence $H=3^k+5$. The corrected entry makes the four-prime minor invertible, forcing exact rank two and 3-Selmer dimension two by C14.106. The [level-32 transfer](../comparison8/README.md#rank-and-transfer-audit) gives both analytic degrees equal to $H$.

For each fixed $k,c,r$ the residual pair is admissible. Both degree-eight polynomials remain irreducible over $\mathbf Q$ by affine substitution and have positive leading coefficients. At each fixed divisor prime the corresponding root is simple, the other octic is a unit by the [resultant](../../signed/hessepair/README.md#the-two-sections), and the step contains the prime exactly once. Hence division leaves a nonconstant linear polynomial modulo that prime, excluding only one progression class. At 2 and 3 both values are units. Every other prime allows $m=0$ if $n$ is a unit, or $m=1$ otherwise. Coprimality of $m,n$ follows at simultaneous prime values as any common prime would contribute an eighth power. [Hypothesis H](https://t5k.org/glossary/page.php?sort=HypothesisH) would suffice after discarding finitely many collisions. The prime density proved above does not give simultaneous prime values even for one prescribed $k$. C14.70 remains open.

## Finite checks

Run `/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison9/check.gp` from the root with PARI/GP 2.19.1, substituting the local executable as needed. This imports the [retention descent](../../signed/retention/retention.gp) and runs its checks. No saved Fourier data or direct signed rows are used.

Among all 651 primes $67\le c\le5000$, the counts by (roots, successful roots) were $(0,0):449$, $(2,0):51$, $(2,2):112$, $(8,0):5$, $(8,6):34$. Of the 146 successful primes, 39 were 5 modulo 9. Across the individual roots, using the raw entry gave 132 false positives and 156 false negatives.

At $(c,r)=(311,57)$ the raw entry vanishes but the corrected entry is nonzero. For each $k$ below take the least positive lift $n\equiv1\bmod3$ in the exact refinement and increment by $3L$ until coprime to $2\cdot11\cdot23\cdot61\cdot311$. Start with the least CRT solution $m\ge6n$. The search budget was $0\le j\le50000$, stopping at the first hit. The replay scans through that index inclusive, skips nonprimitive inputs, screens with `ispseudoprime` and proves both primes with `isprime`. It constructs the full matrix and checks rank four, the retained determinant and the raw zero each time.

| $k$ | First $j$ | $m$ | $n$ | Passed $p$ screen | Full weight |
|---:|---:|---:|---:|---:|---:|
| 1 | 370 | 10671148122 | 13 | 16 | 8 |
| 30 | 2503 | 1042968397688347230 | 1380407025589969 | 41 | 205891132094654 |
| 60 | 8679 | 443271760709595982297099916166 | 73870049240616668865469359619 | 121 | 42391158275216203514294433206 |

The finite comparisons share the descent primitives of C14.71. They test the corrected criterion and factorization on these inputs, without independent external validation or a Lean proof.
