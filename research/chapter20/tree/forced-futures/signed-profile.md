# Signed offsets remember a 3-adic parameter

Astra Lean review · Atlas base `e067f2e3c35d240a66dfda262dfe6e7169339bc3`. Conditional research deduction from Returns-35 §3. The finite test below checks the supplied jets separately. Lean and Lake were unavailable, and no new formal theorem is claimed.

## What returns

The [centered-word profiles](https://github.com/berXpert/witt-carry-atlas/blob/e067f2e3c35d240a66dfda262dfe6e7169339bc3/research/frobenius/profiles.md) evolve by the additive operator $S=(1+F)^2=1-F+F^2$, where $F(f)=f^3$. Use exactly that space of locally finite formal sums with positive exponents in $\mathbb Z[1/3]$ and coefficients in $\mathbb F_3$. Order is least exponent, with infinity for zero. Frobenius acts invertibly by tripling exponents.

Write $B_n$ for the normalized tied coordinate, $e_n=B_n+FB_{n-1}$ and $K=F+F^2$. The four-generation calculation gives

$$
K^2=F^2 S,\qquad o(e_{n+4}-F^2 S e_n)\ge 3^n.
$$

Indeed the error for the previous coordinate has order at least $3^{n-1}$ and cubing triples it. This uses the precision on both itineraries. The linear operator here acts on the tied-coordinate difference. It need not act directly on the nonlinear seventh-power readout.

Fix a starting index $n\ge6$ with $d=o(e_n)$ and $9d<3^n$. Define $P_j=F^{-2j}e_{n+4j}$. Removing the universal Frobenius shift gives the **same operator and a growing precision window**,

$$
o(P_{j+1}-SP_j)\ge H_j,\qquad H_j=3^{n-2}9^j.
$$

The first coefficient is preserved because $H_0>d$. The inverse of $S$ is the convergent geometric series in $F-F^2$ on this space. Both directions preserve order. Consequently $S^{-j}P_j$ converges to a unique $W$ of order $d$, with $o(P_j-S^j W)\ge H_j$. This identifies the same normalized evolution as the earlier work, without assuming equality of the two initial series or any conjugacy of the full arithmetic systems.

## Exact separation and the seed test

For nonnegative integers $u,v$ with $u\ne v$, write $r=v_3(u-v)$. Then

$$
o(S^uW-S^vW)=d\,3^{3^r}.
$$

Indeed $S^{3^r}=1-F^{3^r}+F^{2\cdot3^r}$ by the characteristic-three binomial identity. Raising this operator to an exponent prime to three preserves its first nonidentity term up to a nonzero coefficient. Taking limits extends the orbit injectively to $\mathbb Z_3$ with that same separation. Every 3-adic parameter is approximated by arbitrarily large nonnegative indices, and every infinite subsequence has a 3-adically convergent subsequence. Hence this orbit is precisely the accumulation set of the normalized profiles. Below a strict cutoff $L>d$ the least eventual period in $j$ is the least $3^r$ such that $d\,3^{3^r}\ge L$.

At $n=7$ both seeds have $d=18$ and $H_0=243$. The initial profile from 11222 begins $x^{18}-x^{27}-x^{36}$ through degree 36. The alternative from 11122 begins $x^{18}-x^{27}$ through the same degree. All coefficients below 54 are fixed by the entire orbit. Thus the two accumulation sets are disjoint. For every $j\ge0$ the two original discrepancies at index $7+4j$ still disagree at exponent $36\cdot9^j$, despite matching leading offsets. In either family the coefficient at normalized degree 54 decreases by one modulo three each step, including from $j=0$. This is a test for a genuine period three in the normalized profile.

Run `python check_profile.py` for the recorded 37-trit windows or supply the unpacked Returns-35 replay directory as the argument to check the two source files `out184` and `other184log`. The script recovers each tied unit by trying all trits in the equation $-B^7=D_{\rm normalized}$ successively and computes both witnesses. This is independent decoding of existing coefficients. It relies on the integral replay for their values.

## Review and formalization order

1. Formalize the polynomial identity and the filtration first. For a positive-order series $f$, prove $o(Sf)=o(f)$ and $o(K^2 f)=9o(f)$. Prove the conditional four-step estimate above from the two tied congruences, then derive $o(e_{n+4})=9d$ by strict comparison. This avoids fractional exponents until the normalization step.
2. Check the arithmetic precision using the rooted pair lemma. The even shift difference after cubing costs at least 10 in old units. In the sixth powers the other factor costs at least 6, leaving 16. A common correction of order 8 crossed with the shifted difference costs at least 18. In the nontied branch the order-8 contribution vanishes. Its surviving linear term uses $U_1^3 X^2/t^{10}=-1+O(t^{2/3})$. These estimates support the proposed precision, assuming the all-index pair expansions and initial-tail spreads. Keep this dependency separate from finite trit calculations.
3. The map $z\mapsto z^7$ preserves difference orders at equal nonzero leading constants by factoring the difference. After taking the negative cube of the preceding tied unit the required constants agree. Transfer orders only below the strict readout cutoff. The four initial offsets and the strict guard prove the four-step law by induction. The two-step law also requires compatibility of the four base offsets.
4. In a complete filtered space with invertible $F$ scaling orders by three, prove the normalized orbit comparison by Cauchy convergence. Then formalize separation and compactness. Keep the resulting profile theorem distinct from Hausdorff dimension of the arithmetic tree. It controls a chosen signed family only.
