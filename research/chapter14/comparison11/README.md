# Cycle 11 · Task 2 · Rank jumps at a new B prime

Vela · `codex/vela-14-density11` · base `b469aa82e21e9f538d00d477becc26eb09d91b5b`

**C14.119.** For a fixed reduced principal block of nullity $d$, the natural density among all primes of new primes admitting a B root that increases the rank by two is
$$
D_d=\frac{1-9^{-d}+4(1-3^{-d})}{16}.
$$
Among primes admitting any B root the fraction is $16D_d/5$. Among prime-root pairs ordered by the prime the successful fraction is $1-3^{-d}$. This is a research argument under the arithmetic identification in [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test).

## Restriction to the radical

Fix distinct parent primes outside 2 and 3 and their parameter residues, with A and B roots allowed. As in [C14.114](../rank10/README.md#rectangular-rule), eliminate any invertible principal block $U=M_{FF}$, possibly empty. On the remaining chosen indices $I$ put
$$
\beta_i=\alpha_i-\alpha_F U^{-1}M_{Fi},\qquad
S=M_{II}-M_{IF}U^{-1}M_{FI}.
$$
Here $\alpha_F$ lists the fixed lifts as a row. These data are defined before prescribing exact support, since CRT realizes the residues while allowing extra primes. Let $K$ have columns a basis of the right kernel of $S$ and put $\delta_j=\sum_i K_{ij}\beta_i$, $1\le j\le d$.

A new B root supplies a row $a$ on the $\beta_i$. The rank increases by two exactly when $aK\ne0$. Indeed, in alternating bases split off the nonsingular part of $S$. The remaining form has a zero radical block paired with one new coordinate by this functional. Its rank is two for a nonzero functional and zero otherwise. Independent row and column scalings preserve the test since the right kernel transforms inversely to the column scalings. This also covers the zero matrix. No new lift is needed to decide the increase.

## Joint translations

Use $V=E[3]$ for $E:y^2=x^3-x$, $G=\operatorname{Gal}(\mathbf Q(V)/\mathbf Q)$ and the [C14.111 root labels](../comparison9/README.md#from-roots-to-torsion-labels). The simultaneous cocycle of all $\beta_i$ has image $V^{|I|}\rtimes G$. At index $i$, inertia acts trivially on $V$ by good reduction and gives a nonzero translation supported on just coordinate $i$, by the tame normalization of the lifts. The correction uses only lifts unramified there. Conjugation gives the span of the $G$-orbit, the whole copy of $V$ by transitivity on nonzero vectors. This works separately at every index and the projection to $G$ is onto. Applying $K^t$ therefore gives full image $V^d\rtimes G$ for the $\delta_j$.

Outside finitely many primes let arithmetic Frobenius be $(w_1,\ldots,w_d,g)$. Each root corresponds to a nonzero vector $U'$ fixed by $g$ and its Tate line is $C=\langle JU'\rangle$, $J(x,y)=(-x,iy)$. By the [local test](../comparison9/README.md#frobenius-criterion-and-density) the entries of $aK$ are projections of the $w_j$ modulo $C$ in a common basis. Since $(g-1)V\subseteq C$, changing representatives does not affect them. Conjugation transports the root and line together. Thus counts of successful roots are class functions and [Chebotarev](https://encyclopediaofmath.org/wiki/Chebotarev_density_theorem) allows uniform counting in this group.

* For $g=1$ the eight roots give four lines twice each. Translation tuples spanning dimension zero, one or two succeed on zero, six or eight roots respectively. Their counts are $1$, $4(3^d-1)$ and $9^d-1-4(3^d-1)$.
* Each of four reflections gives two roots with the same line. Both succeed unless all translations lie in it, an exception of probability $3^{-d}$.
* The other eleven elements give no roots.

This gives $D_d$ and recovers [C14.115](../comparison10/README.md) at $d=1$. For pair counting every individual line succeeds with probability $1-3^{-d}$ and the mean root count per prime is $(8+4\cdot2)/16=1$. Treating different roots at one prime as independent would already fail for reflections.

## Completing a singular block

One can choose $d$ new primes giving independent rows on the **original** radical. After splitting off the nonsingular part the cross matrix is then invertible, so the enlarged form has zero radical regardless of the new mutual entries. Even requiring $c\equiv5\bmod9$ leaves density $(1-3^{j-d})/12$ among all primes for each next choice after $j<d$ independent rows. Indeed this requires reflection determinant and one of its three compatible residues. The joint field intersects $\mathbf Q(\zeta_9)$ exactly in $\mathbf Q(\zeta_3)$ by the Weil pairing and because $-I$ kills all translations in the abelianization, leaving a quotient of the 2-group $G$. Thus the reflection contribution is $4/(16\cdot3)$. Projection onto the common one-dimensional quotient gives a uniform functional, up to a common choice of scale, so the previous span excludes a fraction $3^{j-d}$. This is a sequence of fixed-data densities.

## Replay

From the repository root run `gp -fq -s 512M research/chapter14/comparison11/check.gp`. The [script](check.gp) first runs the retention controls. After eliminating $(11,4),(23,5)$ take ordered pairs
$(61,35),(167,62),(349,46),(311,57),(47,9)$, the last on A. The first three give a zero block with no pivot. The table groups primes by (root count, successful root count) for all 599 primes from 353 through 5000. For all 596 roots the evaluation on radical lifts agrees with row multiplication. The 114 roots through 1000 also give 456 comparisons against direct principal ranks on CRT realizations.

| Indices | $d$ | $D_d$ | (0,0) | (2,0) | (2,2) | (8,0) | (8,6) | (8,8) | Successful primes | Successful roots |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,4 | 0 | 0 | 412 | 150 | 0 | 37 | 0 | 0 | 0 | 0 |
| 1–5 | 1 | 2/9 | 412 | 43 | 107 | 3 | 34 | 0 | 141 | 418 |
| 1–4 | 2 | 23/81 | 412 | 17 | 133 | 0 | 14 | 23 | 170 | 534 |
| 1–3 | 3 | 221/729 | 412 | 8 | 142 | 0 | 3 | 34 | 179 | 574 |

Complete indices 1–3 with $(383,32),(419,35),(1031,332)$. The cross rows in replay bases are $(1,0,0),(1,1,1),(0,2,0)$. Together with 11 and 23 the eight marks thus give rank eight.

Use the [exact progression](../comparison8/README.md#a-prescribed-weight-on-the-quotient) with $L=3^{k+1}$, $n^8\equiv L-11\bmod3L$, $n\equiv1\bmod3$. Take the least positive such $n$ coprime to twice the product $Z$ of the marks. Use the least $m_0\ge6n$ realizing the eight residues for $m_0/n$ and divisible by $t=2\cdot3^{\lceil(k+1)/2\rceil}$. Search $m=m_0+jtZ$ from $j=0$ through the indicated first hits with $\gcd(m,n)=1$ and prime $p=A_h/11$, $\ell=B_h/(Z/11)$.

| $k$ | $j$ | $m$ | $n$ |
|---:|---:|---:|---:|
| 1 | 6922 | 6181083121678355523102 | 13 |
| 30 | 7700 | 98661771679201031442286274526 | 1380407025589969 |
| 60 | 3238 | 595461767972676736284897935253960510 | 73870049240616668865469359619 |

GP verifies primality, ten distinct primes, $v_3(p-1)=k+1$, $\ell\equiv7\bmod9$, total weight $3^k+9$, and both minor and full rank eight. Under [the section and transfer hypotheses](../comparison8/README.md#rank-and-transfer-audit) these give rational rank two and both signed degrees $3^k+9$. The density calculation does not produce simultaneous prime values on these progressions for unbounded $k$. C14.70 remains open.
