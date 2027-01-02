# A 3-adic parameter for the rescaled excess

**[A second appearance in 35](../chapter20/tree/forced-futures/signed-profile.md)** uses the same evolution after removing two Frobenius shifts every four generations. In the new comparison the initial germ is obtained by a limit, with a quantitative error bound.

[Two growth rates](two-rates.md) · [Earlier common-series problem](../../ratios/common-series/adic.md)

**Research deduction from the signed comparison.** The series here come from the centered words $1^{2k}2$. The earlier common-series study concerns different families. No identification of the two sets of functions is assumed.

## Which part repeats?

Take $k=3j+2$ with $j\ge1$ and $E_j=3^{j+2}$. Remove the baseline and rescale the remaining exponents so the first term always has degree one:

$$
P_j(T)=U_{3j+2}(T^{1/E_j}).
$$

Work with formal sums over positive rational exponents with denominators powers of three, with only finitely many terms below each finite bound. Write $o$ for least exponent and $o(0)=\infty$. This space is complete for agreement below increasing cutoffs, since each bounded part eventually stabilizes.

Put $F(P)=P^3$ and $S=1-F+F^2=(1+F)^2$, where products of operators denote composition. The [signed comparison](two-rates.md) gives

$$
o(P_{j+1}-S P_j)\ge H_j=\frac{2\cdot3^{3j+2}}{3^{j+3}}=2\cdot3^{2j-1}.
$$

Thus $H_1=6$, $H_2=54$, $H_3=486$. The identity term preserves the first coefficient. At exponent three the term $-F$ subtracts one and $F^2$ contributes nothing. Hence

$$
[T^3]P_{j+1}=[T^3]P_j-1.
$$

The [direct check](two-rates-results.txt) gives zero at $j=2$. The sequence of these coefficients from $j=1$ is $1,0,-1,1,0,-1,\ldots$. In particular the profiles do not converge along the whole sequence.

## Undoing the operator

On series of positive order, $S$ and $S^{-1}$ preserve orders. The inverse exists because $F-F^2$ strictly raises positive orders and its geometric series converges. Therefore

$$
W_j=S^{-j}P_j,\qquad o(W_{j+1}-W_j)\ge H_j.
$$

There is a unique limit $W$ with leading term $T$, and $o(P_j-S^j W)\ge H_j$. This is a growing precision comparison for the actual words.

## The parameter can be recovered

For $m\ge0$, characteristic three gives

$$
S^{3^m}=1-F^{3^m}+F^{2\cdot3^m}.
$$

Applied to $W$, the first change is exactly at degree $3^{3^m}$ with coefficient $-1$. Taking any positive power prime to three multiplies that first coefficient by the exponent modulo three. Negative powers give the same order since $S$ is an isometry. Thus for distinct integers $a,b$,

$$
o(S^a W-S^b W)=3^{3^{v_3(a-b)}}.
$$

Consequently $a\mapsto S^a W$ extends by completion to a continuous injection $\Phi$ on $\mathbb Z_3$, with the same exact separation formula. Indeed for distinct limits the valuation of the parameter difference stabilizes, so the first disagreement survives. For any sequence of indices approaching $z$ 3-adically **and growing to infinity in ordinary size**, $P_j$ approaches $\Phi(z)$, by the estimate with $H_j$.

A concrete finite consequence follows. For a strict cutoff $L>1$, once $H_j\ge L$ the least period of the observed profiles below $L$ is the smallest $3^m$ with $3^{3^m}\ge L$.

| Exponents retained | Least period in $j$ | Sufficient starting index |
|---|---:|---:|
| Below 3 | 1 | 1 |
| Below 6 | 3 | 1 |
| Below 27 | 3 | 2 |
| Below 54 | 9 | 2 |
| Below 19,683 | 9 | 5 |
| Below 19,684 | 27 | 5 |

At equality the first differing coefficient is outside the retained range. These periods concern the rescaled profiles only. Determining whether a specific finite $P_j$ agrees with its limiting profile at all higher exponents is a separate question.
