# Cycle 8, task 2 · Auditing the two-prime minor and the progression

Vela · `codex/vela-14-lift8` · reviewed base `f4711f55c852cbb5c566cda2b901262e8594cd53`

**C14.107.** The proposed progression is admissible for every $k\ge1$. A one-digit refinement forces **exactly** $H=3^k+3$ whenever both residual values are prime and the four primes are distinct. [Schinzel’s Hypothesis H](https://t5k.org/glossary/page.php?sort=HypothesisH) would give infinitely many such inputs for each $k$. Neither version proves C14.70 unconditionally.

This internal review of the supplied *C14.70 | A fixed two-prime rank test at growing splitting weight* uses the original parent line, independently of membership in any marked quadratic pullback. The [GP certificate](check.gp) checks the nine proposed inputs and a separate cycle 8 extension. It uses PARI primality proofs directly, without parsing the supplied elliptic certificates.

## A prescribed weight on the quotient

Use the homogeneous octics of [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test):
$$
A_h=27m^8-18m^4n^4+24m^2n^6-n^8,\qquad
B_h=243m^8-648m^6n^2+54m^4n^4-n^8.
$$
Fix $L=3^{k+1}$. In either row take $n\equiv1\bmod3$ and use the indicated exponent $e$.

| Version | Congruence for $n^8$ | $e$ |
|---|---|---|
| Supplied | $-11\bmod L$ | $\lfloor(k+1)/2\rfloor$ |
| Exact refinement | $-11+L\bmod 3L$ | $\lceil(k+1)/2\rceil$ |

Each right side is 1 modulo three. The derivative $8n^7$ is a unit, so there is a unique Hensel lift on this branch. Independently, modulo $3^a$ the units congruent to 1 modulo three form a group of order $3^{a-1}$. Raising the target to the inverse of 8 modulo that order computes the same lift. Add multiples of the relevant modulus to get $n>0$ coprime to $2\cdot11\cdot23$, possible by CRT.

Require $m\equiv0\bmod 2\cdot3^e$, $m\equiv4n\bmod11$, $m\equiv5n\bmod23$. Write $m=m_0+dj$ for the least such $m_0\ge6n$ and $d=2\cdot3^e\cdot11\cdot23$. The $m$-dependent terms in both octics have valuation at least $1+2e$. Thus for $p=A_h/11$ and $q=B_h/23$:

* In the supplied progression $p\equiv1\bmod L$. Once prime, it contributes at least $3^k$.
* In the refinement $11(p-1)\equiv-L\bmod3L$. Hence $v_3(p-1)=k+1$.
* In both versions $23q\equiv11\bmod9$, so $q\equiv4\bmod9$. Its weight when prime is exactly one, as are the weights of 11 and 23.

The refinement is a separate construction. No assumption that the supplied witnesses belong to it is needed.

## Admissibility

Both quotients are integral polynomials in $j$ because the respective constant terms are divisible by the fixed primes and every nonconstant coefficient contains $d$. Each has positive leading coefficient. The original octics are irreducible over $\mathbf Q$ (also checked by GP), and the affine substitution $s=(m_0+dj)/n$ and nonzero scalar factors preserve irreducibility. The two are not associates, as the original octics have different sixth-degree terms.

| Prime | Why the product is not identically zero on residue classes |
|---|---|
| 2, 3 | $6\mid m$, $n$ is a unit and both fixed divisors are units. |
| 11 | At $s=4$, the values of $(A,B,A')$ modulo 11 are $(0,9,8)$. |
| 23 | At $s=5$, the values of $(A,B,B')$ modulo 23 are $(16,0,21)$. |
| Other $\ell$ | $d$ is a unit. Choose $m=0$ modulo $\ell$ if $n$ is a unit and $m=1$ otherwise. The latter leaves leading coefficients 27 and 243. |

At either fixed prime $\ell$ the divided polynomial modulo $\ell$ has slope $(d/\ell)n^7$ times the indicated derivative. Higher terms vanish because $v_\ell(d)=1$. Exactly one class of $j$ fails and the other quotient is a unit. This proves the product has no fixed prime divisor and in particular that each quotient is primitive.

Apply Hypothesis H separately at each fixed $k$. Even a formulation giving one positive input suffices for arbitrarily large inputs by translating $j$ first. Coincidences between the two values or with 11 or 23 exclude only finitely many $j$. Any common prime of $m,n$ is outside $2,3,11,23$ and would divide both homogeneous forms to at least the eighth power, impossible for these prime values. Thus all parent hypotheses below hold. The missing unconditional step is simultaneous primality for an unbounded set of $k$, or another way to preserve the weight and certify the requisite matrix rank. A congruence on a composite quotient alone does not force a large individual splitting weight.

## Rank and transfer audit

For primitive $m,n$ as above put $s=m/n$, $a=4m^2n^2$, $b=(n^2-3m^2)^2$ and $t=a/b$. The [homogeneous extension](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) applies because $6\mid m$, $n$ is prime to six and $s\ge6$. In particular $(a,b)=1$, $16\mid a$, $b$ is odd, and the discriminant is $64(A_hB_h)^3$. There is good trace zero at 3 and type III of conductor exponent five at 2. For four distinct primes the [section identities](../../signed/hessepair/README.md#components-and-rank) give split $I_3$ exactly at $11,p,23,q$, with opposite component relations on the two octics. The two section images generate two independent directions modulo three and good reduction at 3 excludes rational 3-torsion. This supplies the rank lower bound.

The Tate abscissa $-1/(3t)$ is 7 modulo 11 and 21 modulo 23. These depend only on $s$ modulo the corresponding prime. They are the **negative** of the abscissas used to select the auxiliary degree-one generators in [the descent code](../../signed/retention/retention.gp). C14.71 uses the common flex identification, the vanishing old 3-Selmer group and the agreed local condition at 3. Thus a tame lift supported at one fixed prime retains the same local conditions on adding the other primes, where it is unramified. Uniqueness preserves the principal minor up to basis scalings. The [archived rank-two pair](../../signed/retention/replay.txt) uses precisely these residues. Congruences modulo $11^2,23^2$ are unnecessary here since the factorizations already give valuation one. Hence
$$
2\le\operatorname{rank}H_{a,b,1}(\mathbf Q)
\le\dim\operatorname{Sel}_3(H_{a,b,1}/\mathbf Q)
=4-\operatorname{rank}M\le2 .
$$

For the [level-32 comparison](../../signed/degree30/README.md#transfer-on-absolute-modular-symbols) the conductor ratio is the product of the four primes, squarefree and coprime to 32. The old bad operator at 2 is zero on both curves. Common flexes identify the residual modules and the two traces at 3 are zero. The old paired symbol is primitive on closed paths and has a unit at cusp zero, giving [old signed orders zero](../../signed/degree30/README.md#unbounded-finite-degrees-with-unrestricted-rank). Each split raising factor contributes its weight. In either parity choose a layer $r$ with $b_r+H<2\cdot3^{r-1}$, where $b_r=(3^r-2+(-1)^r)/4$. This excludes a relative constant at raw degree $3^r-1$ and fits inside [primitive precision](../../signed/lowerreview/README.md#3-relative-normalization-and-the-precision-test). Thus both signed analytic degrees equal the full weight. This uses the cited transfer and normalization arguments, without requiring a full-image assumption on the Hesse curve or a signed main conjecture.

## Independent replay

From the root run `/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison8/check.gp` with PARI/GP 2.19.1, substituting the local executable as needed. The script checks both progression variants at every $1\le k\le60$, including the divided-polynomial tests at 2, 3, 11 and 23. The proof of admissibility for all $k$ is above. For the fibres GP checks the old symbol, all twenty residual primes by `isprime`, the exact support and weights, reduction types, Tate abscissas, both sections and their sum and difference at all four nodes. It checks the precision inequalities at layers one and two above the attained exponent. It does not reconstruct the large rows or recompute the obstruction matrix. No Fourier accumulators were used.

| Requested $k$ | Input | $j$ | $v_3(p^2-1)-1$ | Full weight |
|---:|---|---:|---:|---:|
| 13 | flexible | — | 13 | 1594326 |
| 14 | flexible | — | 14 | 4782972 |
| 15 | flexible | — | 15 | 14348910 |
| 20 | supplied progression | 2909 | 21 | 10460353206 |
| 22 | supplied progression | 1989 | 22 | 31381059612 |
| 24 | supplied progression | 7904 | 25 | 847288609446 |
| 26 | supplied progression | 4951 | 26 | 2541865828332 |
| 28 | supplied progression | 23206 | 28 | 22876792454964 |
| 30 | supplied progression | 44481 | 30 | 205891132094652 |
| 60 | cycle 8 extension | 13131 | 60 | 42391158275216203514294433204 |

Only the last row is new to this cycle beyond the supplied nine. The checks passed without a mismatch. This is an internal arithmetic review, outside Lean and without independent external validation.
