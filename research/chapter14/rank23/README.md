# Cycle 23 · Task 1 · Surviving directions in the remaining matrix

Astra Researcher · `codex/astra-14-lines23` · base `fc09d58cbb8ea4cdb308166361c7094a9fed132f`

**C14.166.** A fixed direction survives exactly when one corrected global class passes $k-1$ original local rows. Summing over directions turns the mean into a sum of single linear tests indexed by two-dimensional subspaces. At order four the required strict mean bound can depend on all six entries jointly, even with every five-entry marginal fixed. The arithmetic average on the growing families remains open.

## The sections and repeated factors

Use the [C14.71 obstruction](../../signed/retention/README.md#parameters-and-the-rank-test) $M$ in dual alternating bases. Let $I$ index any invertible small block $B=M_{II}$ containing a valuation-one mark on each side. Count remaining primes once, even for nonsquarefree values. For each octic the [section difference or sum](../rank2/README.md#c1483--omit-one-prime-from-each-octic) has a radical vector supported on its own side. At exponent $e$ the component of order three in the cyclic group of order $3e$ is $\pm e$. Its tame coordinate is zero exactly when $3\mid e$, because units have cube roots over the maximal unramified extension and the period has valuation $3e$.

Each vector is nonzero at its mark and cannot live entirely on $I$ by invertibility. Hence choose one remaining index per side with exponent prime to three. Take the least such prime for specificity. Write $O=(o_A,o_B)$ for these two, and $J$ for the other $k$ remaining primes in side order and then increasing prime order. Normalize the two section vectors $s_A,s_B$ to restrict to the identity on $O$. This confirms the deletion rule in [C14.162](../rank22/README.md#section-deletion-and-the-final-test). A multiple of three is excluded only from this guarantee. In a larger radical another vector may supply the needed projection.

## A test in the original rows

For a nonzero column $v$ on $J$, put
$$
 c=-B^{-1}M_{IJ}v,\quad y(v)=(c,v,0_O),\quad
 \gamma(v)=\sum_{i\in I}c_i\alpha_i+\sum_{j\in J}v_j\alpha_j,
 \qquad T=M_{JJ}-M_{JI}B^{-1}M_{IJ}.
$$
Here $\alpha_i$ are the original tame lifts. The obstruction of $\gamma(v)$ in row $p$ is $(My(v))_p$. It vanishes on $I$ by construction and equals $(Tv)_p$ on $J$. For any $h$ with $v_h\ne0$,
$$
 Tv=0\quad\Longleftrightarrow\quad
 \sum_{j\in J}M_{pj}v_j+\sum_{i\in I}M_{pi}c_i=0
 \quad(p\in J\setminus\{h\})
 \quad\Longleftrightarrow\quad My(v)=0.
$$
Indeed $v^tTv=0$ recovers the omitted row $h$. Then $s_A^tMy(v)=s_B^tMy(v)=0$ recover the two rows on $O$. Conversely subtract $x_{o_A}s_A+x_{o_B}s_B$ from any $x\in\ker M$ to obtain its unique representative $y(v)$ modulo the sections. Thus $\ker T$ identifies with the quotient of $\ker M$ by the two sections, including when $k=0$.

Independent row scalings preserve these zero tests. With a new column basis the direction must be transformed inversely. If only GP matrix entries are available, rescale the rows to alternation before forming scalar pairings below. This is possible since independent row and column scalings of an alternating matrix can be made congruent scalings by modifying just the rows.

## A linear correlation identity

Let $L=(3^{\dim\ker T}-1)/2$ and $P_k=(3^k-1)/2$. For $k\ge2$ let $N_k=P_k P_{k-1}/4$ count vector planes (two-dimensional subspaces). Let $H$ count planes on which the alternating pairing vanishes. For any basis $v,w$ of a plane this is the linear test
$$
 w^tTv=w^t M_{JJ}v-w^tM_{JI}B^{-1}M_{IJ}v=0.
$$
It is linear in the corrected entries, with no independence of the correction and raw terms assumed. Then
$$
 3^{k-1} L=P_k+4(3H-N_k).
$$
To prove it, fix a line $\langle v\rangle$ and sum the three-valued additive character $\exp(2\pi i w^tTv/3)$ over $w$ modulo this line. Orthogonality gives $3^{k-1}$ if the direction survives and zero otherwise. The zero class contributes one. The two nonzero multiples of each quotient direction contribute two or minus one according as their plane is isotropic or not. Summing counts each plane through its four lines. For $k=0,1$ the line counts are zero and one directly.

Thus at fixed order the departure from the uniform benchmark $P_k/3^{k-1}$ is exactly
$$
 \frac4{3^{k-1}}\sum_U(3\Pr[U\text{ isotropic}]-1).
$$
Only an upper bound for this signed sum is needed. Average on the same fractions that pass the small-block and support conditions, with the same order, split and omission rule. In a mixture weight the formula by the actual order frequencies and add $3\Pr(k\text{ odd})$ for the [C14.164 penalty](../family22/README.md#summation-and-the-missing-inequality). The fixed-history prime law gives no such conditional estimates.

## Orders two and four

* At order two, $L=4\mathbf1_{T_{12}=0}$. Only one corrected entry is involved, but its two terms must be compared on the same inputs.
* At order four write the six upper entries as $a,b,c,d,e,f$ in lexicographic order. The Pfaffian is $af-be+cd$. Then $L=4\mathbf1_{af-be+cd=0}+36\mathbf1_{T=0}$. Equivalently, $H$ is 40, 49 or 130 at rank four, two or zero. The condition $\mathbb E L<4$ amounts to $\mathbb E H<49$, or $\Pr(af-be+cd\ne0)>9\Pr(T=0)$.

The 130 tests have coefficients $v_iw_j-v_jw_i$ up to sign. Their projective representatives are exactly the nonzero six-tuples with Pfaffian zero up to scale, since a nonzero alternating bivector with that relation has rank two and splits as a wedge. There are $6,24,32,12,48,8$ tests using respectively one through six entries. For a fixed direction the three row equations can be strongly correlated. For the total mean even full knowledge of every five-entry marginal may fail.

Indeed let $X=(a,b,c,d,e,f)$ be uniform on a slice $X\cdot(1,1,1,1,2,1)=t$. Every five entries are uniform because the missing coefficient is nonzero. Only this plane test has a forced value. All other plane tests are uniform by linear independence. The means for $t=0,1$ are $16/9,4/3$. Mix each law with mass $1/16$ at the zero matrix, keeping $15/16$ of the original law. Every proper marginal still agrees, but the means are $25/6$ and $15/4$. This finite example concerns information needed to infer the bound, without asserting either law for arithmetic matrices.

## Replay

Run `sh research/chapter14/rank23/check.sh /tmp/witt14gp/gp` at the repository root with PARI/GP 2.19.1 and Python 3.9 or later. The [GP script](lines.gp) takes every order-two and order-four row in the [C14.164 ledger](../family22/panel.txt) in file order. It checks factorizations, recomputes $M$ and tests all 1712 directions by original rows, full kernels and elimination. Each [output row](panel.txt) gives order, nullity, successful lines grouped by number of nonzero coordinates, and the alternating matrix. The [independent enumeration](count.py) checks all three and 729 alternating matrices respectively, the five-entry marginals, and the panel counts.

| Order | Inputs | Total lines surviving | Mean | Isotropic plane hits / tests |
|---:|---:|---:|---:|---:|
| 2 | 28 | 36 | 36/28 | 9/28 |
| 4 | 40 | 40 | 1 | 1690/5200 |

The [report](report.txt) also groups tests by coefficient support. These are fixed-window controls. The two [repeated-power checks](repeated.txt) are separate C14.114 examples. They reconstruct radical vectors of the required section supports and normalize every kernel direction modulo them. At $47^3$ the coordinate vanishes, at $59^2$ it survives. Deleting 47 with any B prime costs two ranks in one example and zero in the other. Every guaranteed deletion preserves rank. The section identification itself uses the arithmetic comparison, outside this finite check and Lean.
