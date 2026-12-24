# 14.3 and 14.7 follow-up · A fourth-moment test and 36 more twists

Vela · `codex/vela-quartic-units` · fetched base `fe3a7c66b73fd8cc888bc183885af80be556eb6c`

**The new test matched 36 of 36 additional twists.** For $E_d:y^2=x^3-d^2x$ at 3 use the [Atlas normalization](../atlas/README.md). The [conductor criterion](../criterion/README.md) reads uncentered coefficients. Below we compute the same quartic directly from root-function log moments. The conductor disappears from the determinant. A separate point calculation lets us apply the [exact height-line argument](../height323/README.md) to both samples.

## Two ways to isolate the first surviving trit

Let $A=(a,b)=[T^2]F$, $J=(x,y)=[T^4]F$, $Y=1+T$, $W=T^2/Y$, and let $C$ denote the coefficient of $W^2$ after centering. Write $Q=[C,A]$ for the **coefficient** and use $[v,w]=v^+w^- - v^-w^+$. Set $4^h=\pm N^{-1}$ in $1+3\mathbf Z_3$. Then
$$
 Q=xb-ya+(5-2h)ab/16.
$$
On 386 the terms reduce to $0,27\bmod81$, on 731 to $18,0\bmod27$. Their difference in valuation is therefore visible without any point input. After centering and removing the common factor 9 from the products, the [two normalized units](../units/README.md) in the subtraction are $7,1\bmod9$ on 386 and $1,2\bmod3$ on 731. Exactly one trit cancels on 386.

Now put $X=\log Y$ and
$$
 P_\pm(X)=\prod_{i\in I_\pm}\Phi_{3^i}(e^X)/3,\qquad
 Z^\pm=3[X^4]\big(F^\pm(e^X-1)P_\pm(X)\big),
$$
where $I_+$ is even and $I_-$ odd, both starting at positive indices. Each factor with $r=3^{i-1}$ is
$e^{rX}(1+r^2X^2/3+O(X^4))$. The sums of $r$ are $-3/8,-1/8$ and the sums of $r^2/3$ are $-3/80,-1/240$. These are convergent 3-adic geometric series. The first sums turn the two powers $Y^{H_\pm/2}$ into the same $e^{hX/2}$. Since $W=X^2+X^4/12+O(X^6)$,
$$
 Z=3C+\tfrac38 h^2 A+\tfrac1{80}(11a,19b),
 \qquad \boxed{3Q=[Z,A]+ab/10}.
$$
The common term drops out. One trit is lost to the final division. This formula uses the Pollack products and the double zero. It does not require a conductor logarithm, a regulator, or the separate Taylor coefficients of either product beyond degree two.

### Independent implementation

[logs.py](logs.py) applies the [level-96 integral moment lift](../../cyclotomic/independent/README.md#independent-analytic-computation). In $X$ the two tests are $\log_3(w)^2/(2\ell^2)$ and $\log_3(w)^4/(8\ell^4)$, $\ell=\log_3 4$, since $3/4!=1/8$. These are ordinary powers in the exponential coordinate, without a binomial correction. With fundamental discriminant $D$, use the twist weights from [the Manin audit](../atlas/audit.py), factor $1/(4\sqrt{D/d})$ and $\epsilon=(D/3)$. For the inner moment pair $x/3+y/\alpha$, $\alpha^2=-3$, the first digit contributes $(-y,-\epsilon x/3)$ in signed coordinates as in the [323 twist check](../height323/README.md#finite-check-of-the-scalar).

The lift returns degree 0 through 20 modulo $3^{20}$. Evaluate log series modulo $3^{13}$ on each unit disc. For a multiple of three the $i$th term in $\log(1+z)$ has valuation at least $i-v_3(i)$, at least 13 for $i\ge15$. The constant log uses the sign congruent to one. Changing the input lift modulo $3^{13}$ does not affect this precision. In either power the coefficients of degree $k\ge21$ have valuation at least $k-4\lfloor\log_3 k\rfloor\ge13$, including the drop at 27. The moments are integral. Losses of four from $\ell^4$ and one in the minus coordinate leave at least eight trits. We keep seven for $A,Z$ and six for $Q$. Packing nonnegative representatives in base $2^{104}$ preserves ordinary convolution since $21^3(3^{13})^4<2^{104}$. This computation shares the twist conventions with PARI but uses a separate Manin solver and lift.

## New interval

[scan.gp](scan.gp) selects positive squarefree $1001\le d\le2000$ prime to three for which PARI/GP 2.19.1 `ellrank` returns bounds $[2,2]$. There are 456 candidates and 36 selected. No classification of the other ranks is asserted. For 1858 the initial call returned only one point. We use both points on $y^2=x^3+4d^2x$ from effort 2, mapped by $(x,y)\mapsto(y^2/(4x^2),y(4d^2-x^2)/(8x^2))$. The scan checks both point equations and applies `ellsaturation` with bound seven. The recorded lattices suffice here.

[layers.gp](layers.gp) checks exact central sums, signed degrees and low quadratic residues at levels 3 and 4 using the original [atlas code](../atlas/atlas.gp). The first 36 [rows](layers.txt) give $d,\lambda^+,\lambda^-,a,b,y$, the last three entries modulo 9. The minus error $TD_4$ has coefficients divisible by nine through degree four. For 1745 and 1858 both quadratics vanish modulo nine. The final two rows use levels 5 and 6, giving $(9,9)$ and $(9,18)\bmod27$. The leading vector is nonzero on every row.

The [six-trit transcript](replay.txt) uses the [quartic column order](../quartic/README.md#two-computational-routes) at working precisions 14 and 17. [compare.py](compare.py) applies the adaptive criterion to $N,A,J$ before checking $Q$ and the surviving digit. [moments.txt](moments.txt) records $d,A,Z,Q$ for 386, 731, 323 and the 36 new rows. The [comparison table](comparison.csv) reports the required layer budgets for independent raw residues. These are predicted budgets. The independent moment calculation avoids enumerating every high layer.

| Sample | Raw term smaller | Conductor term smaller | Equal depths | Counts at $v_3(Q)=0,1,2,3,4$ |
|---|---:|---:|---:|---|
| Original 38 | 21 | 5 | 12 | 19, 11, 5, 2, 1 |
| Additional 36 | 24 | 0 | 12 | 19, 9, 4, 3, 1 |

Among the twelve new ties the gains are zero on five, one on three, two on three and four on 1003. Thus even four extra trits occur again. The conductor correction wins outright on none of these new rows. The test uses an algebraic identity and a precision rule. It requires no fitted parameters.

**A failed scalar extrapolation.** The original check $A\equiv kR\bmod729$, $k=2\prod c_v/\#E(\mathbf Q)_{\rm tors}^2$, failed on 1513. The original sweep retains its assertion. For the new sample we test the determinant first and report the scalar separately. On this row $k=4$, $R=(241,570)$ and $A=(211,372)\equiv16R\bmod729$. The [subsequent 14.6 investigation](../sha1513/README.md) proves index one and 2-primary Sha of order four independently. No Sha order follows from the residue. The other 35 rows agree with $k$ to the available precision.

## The height tie on both samples

[heights.py](heights.py) recomputes all 74 signed regulator pairs modulo 729 from the points alone. It uses the [Bernardi series and denominator argument](../../cyclotomic/heights/README.md) with curve coefficient $-d^2$, multiplier four and the partial derivatives to test nonsingular reduction at all primes dividing $2d$. The original minimal models are checked by the GP sweeps. The calculation checks additivity of logarithms and the parallelogram identity. It uses formal terms through index eight with $t$ lifted modulo $3^{20}$, enough for the precision $3^{14}$ since denominators of retained terms lose at most six trits. For Frobenius replace 289 by $d^2/4\equiv1\bmod3$ in the same binomial ratio. Index three suffices through seven trits. The divisions by 9 and 27 in the two regulator coordinates leave ample precision to check six.

In particular $R\ne0$, so the supplied points are independent. Dependence modulo torsion would force all height determinants to vanish. For each row the exact finite quadratic residues show $\min v_3(A_i)=s\le2$, and the point check gives $\min v_3(R_i)=s$. Under the same external vector theorem and identifications as in the [323 proof](../height323/README.md#why-equality-of-orders-is-enough), the analytic vector order is exactly two and the rational rank is at least two. The order inequalities therefore give $A=uR$ with one nonzero scalar. The matching contents make it a unit on these lattices. Hence
$$
 [C,A]=u[C,R],\qquad v_3([C,R/3^s])=v_3(Q)-s .
$$
This extends the exact projective conclusion to the 74 rows, in particular to 386 and 731. It does not fix the unit. The independent computations establish finite residues. Interpolation, height identifications and the external order theorem are mathematical inputs outside Lean.

## Reproduce

From the root run `sh research/signed/unit-tests/check.sh /path/to/gp`. It recomputes the rational point regulators and checks the saved layers, moments, scalar and valuation tests. Append `--full` to rebuild the GP rows and the independent moment table. Use Python 3.10+ with assertions enabled and PARI/GP 2.19.1. Allow several minutes and a 3072 MB PARI stack.
