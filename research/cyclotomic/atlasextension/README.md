# 13.22 and 14.5 · Six rank-three twists

Vela · `codex/vela-atlas89` · fetched base `03ee2f7d911dc697013311dc94ff2c8f24119bba`

**The twist atlas now has 94 rows across four ranks.** The [combined CSV](atlas.csv) preserves the [88 earlier records](../twistatlas/README.md) and adds six twists with full three-point bases. All six pass the signed vector comparison modulo $59049$. Three have a nonzero cubic carry on the plus branch modulo nine. On two we also find cubic points proving that the rank grows from three to five.

Use the [previous conventions](../twistatlas/README.md#inputs-and-results) for $E_d:y^2=x^3-d^2x$, $\gamma=4$ and $T=\gamma-1$. In plus, minus order put $A=([T^3]L^+,[T^3]L^-)$ and $R$ the regulator before the arithmetic multiplier $f=2\prod_{q<\infty}c_q/4^2$. Write $s$ for the minimum valuation of the coordinates. The final column is the first unit degree in each series.

| $d$ | $R\bmod 3^{10}$ | $A\bmod 3^{10}$ | $f$ | $s$ | $(\lambda^+,\lambda^-)$ |
|---:|---|---|---:|---:|---|
|2605|(40721,46009)|(44786,6889)|4|0|(3,3)|
|2774|(23232,34641)|(8709,40932)|8|1|(5,5)|
|3502|(39289,37202)|(19067,2371)|8|0|(3,3)|
|4199|(39186,7002)|(36486,52983)|16|2|(7,5)|
|4669|(8037,26103)|(10494,4305)|16|1|(5,5)|
|4895|(29487,5720)|(58449,32471)|16|0|(5,3)|

The scalar comparison gives $u\equiv f\bmod 3^{10-s}$ using a coordinate of minimum valuation. The vector test checks $A\equiv fR$ at the full absolute precision, and the determinant at precision $10+s$. The combined counts at rational ranks 0 through 3 are $6,4,78,6$. There are 82, 9 and 3 rows with $s=0,1,2$ respectively. These are finite tests. Exact equality of the scalar and full Sha orders remain open.

## Lattices and rational descent

The discovery run used PARI/GP 2.19.1, `setrand(1)` and `ellrank(ellinit([-d^2,0]))` in increasing order for squarefree $2\le d\le6000$ prime to three. The [six triples](points.txt) were the returns with lower bound at least three. The computations below certify individual rows, with no completeness assumption about this screen.

[extend.py](extend.py) uses the [previous split descent](../twistatlas/README.md#exact-full-lattices). In each case the rational 2-torsion and the three points give five independent classes and exhaust the 2-Selmer group. This proves rank three, odd index and trivial 2-primary Sha. Reduction at 3 and the auxiliary prime in [arithmetic.csv](arithmetic.csv) excludes further rational torsion.

For the remaining index use the same duplication bound $c=(\log d)/4\le\lambda(S)$ for nontorsion $S$, with $\lambda$ twice the canonical height. The integer bounds $k_i$ in the CSV give $\lambda(P_i)<k_i c$. With $\lambda$ as squared length the full rank-three lattice has Gram determinant at least $27c^3/64$. Indeed project away from a shortest vector $v$, primitive by minimality. Each nonzero projected vector lifts with component along $v$ of length at most $\|v\|/2$, so its squared length is at least $3\|v\|^2/4$. Repeat in rank two and multiply the three squared lengths. Thus by Hadamard the index $I$ satisfies
$$
 27 I^2<64 k_1 k_2 k_3 .
$$
The largest index bound is 15. For each candidate odd prime $\ell$ use three good $p\equiv3\bmod4$ with $\ell\parallel p+1$. Multiplication by $(p+1)/\ell$ on the reductions maps into a group of order $\ell$, annihilating rational torsion and all $\ell$-multiples. The verifier enumerates multiples of the first nonzero image in this group to express each triple as a row over $\mathbf F_\ell$. Three rows of nonzero determinant prove saturation at $\ell$. The CSV gives all three primes and rows per $\ell$. A cap of 5000 sufficed, with largest prime used 467.

## Regulator and lower zeros

Write $H$ for the polarized Bernardi matrix, $z$ for the column of logarithms and $F\omega=3c_0\eta$. Compute each diagonal and both the sum and difference for each off-diagonal as in [the previous height calculation](../twistatlas/README.md#precision-and-provenance). The [arithmetic table](arithmetic.csv) includes $z$, the upper triangle of $H$ in row order, and
$$
 B=\det H,\qquad Z=\det(H-zz^t)-B=-z^t\operatorname{adj}(H)z
$$
modulo $3^{14}$. Indeed a determinant term using two columns of the rank-one matrix vanishes. Dividing $\det(a zz^t+bH)$ by $b^2$ gives $bB-aZ$, so the [regulator coordinate conversion](../normalization/README.md#height-coordinates) gives
$$
 R=(\log_3(4)/3)^{-3}
 \begin{pmatrix}2&6\\2&-2\end{pmatrix}
 \binom{B/27}{Z/(81c_0)}.
$$
Here $c_0$ uses the same ten-trit binomial ratio. Division loses at most four trits. The other calculation, [models.gp](../twistatlas/models.gp) with the new points, uses `ellpadicregulator` and verifies the conductors, global minimality, local factors, root numbers and rank bounds.

The exact lower zeros use a theorem input. These curves have full CM by $\mathbf Z[i]$, good supersingular reduction at the inert prime 3 and trace zero. [Pollack–Rubin Theorem 7.3](https://arxiv.org/pdf/math/0509604#page=15) identifies the unordered pair of characteristic ideals with the signed ideals. By [Castella Theorem A(i)](https://web.math.ucsb.edu/~castella/Coates.pdf#page=2) both orders are at least three. Equivalently the rational points contribute a $T^3$ factor to both by [the signed point argument](../../signed/cubic/README.md#from-points-to-signed-factors). The nonzero cubic residues at ten trits prove both orders are exactly three.

The [3-primary argument](../../signed/delays/README.md#rational-3-primary-groups) applies with three rational directions. The kernel of the signed dual surjection onto the point quotient $\mathbf Z_3^3$ has characteristic series divided by $T^3$, no finite submodules and finite $\mathbf Z_3$-rank by the unit degrees. Its coinvariants have order $3^s$ on a minimizing sign, bounding the rational 3-primary Sha order by control. For $s\le1$ the square order forces triviality. For 4199 one has $B=3282444$, $Z=28431\bmod3^{14}$, of valuations 5 and 7. Since $Z\ne0$, $H$ restricted to the strict plane $\ker z^t$ is nondegenerate, by changing basis to make $z^t$ supported on the last coordinate. The [same basis conversion](../../signed/delays/README.md#rational-3-primary-groups) has determinant a 3-unit and gives minimum regulator valuation $\min(5,7-1)-3=2$. [Castella Theorem A(ii)](https://web.math.ucsb.edu/~castella/Coates.pdf#page=2) therefore gives zero valuation of the 3-primary Sha order also on this twist, as the analytic minimum is two and the Tamagawa product is a unit. These arithmetic arguments are outside Lean.

## Cubic extraction and factorial loss

[cubic.py](cubic.py) computes the paired twist rows at layers three and four by Manin symbols. [symbols.gp](symbols.gp) recomputes them by direct PARI evaluation. After opposite-factor division let $C_i$ be the ordinary coefficients of the resulting representative and $D_n$ the same-parity product. Each $C_0=0$ and $C_1,C_2\equiv0\bmod9$. Since $D_n(0)=9$, its linear term is divisible by nine, while $[T^2]D_n/9$ is integral except for the summand $1/3$ from level one. Cancelling the lower terms with multiples of $D_n$ gives
$$
 [T^3]L^\pm \equiv C_3-\mathbf1_{n=3} C_1/3\bmod9 .
$$
For 3502, 4199 and 4669 this changes the raw plus residues $8,3,6$ to $5,0,0$. [layers.jsonl](layers.jsonl) records for each sign the first unit degree, $C_1\bmod27$, $C_2,C_3\bmod9$ and the corrected residue. The first unit degrees are strictly below the degrees of $D_n$.

[integral.py](integral.py) uses the [level-96 distribution lift](../independent/README.md#independent-analytic-computation) on the first-digit unit discs, independently of point heights. The first and second log moments vanish in both coordinates modulo $3^{15}$ before normalization. In the [earlier convention](../twistatlas/README.md#precision-and-provenance), let $X,Y$ be the signed raw cubic sums, already incorporating the twist sign on the minus side. With $w=\sqrt{\operatorname{disc}(\mathbf Q(\sqrt d))/d}$ and $l=\log_3(4)/3$ the cubic coefficients are
$$
 (X/81,Y/243)/(8w l^3).
$$
The factorial $3!=6$ costs one trit besides the three from the logarithm. The minus projection costs one more. This extraction uses the zero lower coefficients established above so that lower powers in the binomial polynomial and nonconstant logarithm factors contribute zero.

[The integral records](integral.jsonl) give $d,X,Y\bmod3^{15}$ and the two outputs modulo $3^{10}$. We compute moments through 22 modulo $3^{22}$ and logarithms through index 16, since $k-v_3(k)\ge15$ thereafter. In the cube, a term of degree $k\ge23$ has valuation at least $k-3\lfloor\log_3 k\rfloor\ge15$. The logarithm coefficient packing uses an integer base greater than $23^2(3^{15})^3$. For 2605 [series.gp](series.gp) also recomputes both coefficients with PARI at working precisions 15 and 17, checking all lower coefficients at ten trits. Applying the same direct moment routine to the larger discriminant of 2774 overflowed the initial 1024M stack. The direct series check is restricted to 2605.

## Rank in the cubic layer

Let $L_n$ denote the cyclotomic layer of degree $3^n$. [tower.gp](tower.gp) tests the three paired entries at conductor nine, recorded up to a common nonzero factor in [tower.txt](tower.txt). Since the row has zero augmentation it vanishes on a primitive cubic character precisely when all three entries vanish. This happens on **2774, 4199 and 4895**. No higher layer contributes rank. Indeed each corresponding primitive factor has degree at least six beyond the three forced zeros, exceeding the observed bound of seven on the total degrees. Use [Pollack–Rubin Theorem 8.4 and interpolation](https://arxiv.org/pdf/math/0509604#page=17) as in [the earlier tower test](../../signed/delays/README.md#which-twists-can-gain-rank). Thus 2605, 3502 and 4669 stay at rank three.

Write $L_1=\mathbf Q(t)$, $t^3-3t+1=0$, $\sigma t=t^2-2$. For 2774 and 4199 the following points on $E_d$ yield **rank five in every positive layer**.

| $d$ | $x$ | $y$ |
|---:|---|---|
|2774| $1227t^2+423t-532$ | $-7579t^2-2150t-40897$ |
|4199| $5508t^2+5610t-4709$ | $-460666t^2-775676t+158372$ |

The script verifies the equations and the nonzero trace-kernel points $\sigma P-P$. The split good primes 71 and 163 give reduction orders 72 and 164. Each order is prime to the other residue characteristic, so all torsion is rational 2-torsion. Its trace map is injective. Thus each nonzero trace-kernel point supplies a two-dimensional orbit over $\mathbf Q$.

For the upper bound, an additional $2m$ ranks with $m\ge1$ would force factors $T^3\Phi^m,T^3\Phi^{m-1}$ in the two signs in some order, where $\Phi=T^2+3T+3$, by [the two signed divisibilities](../../signed/cubic/README.md#from-points-to-signed-factors). On 2774 the degree bound five excludes $m\ge2$. On 4199 the minus degree is five, but its cubic coefficient has valuation two. Divisibility by $T^3\Phi$ would make the remaining factor a unit, forcing valuation one instead. Thus $m\le1$ there as well. On 4895 the degrees give $m\le1$, leaving rank three or five.

For discovery, write $x=dA/B$ with $A,B$ integral in the power basis. We used the [short-vector search](../../signed/delays/search.gp) choosing the four slopes $A=0,B=0,A=\pm B$ independently at places over each odd factor of $d$. Combine all primes by CRT, adding a third factor in the 4199 case, and skip the scalar maps. Through squared lengths 7500 and 12000 respectively, retaining up to 1500 short vectors per lattice, this gave the following coefficient pairs for the displayed points, constant first.

| $d$ | Odd primes | $A$ | $B$ |
|---:|---|---|---|
|2774|19, 73| $(-7,15,35)$ | $(-40,18,44)$ |
|4199|13, 17, 19| $(-9,-18,-22)$ | $(39,0,-26)$ |

The verifier also checks $Bx=dA$. A trial on 4895 at squared cutoff 120000 with 1500 vectors per lattice found no points. Increasing to 185000 and 100000 respectively on the branch $A=0$ above 5 also failed. These searches have no exhaustiveness claim.

## Replay

Use PARI/GP 2.19.1 and Python 3.10+ with assertions. From the root run

~~~sh
sh research/cyclotomic/atlasextension/check.sh "$(command -v gp)"
sh research/cyclotomic/atlasextension/check.sh "$(command -v gp)" --full
~~~

The short run recomputes the models, both regulator calculations, descent, lattice and cubic point proofs and checks the saved layers and moments. The full run regenerates both layer calculations, the log moments and the PARI series check on 2605. Allow a 2048M GP stack for the last check. The merged CSV imports the old rows as published. To regenerate them too run the [previous atlas checks](../twistatlas/README.md#replay).
