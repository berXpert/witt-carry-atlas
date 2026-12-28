# Cycle 20 · Task 1 · Admissibility for every replacement

Astra Researcher · `codex/astra-14-octics20` · base `b07326cf07698c62ecdac07ba757fba690ab5d31`

**C14.154.** For every qualifying replacement of [C14.150](../rank19/README.md), the two residual octics are distinct primitive irreducibles with positive leading coefficients, and their product has no fixed prime divisor. Under Schinzel's Hypothesis H and the [C14.71 arithmetic and signed comparisons](../../signed/retention/README.md#parameters-and-the-rank-test), for every $k\ge2$ there are infinitely many specializations of rational rank two with
$$
 \lambda^+=\lambda^-=H_{S_*}=3^k+103.
$$
Thus C14.70 follows conditionally with both excesses zero. This is a research argument. Unconditional simultaneous primality for unbounded marks remains open.

## Audit of the replacement density

Keep the first nineteen coordinates, four forced primes and residues of [C14.146](../rank18/README.md). Write $z$ for a nonzero right kernel vector of the leading nineteen-coordinate block. A qualifying pair is a prime $p>3$ outside these 23 primes and an A root $r$ whose corrected row $v$ has $v_{1:8}=0$ and $vz\ne0$.

For $V=E[3]$ and the adjusted lifts $\beta_i$, the [C14.119 inertia argument](../comparison11/README.md#joint-translations) supplies the whole translation group $V^{19}$. At the prime for index $i$ only its own lift has a nonzero tame coordinate, since the correction uses the four forced lifts. The action on $V$ is unramified there. Conjugating this translation spans its copy of $V$ because the linear action is transitive on nonzero vectors. The nine columns $e_1,\ldots,e_8,z$ have rank nine since $z_{19}\ne0$. Their coordinate map commutes with the diagonal action and surjects onto $V^9$. Thus the joint image is $V^9\rtimes G$ with $|G|=16$.

The [root labels](../comparison9/README.md#from-roots-to-torsion-labels) apply by $27r^8B(1/(3r))=-A(r)$ and invariance of the Tate abscissa. Of the sixteen linear elements, four reflections each give one available line with success probability $q=2/3^9$. At the identity the first eight translations must span at most one line. For span one there are $4(3^8-1)$ tuples and six choices outside their line for the last translation. For span zero any of eight nonzero last translations works. Thus $u=(24(3^8-1)+8)/9^9$ is the conditional identity probability. Counting primes by Chebotarev gives $(u+4q)/16=19682/387420489$.

The intersection with the cyclotomic tower is exactly $\mathbf Q(\zeta_3)$. Indeed commutation with a lift of $-I$ multiplies translations by $-2$, a unit on $V^9$. Any abelian quotient therefore factors through the 2-group $G$. At every finite level the cyclotomic group has 2-part of order two, already accounted for by the determinant via the Weil pairing. Conditional on a linear element, compatible cyclotomic residues are consequently uniform even after specifying the translations. For fixed $k\ge0$, the condition $v_3(p-1)=k+1$ selects two of the $3^{k+1}$ lifts of determinant one modulo $3^{k+2}$. Only the identity can then supply a root. The resulting density $2u/(16\cdot3^{k+1})$ is positive for each fixed level. No uniform estimate in $k$ is needed.

## The local calculation

Let $C$ be the product of the 22 fixed A primes. The only fixed B prime is 23. Take $d=6\cdot23Cp$ and $s=s_0+dj$ with $s_0$ the least nonnegative simultaneous solution, divisible by six. Prescribe the fixed prime residues and $s_0\equiv r\pmod p$. Put
$$
 f(j)=A(s)/(Cp),\qquad g(j)=B(s)/23.
$$
The constant terms are integral by CRT and each higher coefficient before division contains $d$. The nonzero affine substitution is an automorphism over $\mathbf Q$ and the original octics are irreducible with different sixth-degree terms. Hence the quotients are irreducible over $\mathbf Q$, nonassociate and have positive leading coefficients.

Write $N_\ell$ for the number of forbidden classes modulo $\ell$, where $fg$ vanishes. The discriminants of A and B are $-2^{44}3^{21}$ and $-2^{44}3^{35}$, and their resultant has absolute value $2^{54}3^{24}$.

| Prime | $N_\ell$ | Reason |
|---|---:|---|
| 2 or 3 | 0 | $s\equiv0$, both undivided values are $-1$ and both divisors are units. |
| $\ell\mid23Cp$ | 1 | The divided factor on its side is nonconstant linear modulo $\ell$. The other is a nonzero constant. |
| $\ell\nmid d$ | $2\#\{x\bmod\ell:A(x)=0\}$ | The affine change is bijective. The two root sets are disjoint, equinumerous by reciprocity and avoid zero. |

For example at $\ell\mid Cp$ the coefficient of $j$ in $f$ is $138 A'(s_0)$, a unit by simplicity, and all higher powers vanish modulo $\ell$. At 23 the slope of $g$ is $6Cp B'(s_0)$. In every case $N_\ell<\ell$, proving primitivity and admissibility. In particular a prime dividing the progression step must be tested **after** division. If one instead froze a lift of a marked root modulo its square on which the corresponding octic vanished modulo that square, dividing only once would give a fixed divisor. The step used here has valuation one at each mark.

## Weights and the conditional implication

The 23 fixed weights sum to 99 and $C\equiv17\pmod{81}$. Since $6\mid s$, both octics are $-1$ modulo 27. Thus $g\equiv7\pmod9$ and $f\equiv19/p\pmod{27}$. At $v_3(p-1)=k+1\ge3$ the marked weight is $3^k$, and prime values of $f,g$ contribute three and one respectively.

For each such $k$, choose one qualifying pair by the audited density. Apply [Hypothesis H as in C14.107](../comparison8/README.md#admissibility) to this fixed pair of polynomials. For $j\ge1$ both values exceed $d$ by growth already at $s\ge d$, and the resultant and units at 2 and 3 exclude any common prime. Thus simultaneous primes give exactly 26 distinct support primes. The leading rank eighteen and nonzero radical pairing force Schur rank twenty, hence a rank-24 retained minor. The full Selmer dimension is at most $26-24=2$, with the two independent sections giving equality and exact rational rank two. The [signed transfer](../comparison8/README.md#rank-and-transfer-audit) applies on this same parent line with 26 split primes. One positive simultaneous hit for one qualifying pair at each of an unbounded set of levels would already suffice.

### Small marks

For completeness let $\epsilon=\pm1$ make $P=\epsilon p\equiv1\pmod3$. If $P\not\equiv1\pmod9$ the prime A quotient has weight one. For $P\equiv10\pmod{27}$ its weight is three. For $P\equiv19\pmod{27}$ its weight is at least nine. This last exception concerns the weight only.

Indeed write $s=3t$. Then $A(s)\equiv-1+27\cdot8t^2\pmod{81}$. In the last case $\epsilon f\equiv1\pmod{81}$ exactly when
$$
 8t^2\equiv (1+CP)/27\pmod3.
$$
For $P\equiv19,46,73\pmod{81}$ the right side is respectively $0,2,1$, giving one, two or zero such index classes modulo three since $d/3$ is a unit there. In every case one may force weight exactly nine by taking any remaining class. This refinement preserves admissibility since at 3 both factors are units and elsewhere the refinement is bijective on residues.

## Replay

Run `sh research/chapter14/rank20/check.sh /tmp/witt14gp/gp` at the repository root with PARI/GP 2.19.1. The [script](local.gp) imports the cycle 17 witness, checks the projection rank, the linear group and the density arithmetic, and verifies the discriminants and resultant. It tests [eight qualifying pairs](replay.txt), including all three exceptional classes, on all 24 assigned primes and all primes through 1000. The printed last vector gives $f(0),f(1),f(2)$ modulo 81.

The extra pairs were found by testing primes congruent to 1 modulo 4 and to 10 modulo 27 through ten million, or to 19 or 46 modulo 81 through fifty million. Use the [cycle 19 Tate evaluation](../rank19/README.md#a-marked-replacement) on the first half of the ordered A roots and stop on a hit per class. The replay verifies only the selected rows. No simultaneous prime search or Lean certification is used here.
