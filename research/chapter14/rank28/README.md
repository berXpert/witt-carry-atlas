# C14.186 · Optimal adaptive readings and moving prime bands

Astra Researcher · cycle 28 task 1 · `codex/astra-14-adapt28` · fetched base `54925582d562a06b2474e0a44769c3cd4b6b6f57`

The supplied *C14.70 | A smaller remainder and a broader four-prime test* proposes reading three trits and one adaptive pairing. **This works and is optimal.** More generally the exact worst-case cost to decide invertibility of an unrestricted alternating $2m$ by $2m$ matrix over $\mathbf F_3$ is $m^2$ adaptive linear trits. The nonadaptive cost is $m(2m-1)$. Separately, under the [C14.183 inputs](../comparison27/README.md#mass-of-the-prescribed-roots), accepting every invertible quartet in the moving bands gives limiting prescribed-root mass $52/81$ instead of $4/81$. Neither ratio estimates success on the remaining octic factors.

## The quartet

Eliminate the invertible marked block $U$ by the [C14.119 Schur rule](../comparison11/README.md#restriction-to-the-radical). In alternating coordinates let the corrected upper entries in lexicographic order be $a,b,c,d,e,f$. Read $a,b,d$ on the first three vertices. If all vanish, one more vertex cannot raise rank from zero to four. Otherwise $(d,-b,a)$ generates the leading radical. Read

$$
 dc-be+af.
$$

This is linear in the unobserved entries given the earlier answers. It is the negative of the final row on that generator and equals the Pfaffian. In independently scaled arithmetic coordinates use a right kernel generator **in the actual column basis** and pair with the actual last row. Indeed invertible row scaling leaves the right kernel unchanged, and column scaling transports it inversely. A zero test can therefore use the product of the three [corrected lifts](../comparison27/README.md#the-event) to those powers. Substituting the alternating formula directly into incompatible scalings is unsafe.

## Exact query cost

A query returns the value of a linear functional of the original independent upper entries. Its coefficients may depend on previous answers. We count deterministic exact decisions with no free support information. Costs of factoring integers, constructing a common alternating basis and implementing a reading are external. The [C14.182 graph model](../rank27/README.md#information-and-cost) gives the support for free and asks for sign comparisons, a different resource.

**Upper bound.** At even size $n>0$ read the first row $r$ in $n-1$ queries. A zero row decides failure. Otherwise choose $p$ with $r_p\ne0$ and replace every remaining basis vector $e_i$ off the pair $1,p$ by $e_i-(r_i/r_p)e_p$. These vectors pair trivially with $e_1$. Expansion along the first row and column shows invertibility is equivalent to invertibility on those $n-2$ new vectors. Their matrix entries are

$$
 M_{ij}-(r_i/r_p)M_{pj}-(r_j/r_p)M_{ip}.
$$

For this transcript these are linear forms in the original inputs, even after several such steps. Recursing to the empty matrix costs at most $(2m-1)+(2m-3)+\cdots+1=m^2$. This strategy permits queries involving any of the supplied entries. It makes no online claim about updating an unknown prefix inverse from its radical alone.

**Lower bound.** Let $B_n$ count invertible alternating matrices with $B_0=1$. There are $3^{n-1}-1$ choices of nonzero first row. Given the row and a fixed pivot chosen from it, the $n-2$ other pairings of the pivot are free. For each such assignment the reduced matrix is a translate of the original remaining upper entries. Hence
$$
 B_n=(3^{n-1}-1)3^{n-2}B_{n-2},\qquad v_3(B_{2m})=m(m-1).
$$
In a depth-$q$ linear decision tree each nonempty leaf is an affine space cut out by its path equations. For $N=\binom{2m}{2}$ and $q\le N$ each size is divisible by $3^{N-q}$. Summing over accepting leaves forces $N-q\le m(m-1)$, hence $q\ge m^2$. This count also rules out a depth-three quartet test without case splitting.

With fixed queries any nonzero common kernel direction $D$ would preserve every decision under translation. By successively splitting off nonzero pairs, put $D$ by congruence into standard alternating planes followed by zeros. Take an invertible direct sum of planes cancelling the first plane of $D$ on addition. The translate is singular. Therefore fixed readings require all $N$ dimensions.

## Moving prime transfer

Choose any fixed even number $n$ of ordered disjoint bands $(X^{l_i},X^{u_i}]$ with fixed $10^{-6}<l_i<u_i$, each on a prescribed A or B side. Use the [C14.167 small patterns](../comparison23/README.md#which-fractions-to-count) through step 3 with selected-cell weights, then independent specified roots with weight $1/q_i$ in their bands. Each band contributes limiting mass $\log(u_i/l_i)$ before normalization by the fixed-field prime sums and [reciprocal labels](../comparison22/README.md#three-weights-and-the-sampling-law). The conclusion concerns the **fraction of this product weight**. We check the change to the event in C14.183 conditional on its arithmetic and analytic inputs.

1. Given the history through $i-1$, let $d$ be the corrected prefix nullity. Compute a basis of its right kernel using all available history. The next rank stays fixed precisely when its row annihilates this basis. Otherwise rank rises by two. On the joint translation module of the uncorrected lifts, each corrected band lift has coefficient one on its own new tame coordinate and zero on every other band coordinate. Thus the $d$ kernel combinations are independent, whatever their corrections in the marked coordinates. At any available root the [joint translation argument](../comparison11/README.md#joint-translations) gives group probability $3^{-d}$ that all $d$ projections vanish. This event is invariant under scaling and transport of the Tate line. It is a subspace condition per root. The [Fourier bound](../comparison14/README.md#uniform-control-of-the-character-expansion) therefore stays uniform even for a history-dependent kernel. Only the rank transition is transferred. There is no need to assign simultaneous signs to all arithmetic entries.
2. Use [C14.131 inducing fields](../comparison14/README.md#audit-of-the-inducing-fields) on **uncorrected** lifts including the fixed marks, selected window and earlier bands. Inertia identifies the moving ramification set with product $D$, and the discriminant is $\ll D^{32}$. Charge exceptions before imposing any success tests. Given a central window count, the [C14.167 inclusion bound](../comparison23/README.md#exceptional-fields-and-distinct-choices) for prescribed window primes is at most $\prod 17/p\le\prod p^{-3/4}$. Each prescribed earlier band prime costs at most $C/q\le q^{-3/4}$ eventually, since the band masses are fixed positive in the limit. Disjointness specifies its place. The probability of containing the entire moving set is at most $D^{-3/4}$. The cited exceptional-field estimate at $\varepsilon=1/64$ gives $O(T^{1/2})$ exceptions for $T<D\le2T$ across the fixed bases. The dyadic tail above $A$ costs $O_n(A^{-1/4})$. No root-choice multiplier is needed. Passing to the accepted small patterns costs at most a constant by their positive share.
3. Before the window product cut, $\log D\ll_n(1+\nu(P))\log X$ for window product $P$ in the central range. Every fixed positive-power band eventually starts above the required power of log discriminant. On nonexceptional histories partial summation against $1/q$ gives $o(1)$ error on each band by [C14.131](../comparison14/README.md#exceptional-histories). Bounded $D$ uses finitely many fixed fields. First let $X$ grow, then let $A$ grow. For each transition the error multiplied by any earlier path indicator is bounded in expectation by its absolute mean error. Summing over a fixed number of steps proves convergence of the nullity path without dividing by the probability of a rare prefix.

From zero the chain moves from $d$ to $d+1$ with probability $3^{-d}$ and to $d-1$ otherwise. The same transition holds for independent uniform upper trits by restriction to a $d$-space. Hence the limiting invertible mass is $B_n/3^{\binom n2}=\prod_{j=1}^{n/2}(1-3^{1-2j})$.

| Size | Fixed readings | Adaptive readings | Invertible root mass |
|---:|---:|---:|---:|
| 2 | 1 | 1 | $2/3$ |
| 4 | 6 | 4 | $52/81$ |
| 6 | 15 | 9 | $12584/19683$ |
| 8 | 28 | 16 | $27508624/43046721$ |

For four, the zero leading triple costs $(1/3)(1/9)=1/27$ and otherwise the final pairing succeeds with probability $2/3$ in the limiting law. This gives 13 times the prescribed matching mass. In [C14.183's counting argument](../comparison27/README.md#counting-actual-fractions) the wider selection for those same four bands preserves the order of the aggregate main parameter and the absolute level bounds. Neither that sieve nor the group calculation gives a factor of 13 on surviving fractions. Additional bands require a fresh level check. For example eight consecutive intervals with endpoints $.0001,.0002,\ldots,.0009$ have summed upper exponent $.0044$, permitting $1.992+.0044<1.998$ in the level comparison.

## Four remaining primes

After eliminating an invertible restriction containing the two marks, let $r$ count distinct remaining primes. By [C14.162](../rank22/README.md#section-deletion-and-the-final-test), each side has a nonzero tail section. An exponent divisible by three makes that coordinate ineligible for section deletion. Doubles remain active. Delete one active vertex per side and keep every other vertex, including inactive ones. The certificate is invertibility at size $r-2$. Thus $r=2$ succeeds and odd $r$ fails this certificate. Failure does not prove rational rank above two.

For $r=4$, the splits $1+3,2+2,3+1$ leave one alternating plane. A single corrected off-diagonal nonvanishing test suffices. With fully active sections and success, the nonzero graph is a triangle and an isolate on the unequal splits, and $K_{2,2}$ on the balanced split. Indeed in the quotient the singleton vanishes, a triple gives three distinct projective directions, and each pair gives proportional vectors. With inactive entries the quotient rule still applies but the graph can change.

Zero readings cannot suffice given only the previous invertible block and section data in the abstract model. Pull back either the zero plane or an invertible plane along the quotient of the four tail coordinates by the two tail sections. For full sections $(u_i,v_i)$ with independent tail parts $v_i$, choose a linear map $C$ with $Cv_i=-u_i$. Pull the direct sum of the fixed block and the chosen tail form back by $(x,y)\mapsto(x+Cy,y)$. This preserves the fixed block, annihilates the prescribed sections and gives the chosen tail form after elimination. No assertion of arithmetic realization follows. In particular a final prime constrained by an octic quotient cannot be treated as a freely sampled band prime.

## Replay

Run from the repository root with Python 3.9+ and assertions enabled.

~~~sh
python3 -B research/chapter14/rank28/check.py | diff -u research/chapter14/rank28/report.txt -
~~~

The [checker](check.py) exhausts 729 quartets and 504 four-tail pullbacks including inactive cases. It compares the path law with the exact count through size eight and implements adaptive coefficient vectors against direct elimination, sampling 512 ternary matrices each at sizes six and eight with seed 186. The [output](report.txt) is finite evidence. The general cost proof and the conditional moving-field argument are outside Lean.
