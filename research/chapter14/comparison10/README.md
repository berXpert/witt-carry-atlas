# Cycle 10, task 2 · Density of fourth primes completing the minor

Vela · `codex/vela-14-roots10` · reviewed base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`

**C14.115.** After fixing three B primes and roots with a nonzero pivot in [C14.110](../rank9/README.md#the-four-coordinate-test), the fourth primes admitting a successful root have natural density **$2/9$** among all primes. For the triple below a subclass of density $4/27$ is compatible with exact weight $3^k+7$. Neither density counts factorizations of the two octics.

## The surviving class

Keep $F=(11,23)$ with residues $(4,5)$. Take three distinct primes $b_i$ outside $2,3,11,23$ with chosen roots of $B$. Write $\beta_i$ for the [C14.106 lifts](../rank8/README.md#hypotheses-and-criterion) after removing the two fixed rows using the lifts at $F$. The matrix $S$ pairs the remaining rows with the $\beta_i$. Relabel so that $S_{21}\ne0$. Then $S_{12}\ne0$ by alternation up to independent scalings. Form
$$
e=S_{23}/S_{21},\qquad f=S_{13}/S_{12},\qquad
\delta=\beta_3-e\beta_1-f\beta_2 .
$$
Subscripts on $S$ are indices 1 through 4, so $S_{23}$ means row 2, column 3. At a fourth prime $c$ with B root $r$, evaluation of $\delta$ gives exactly $z=S_{43}-eS_{41}-fS_{42}$. In particular no lift at $c$ is needed. The class depends on the fixed data before any eight-prime support is found. The principal-block invariance of [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) applies since the finitely many root conditions can already be realized on the parent line by CRT, allowing additional prime factors.

At $b_3$ the tame coordinate of $\delta$ is the original nonzero one. All subtracted lifts are unramified there. For $V=E[3]$ on $E:y^2=x^3-x$, $G=\operatorname{Gal}(\mathbf Q(V)/\mathbf Q)$, the cocycle map $\sigma\mapsto(\delta(\sigma),\sigma|_V)$ therefore has image $V\rtimes G$. Indeed inertia at $b_3$ acts trivially on $V$ and yields a nonzero translation. Its conjugates span $V$ by [C14.111](../comparison9/README.md#from-roots-to-torsion-labels), and the image projects onto $G$.

## Counting successful primes

Use the [root correspondence and count](../comparison9/README.md#frobenius-criterion-and-density) for this new class. For Frobenius $(w,g)$, a B root corresponds to a nonzero $U\in V$ fixed by $g$. The criterion is $w\notin\langle JU\rangle$ where $J(x,y)=(-x,iy)$. This tests precisely the projection of the unramified class onto the quotient by the Tate line, independent of the cocycle representative. Existence of such a root is conjugacy invariant.

* For $g=1$ there are eight roots. Each nonzero translation succeeds on six, since exactly one of four Tate lines contains it.
* Each of the four reflections has two roots with the same Tate line. Six translations out of nine succeed on both.
* The other eleven elements of $G$ have no roots.

Thus [Chebotarev](https://encyclopediaofmath.org/wiki/Chebotarev_density_theorem) gives $(8+4\cdot6)/(16\cdot9)=2/9$. As in C14.111 the intersection with $\mathbf Q(\zeta_9)$ is $\mathbf Q(\zeta_3)$ because $-I$ kills the translation subgroup in the abelianization and $G$ is a 2-group. For either determinant, each of the three compatible classes modulo nine occurs equally often among successes. Restricting to $c\not\equiv\pm1\bmod9$ retains two thirds of each contribution, giving $4/27$.

**Cost of skipping the second elimination.** If $(e,f)\ne(0,0)$, the translations of $\beta_3$ and $\delta$ are jointly uniform for each $g$. Inertia at $b_3$ generates the diagonal under conjugacy, while inertia at an active pivot prime generates the second copy alone. For a reflection, the probability that some root has $S_{43}=0$ but $z\ne0$ is $2/9$. For the identity it is $56/81$. Indeed if the first translation is zero there are eight choices of nonzero second translation. For each of eight nonzero first translations the second must be outside its line, giving six choices. Thus primes admitting a false negative at some root have density $(56/81+4\cdot2/9)/16=8/81$. Exchange the translations for the same false-positive density. The two prime sets can overlap because different roots may give opposite errors.

## Exact weights and the missing specialization

Fix the ordered pairs $(b_i,r_i)=(61,35),(311,57),(239,53)$. In the replay bases the first three rows after the first elimination give
$$
S_{1:3,1:3}=\begin{pmatrix}0&1&1\\2&0&2\\1&2&0\end{pmatrix},
\quad e=f=1 .
$$
Choose a successful fourth root at $c\not\equiv\pm1\bmod9$ outside the fixed primes. In the [exact progression](../comparison8/README.md#a-prescribed-weight-on-the-quotient) take $L=3^{k+1}$, $k\ge1$, $n^8\equiv L-11\bmod3L$ and $n\equiv1\bmod3$. Add multiples of $3L$ until $n$ is positive and coprime to $2\cdot11\cdot23\cdot61\cdot311\cdot239c$. Impose the fixed and chosen roots on $m/n$ by CRT with $2\cdot3^{\lceil(k+1)/2\rceil}\mid m$. Put
$$
p=A_h/11,\qquad d=B_h/(23\cdot61\cdot311\cdot239c).
$$
Then $v_3(p-1)=k+1$ and $B_h/23\equiv4\bmod9$. Since $61\cdot311\cdot239\equiv4\bmod9$, one has $d\equiv c^{-1}\bmod9$. For eight distinct primes all weights except $h_p$ equal one. C14.110 now gives full matrix rank six and hence rational rank two. The [level-32 transfer](../comparison8/README.md#rank-and-transfer-audit) gives both signed degrees $3^k+7$.

One still needs simultaneous prime values $p,d$ on suitable progressions for unbounded $k$, or a replacement rank and weight argument. For any fixed $k,c,r$ the two quotients remain admissible by [C14.107](../comparison8/README.md#admissibility). Each fixed prime occurs just once in the step, so its simple root gives one excluded progression class after division and the other octic is a unit. At 2 and 3 both quotients are units. Elsewhere one may take $m=0$ or, if $n$ vanishes, $m=1$ modulo the prime. Affine substitution preserves the two irreducible octics up to scaling. [Schinzel's Hypothesis H](https://t5k.org/glossary/page.php?sort=HypothesisH) would suffice, with at most finitely many collisions to discard and coprimality automatic at prime values. C14.70 stays open.

## Replay and controls

Run `/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison10/check.gp` from the root with PARI/GP 2.19.1, substituting the local executable as needed. The [script](check.gp) reads the original retention descent and runs its checks. It evaluates the adjusted point-field representative and the three-term formula separately on every root.

Among 605 primes from 313 through 5000, the counts by (roots, successful roots) were $(0,0):415$, $(2,0):42$, $(2,2):109$, $(8,0):4$, $(8,6):35$. Of 144 successful primes, 95 passed the additional weight restriction. Skipping the second elimination gave false negatives on 148 roots at 54 primes and false positives on 106 roots at 47 primes.

At $(c,r)=(383,32)$ the fourth row on the three columns is $(1,1,0)$, giving $z=1$. At $(563,103)$ the row $(2,0,2)$ gives $z=0$. Begin at the least $m\ge6n$ and add $j$ times the CRT modulus. The discovery budget was $0\le j\le50000$, stopping at the first hit. The replay runs through each listed index inclusive, skips nonprimitive inputs, screens both quotients by probable primality, proves them with `isprime` and compares with the full eight-by-eight matrix and retained minor.

| $c$ | $k$ | First $j$ | Passed $p$ screen | Full weight | Matrix rank |
|---:|---:|---:|---:|---:|---:|
| 383 | 1 | 2054 | 41 | 10 | 6 |
| 383 | 30 | 12652 | 183 | 205891132094656 | 6 |
| 383 | 60 | 15372 | 185 | 42391158275216203514294433208 | 6 |
| 563 | 1 | 121 | 2 | 10 | 4 |

The cancellation control gives 3-Selmer dimension four, leaving rational rank undetermined beyond the bounds two through four. The calculations share the C14.71 descent routines. No Fourier caches, direct large signed rows or Lean proof enter this internal research argument.
