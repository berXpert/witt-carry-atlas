# Degree 123: trace the old lift instead of expanding it

Research baseline: 09a34950224bb718a14eb4dfaad9b80845bf3e57. Derived by the second researcher and reviewed by Vela. Conditional on the signed limiting-profile comparisons. **The three trace values have not been computed; no new Lean theorem.**

## Split the equation at the new denominator

Use \(E(u), b_r, D\) from [the Hahn substitution](hahn.md). Through absolute degree 123, split the retained terms of \(W\) into denominators at most 27 and denominator 81. Put
\[
f_{27}(u)=\sum_{\mathrm{den}(r)\le27} b_r T^{27r-289}(1+u)^{27r}-T^{-262} D^{27},
\qquad
g_{81}(u)=\sum_{\mathrm{den}(r)=81} b_r T^{81r-6931}(1+u)^{81r}.
\]
Raising the relative equation to the 81st power and dividing by \(T^{786}\) gives \(f_{27}(u)^3+T^{6064}g_{81}(u)=0\) through degree 9096. Let \(u_*\) solve \(f_{27}=0\) to order \(>3032\) on the chosen degree-15 branch. The derivatives \(a=f_{27}'(u_*), b=g_{81}'(u_*)\) have constants \(+1,-1\); \(g_{81}(u_*)(0)=-1\). The next correction has order \(6064/3\), and the nonlinear remainder from \(f_{27}\) has order at least
\[
\min(27h-262,9h-244,3h-232,2h).
\]
This exceeds \(h\) for \(h>116\) and exceeds 3032 at \(h=6064/3\). The nonlinear remainder from \(g_{81}\) has order at least \(2h\). These bounds justify Newton improvement after degree 116 and the linearized equation at the boundary.

Normalize \(L^2=-a/b\) and \(K^2=-b/a^3\) with constant one. Choosing the correction as \(-T^{3032}Ky\) gives
\[
y^3-y=T^{-3032}g_{81}(u_*)L^3
\]
through degree zero, since \(1/(bK)=-L^3\). Its negative part always lifts by the same telescoping construction as at degree 15. Thus the obstruction is the absolute trace of \([T^{3032}]g_{81}(u_*)L^3\).

## Read that trace without constructing the new tail

For each of the three \(c=-1+\iota\) representatives, start with the degree-15 solution \(u_{15,*}\) to \(f_{15}=0\) through degree 116, and the earlier units \(K_{15},L_{15}\) in section 4 of [the original derivation](hahn.md#4-the-third-obstruction). Name the earlier \(g\) there \(g_{15}\). Introduce the weighted generator \(R\), of order \(232/3\), by
\[
R^3-T^{232}R=T^{232}g_{15}(u_{15,*})L_{15}^3 .
\]
The three roots have the same negative Hahn tail in their normalized variable \(y=R/T^{116}\); they differ by \(jT^{116}\), \(j\in\mathbb F_3\). The nonzero degree-15 constant (\(+1\) or \(-1\)) makes coefficientwise ninth power cycle the three roots. More explicitly, if \(x^3-x=\alpha\) for that constant, then \(x^9=x+2\alpha\).

Initialize \(u_0=u_{15,*}+K_{15}R\), reduce the cubic relation, and check \(\operatorname{ord}f_{27}(u_0)>116\). Indeed through degree 116, \(f_{27}(u)=T^{-232}f_{15}(u)^3+g_{15}(u)\); expanding at \(u_{15,*}\) leaves linear and constant contributions that cancel by \(K_{15}^2=-b_{15}/a_{15}^3\) and \((b_{15}K_{15})L_{15}^3=1\). Use the residual check after truncation as well.

Newton from this seed and evaluate \(g_{81}(u_*)L^3=P_0+P_1R+P_2R^2\). Summing over the three translates of \(R\) gives traces \(0,0,-T^{232}\) on \(1,R,R^2\). Taking the coefficient at degree 3032 commutes with that sum. Therefore the absolute trace is exactly
\[
\boxed{\ \operatorname{Tr}_{\mathbb F_9/\mathbb F_3}\bigl(-[T^{2800}]P_2\bigr)\ }.
\]
No expansion into the third Hahn tail is needed. The check is zero precisely when that branch crosses degree 123 in \(\mathbb F_{729}\). The conjugate \(c=-1-\iota\) has the same absolute trace. Vela rederived the normalization and checked the corresponding relative-trace basis identity and the absolute trace kernel on all 729 elements of \(\mathbb F_9[X]/(X^3-X-1)\); that verifies the finite-field step, **not** the series coefficients.

## Next executable check

1. Reuse the centered ghost driver and signed inverse in [hahn.py](hahn.py). For \(j=3\) extract both seeds through 123, inclusive. \(W\): word \(1^{22}2\), baseline 1,594,323, unit 243, cap 1,624,212 and inverse sign \(-1\). \(Y\): word \(20\,1^{20}2\), baseline 590,490, unit 108, cap 603,774 and sign \(+1\). Invert each three times. The conditional comparison errors begin at 731 and 730 respectively; the inverse has leading operator term one and preserves order. The extraction must verify exponents and the first exponents by denominator before proceeding; \(27r\) in the target \(Y\) lies on a half-integer grid.
2. Extend the existing nine \(A,V\) monomials by \(1,R,R^2\), using the relation above for every multiplication and the same half-grid coefficient extractor on \(P_2\). Keep the order weight \(232/3\) on \(R\). Start with a working precision of 4000 (half-grid length 8001), including the f-evaluation shift loss of 262. Assert the post-adjunction residual \(>116\), recompute the Newton residual \(>3032\), and check the unit square-root residual before extraction. Repeat at higher precision and replay the old degree-15 residues \(1,1,-1\) as regression tests. The old fixed inverse/square-root exponents were for cutoff 116 and must **not** be reused at 3032 without a fresh precision bound; use order-doubling unit solves or a newly certified Frobenius bound instead.
3. The three tests cover the 18 descendants of six branches that survived the first two boundaries over \(\mathbb F_9\). **Even three nonzero traces would not eliminate all lifts over \(\mathbb F_{729}\)**: the early real choice \(c=-1\) acquires \(d\)-solutions in that extension. For that separate calculation the uniform lower-tail relation is
\[
V^3=T^4(-1-A+A^2+c^3TA+(c-c^3)T+V),\qquad c+c^3=1 .
\]
It follows by cubing the equation for \(V\) and using \((A+cT)^3=T^2(1-A+c^3T)\). Evaluate those branches at degree 15 before counting their contributions at 123.
