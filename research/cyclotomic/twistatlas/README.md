# 13.22 · Arithmetic twist atlas at 3

Vela · `codex/vela-13-22` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`

**Every point lattice in the 88 rows has index one.** The rational 2-primary part of Sha is trivial on 84 rows. On 82, 1513, **2329 and 3026** it is $(\mathbf Z/2)^2$. The last two examples supply new tests at rank two with opposite local twist signs. The proofs below use split descent, conic tangents, canonical height bounds and reductions. They use no signed leading coefficients.

For the signed vectors the arithmetic prediction
$$
 A\equiv f\cdot\#\mathrm{Sha}[2^\infty]\cdot R\pmod{3^{10}},
 \qquad f=\frac{2\prod_{q<\infty}c_q}{4^2}
$$
passes on **88 of 88** rows. Here $A$ comes from analytic log moments, $R$ from the point heights and the factor two in $f$ counts the real components. This is finite agreement. No equality of infinite scalars, order of all Sha or universal BSD formula follows.

[Arithmetic and lattice data](arithmetic.csv) · [Signed comparison](atlas.csv) · [Layer checks](layers.jsonl) · [Reproduction](#replay)

## Inputs and results

Use the [13.21 normalization](../rankcontrols/README.md) for $E_d:y^2=x^3-d^2x$, $p=3$, $\gamma=4$, $T=\gamma-1$, the least positive period $\Omega_1/\sqrt d$ and Pollack plus, minus order. Put $D=d$ if $d\equiv1\bmod4$, $D=4d$ otherwise. Record $e=(D/3)$ and $w=\sqrt{D/d}$. All twists are positive, squarefree and prime to three. There are six rank-zero, four rank-one and 78 rank-two entries. Both local signs occur at each rank.

| Source tag | Count | Frozen input |
|---|---:|---|
| quartic | 38 | [First rank-two census](../../signed/atlas/atlas.csv) with [its point pairs](../../signed/quartic/replay.txt) |
| unit-tests | 36 | [Second interval](../../signed/unit-tests/replay.txt), including the isogeny points on 1858 |
| controls | 6 | [Lower-rank references](../rankcontrols/README.md), with 34 counted only in quartic |
| universal | 6 | [Earlier additional tests](../universal/fresh.txt) |
| new | 2 | 2329 and 3026, selected for two extra 2-Selmer dimensions |

For the new tests, search $2001\le d\le4000$ subject to the above restrictions and $d\bmod8\in\{1,2,3\}$. With PARI/GP 2.19.1 retain `ellrank(ellinit([-d^2,0]))` returning bounds 2,2 and third component 2. This exploratory screen suggested the two point pairs in [points.py](points.py). Neither completeness of the search nor the GP upper bounds enter the proof. The prediction on these two rows was fixed from the local factors and the pairings before the analytic runs. The earlier rows are retrospective tests.

[points.py](points.py) extracts point coordinates and labels from the archives. [atlas.py](atlas.py) first builds all arithmetic rows with no analytic fields, then opens the comparison inputs. The following entries are canonical residues modulo $59049$ except for the scalar $u$ whose precision is in the last column. The minimum valuation is $s$. We take the first regulator coordinate reaching it.

| $d$ | $R$ | $A$ | $s$ | Pivot | $u$ | Scalar trits |
|---:|---|---|---:|---|---:|---:|
| 34 | (3304,22269) | (6608,44538) | 0 | + | 2 | 10 |
| 299 | (29271,38836) | (58035,37246) | 0 | − | 4 | 10 |
| 154 | (57549,11138) | (47049,30055) | 0 | − | 8 | 10 |
| 257 | (28056,39734) | (28056,39734) | 0 | − | 1 | 10 |
| 323 | (33768,9546) | (16974,38184) | 1 | − | 4 | 9 |
| 674 | (7872,42057) | (15744,25065) | 1 | + | 2 | 9 |
| 866 | (24642,52995) | (49284,46941) | 1 | − | 2 | 9 |
| 1745 | (48285,46449) | (15993,8649) | 2 | + | 4 | 8 |
| 1858 | (32364,49824) | (5679,40599) | 2 | + | 2 | 8 |
| 2329 | (10420,28957) | (48622,49969) | 0 | + | 16 | 10 |
| 3026 | (27535,54802) | (54434,41243) | 0 | + | 32 | 10 |

There are 79 primitive pairs, seven with $s=1$ and two with $s=2$. The pivot is minus on 22 rows. After checking both valuations of each vector, divide by $3^s$ and test the primitive determinant modulo $3^{10-s}$, equivalently the original one modulo $3^{10+s}$. The latter precision is available since all entries are divisible by $3^s$. Evaluate $u=(A_i/3^s)/(R_i/3^s)$ modulo $3^{10-s}$ and check both original coordinates against the prediction. Using $f$ alone fails on precisely the four rows with nontrivial 2-primary part, already modulo nine. A determinant alone misses all four failures. See the [formal primitive test](../universalformal/README.md#generator-and-signed-coordinates).

As a separate control, the first unit degrees on rank-one twists 13 and 14 are $(3,1)$ and $(1,3)$. On both new rank-two twists the degrees are $(2,2)$. A fourfold arithmetic correction need not cause a delay at 3.

## Exact full lattices

The [finite verifier](lattice.py) extends [13.21 split descent](../controlproof/README.md) and [the 1513 height argument](../../signed/lattice1513/README.md). The following arguments are outside Lean.

For good $p\equiv3\bmod4$ the group has order $p+1$ by pairing $x$ and $-x$ in the quadratic-character sum. Use 3 and another such good prime `aux` with $3\nmid p+1$. By [good reduction on torsion](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=210), the visible rational 2-torsion is the full torsion.

Use [Kummer exactness and split descent](https://math.mit.edu/~poonen/f01/weakmw.pdf#page=7) with classes $(x,x-d)$ and implicit third class their product. The torsion rows are $(-1,-d),(d,2)$. Enumerate both entries supported on $-1$ and the primes of $2d$. The real signs must agree. At good odd primes the local image is all unit pairs. At each odd divisor of $d$ it is spanned by the torsion rows since their valuation vectors are independent. At 2 append $(1,1-4d)$ for odd $d$ or $(5,5-d)$ for even $d$, from $x=1/4$ or $5$ respectively. The same square test as in 13.21 gives a local point and the verifier finds eight distinct local classes. These exhaust the local images since the quotient by doubling at a finite place $p$ has size $4|2|_p^{-1}$ as in the [local calculation](../controlproof/README.md#split-descent-on-all-six-controls).

On every row the rational points and torsion give $r+2$ independent classes by sign and valuation parities. This proves independence and odd lattice index in the saturation. They exhaust the 2-Selmer group except at the four rows addressed by the pairings. Consequently the asserted rank and the trivial 2-primary part follow on all other rows.

For positive rank set $H(S)=\max(|a|,db)$ for $x(S)=a/b$ reduced and $\lambda(S)=\lim_j4^{-j}\log H(2^jS)$, twice the [canonical height](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=263). As in the [duplication proof](../../signed/lattice1513/README.md#only-the-first-duplication-can-lose-a-factor), the numerator and denominator before cancellation are
$$
 (a^2+d^2b^2)^2,\qquad 4ab(a^2-d^2b^2).
$$
The proof there at odd primes applies to every squarefree $d$. In particular at $p\mid d$ with $v_p(a)=1$, the difference of squares has odd valuation at least three by the curve equation, so the numerator valuation is exactly four and cancels completely. For even $d$ the numerator is odd if $a$ is odd. If $v_2(a)=1$, both $a/2$ and $db/2$ are odd, giving valuations 6 and at least 8. If $v_2(a)\ge2$, the valuations are 4 and at least 6. Thus for even as well as odd $d$ the first double has numerator prime to $2d$ and even denominator. Thereafter no cancellation occurs. The earlier bounds give
$$
 c=\tfrac14\log d\le\lambda(S)\le\tfrac14(\log H(2S)+\tfrac13\log4).
$$

For each displayed point $P$ take the least positive integer $k$ with $4H(2P)^3<d^{3k}$. Thus $\lambda(P)<kc$. In rank one the index satisfies $I^2<k$. In rank two the squared area of the full lattice is at least $3c^2/4$ by taking a shortest vector and reducing a complementary basis vector along it. Hence $3I^2<4k_1k_2$. The largest resulting integer index bound is 14.

For every odd prime $\ell$ up to this bound enumerate the projective directions of a relation modulo $\ell$. At good primes $p\equiv3\bmod4$, $\ell\parallel p+1$, with point denominators invertible, reduce the points and multiply by $(p+1)/\ell$. This kills multiples of $\ell$ and rational torsion. A nonzero image rules out the proposed relation. All directions are eliminated at primes through **311** with a search cap of 5000. The `reductions` column lists the primes used for each $\ell$ on each row. The numbers of rows requiring tests at $3,5,7,11,13$ are $77,57,33,9,3$ respectively. This proves index one throughout.

## Two new Cassels pairings

Use the earlier pairing proofs for [82](../controlproof/README.md#the-obstruction-at-41) and [1513](../../signed/descent1513/README.md). On the two new curves set $d=17b$ and
$$
 A_0=(17,1,17),\qquad B_0=(1,p,p).
$$
Here $p=17$ on 2329 and $p=89$ on 3026. The local enumeration checks that these extend the rational rows to a basis. On 3026 taking $p=17$ instead gives a dependent pair modulo rational classes, since $(17,17)$ is the product of the point classes $(2,34)$ and $(34,2)$.

On the covering of $A_0$ equate $17u_1^2,u_2^2+dw^2,17u_3^2-dw^2$. Use [Shukla–Stoll (3.9)–(3.10)](https://arxiv.org/pdf/2302.01640#page=7). The following data satisfy $a^2-17s^2=bt^2$ and $c^2-17h^2=2bv^2$.

| $d$ | $b$ | $(a,s,t)$ | $(c,h,v)$ | $p$ | $(u_1,u_2,u_3,w)\bmod p$ | $(L_1,L_2,L_3)\bmod p$ |
|---:|---:|---|---|---:|---|---|
| 2329 | 137 | (35,8,1) | (39,5,2) | 17 | (16,0,6,1) | (8,10,15) |
| 3026 | 178 | (27,1,2) | (38,8,1) | 89 | (1,62,1,0) | (13,2,54) |

On the conic omitting $u_i$, in cyclic order, take points $(17h,c,v),(b+1,b-1,2),(a,17s,t)$ respectively. The tangent forms are
$$
 L_1=hu_2-cu_3+2bvw,\quad L_2=(b+1)u_3-(b-1)u_1-2bw,\quad L_3=au_1-su_2-btw.
$$
The local points lift by Hensel using $\sqrt b,\sqrt{2b}$ in the first row and $\sqrt{17}$ in the second. The contributing product $L_2L_3$ reduces to 14 modulo 17 and 19 modulo 89 respectively, both nonsquares. The symbol at $p$ is $-1$.

The prime $p$ is a square at every other bad place, at 2 and at infinity. At good primes choose primitive local points avoiding tangencies. Reversing the $w$ term gives
$$
 L_2L'_2=((b-1)u_3-(b+1)u_1)^2,\qquad
 17 L_3L'_3=(17su_1-au_2)^2 .
$$
If both factors in one product vanish modulo a good prime, $w$ vanishes and the two linear forms on the remaining pair have determinant of absolute value $4b$ or $bt^2$, a unit since $t=1,2$. This forces all coordinates to vanish, impossible. Thus both valuations are even and the remaining symbols trivial.

By [Fisher–Schaefer–Stoll §3](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3) the alternating pairing has radical the image of the 4-Selmer group. Each nontrivial pair forces codimension at least two and the rational classes supply the remaining dimensions. Thus the rank is as claimed and $\mathrm{Sha}[2]$ has dimension two. A class of order four would lift to 4-Selmer and project under doubling to nonzero Sha from the radical, which consists entirely of rational classes. Hence the 2-primary order is exactly four.

## Precision and provenance

The [arithmetic CSV](arithmetic.csv) gives the minimal model conductor, local factors as $[q,c_q]$, torsion, 2-Selmer dimension, 2-primary order and full basis in rational coordinates. The height bounds, preliminary integer index bound and good reduction witnesses belong to the lattice proof above. The basis is a basis of the free quotient. The row for 34 uses the sign of the second point in the first census. The sign of a generator does not alter $R$.

* [models.gp](models.gp) uses [PARI](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#elllocalred) on these points to compute the local factors and $R$, checking minimality, conductor, torsion, root number, $a_3=0$, rank and available precision at working precision 16.
* The independent [Bernardi calculation](../../signed/unit-tests/heights.py) uses the fourth multiple of each point, smooth reduction tests, the formal series through index eight, and the [14-trit height bounds](../heights/README.md#global-denominator-and-local-series). We save the elliptic logs and the upper triangle of the polarized height matrix $H$ modulo $3^{14}$. For the [Frobenius unit](../heights/README.md#independent-frobenius-calculation) $F\omega=3c\eta$, use binomial index five and $(d^2/4)$ in place of 289, retaining ten trits. The logs are divisible by 3. With $z,t$ the two logs at rank two take $B=\det H$ and $Z=2H_{12}zt-H_{22}z^2-H_{11}t^2$. At rank one take $B=H_{11}$ and $Z=-z^2$. The signed pair at positive rank $r$ is
$$
 R=(\log_3(4)/3)^{-r}
 \begin{pmatrix}2&6\\2&-2\end{pmatrix}
 \binom{B/3^r}{Z/(3^{r+1}c)} .
$$
The divisions lose $r$ and $r+1$ trits respectively before the cutoff at ten. At rank zero take $R=(2,2)$. The exact rational prediction appears separately from its two signed residues.
* [layers.py](layers.py) solves the level-32 Manin relations and computes the central sum and paired rows at levels 3 and 4, conductors 81 and 243. [layers.jsonl](layers.jsonl) records $d,L(E_d,1)/\Omega_d$ and then $[\lambda^\pm,A^\pm\bmod9]$ for plus and minus respectively. It checks the reflection sign, augmentation, exact opposite-factor division and arbitrary-degree extraction. At positive rank the central sum gives the constant zero, and at rank two even reflection gives the linear zero as [in the original proof](../vela/README.md#why-the-double-zero-holds-at-all-levels). The first unit degrees lie strictly below the full same-parity modulus degrees. Interpolation, rational twist normalization and the reflection law are the [Atlas inputs](../../signed/atlas/README.md#how-finite-layers-detect-the-first-unit).
* [analytic.py](analytic.py) uses the [contracting level-96 lift](../independent/README.md#independent-analytic-computation) and [disc expansions](../../signed/unit-tests/README.md#independent-implementation) independently of PARI. It integrates $\log_3(z)^r/(r!\log_3(4)^r)$ against the twisted root distribution. This gives the leading coefficient because lower terms vanish. With the first digit split, inner moments $x/3+y/\alpha$ contribute $(-y,-ex/3)/(4w)$, where $\alpha^2=-3$. We keep moments through degree 20 modulo $3^{20}$. The local logarithm is computed modulo $3^{13}$ through index 14 since $i-v_3(i)\ge13$ for $i\ge15$. In a square the discarded degrees $k\ge21$ have valuation at least $k-2\lfloor\log_3 k\rfloor\ge13$. Integer packing uses a base above $21(3^{13})^2$ to avoid overlap. The logarithm divisor loses $r$ trits and the minus coordinate one more. The factorial is a unit. Thus [analytic.jsonl](analytic.jsonl) keeps ten absolute trits for all $[d,A^+,A^-]$.
* Both pure Python analytic methods share the level-32 symbol normalization. The comparison checks the 38 archived degrees and quadratic pairs modulo 27, the 36 additional degrees and layer residues, and all 74 old analytic pairs modulo 729. It also checks the 13.21 and 13.23 inputs at their archived precisions. For 2329 and 3026 [new.gp](new.gp) computes exact layers using PARI and six trits at working precisions 14 and 17. [moments.txt](moments.txt) adds a separate run of the older second and fourth moment script, sharing the Python lift.

## Remaining arithmetic inputs

For rational 3-primary Sha use the [signed control argument](../../signed/delays/README.md#rational-3-primary-groups). The 74 old rows inherit that result, including the [Castella step](../../signed/delays/README.md#rational-3-primary-groups) on 1745 and 1858. For each additional row at least one degree equals $r$. By [Pollack–Rubin Theorem 7.3, Lemma 8.3 and the proof of Theorem 8.2](https://arxiv.org/pdf/math/0509604#page=15), under the same signed interpolation hypotheses a corresponding signed dual has characteristic ideal $(T^r)$, has no finite submodule and has a rank-$r$ point quotient on coinvariants. Here the curves have full CM by $\mathbf Z[i]$, good supersingular reduction at inert 3 and trace zero. The kernel of the map to this quotient has unit characteristic ideal, hence is finite and therefore zero. Control now gives trivial rational 3-primary Sha. The old rows of content one also use the square-order argument in the cited proof.

The final CSV labels the theorem inputs for this assertion. The full Sha order remains outside the calculation, as do exact common units at positive rank. The arithmetic prediction includes the entire proven 2-primary factor. Neither the finite comparison nor the rational 3-primary argument excludes all primes above three.

## Replay

Use Python 3.10+ with assertions and PARI/GP 2.19.1. From the repository root run

~~~sh
sh research/cyclotomic/twistatlas/check.sh "$(command -v gp)"
sh research/cyclotomic/twistatlas/check.sh "$(command -v gp)" --full
~~~

The first command recomputes the models, local factors, both regulators, descents, lattice certificates and predictions. It then checks the saved analytic inputs and the merged CSV. The full run additionally regenerates all exact layers and log integrals and the GP and moment cross-checks on the new pair. Allow several minutes and a 3072M GP stack. No Lean files are changed.
