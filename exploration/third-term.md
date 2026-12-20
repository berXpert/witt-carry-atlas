# Can another term remove the factor of two?

[Two-position calculation](power-overlap.md) · [Reproduction script](third_term.py) · [Separate 06.2 handoff](06-2.md)

**Yes, for selected summands.** The first surviving degree of the pair was $2M$. A third summand removes it. Two further additions can remove the next two survivors. A sixth addition restores an earlier degree. This dependence on the selection is essential. The calculation is a paper derivation with exact finite checks, outside Lean.

## Which summands are selected?

Let $n=2k-2$, $M=3^k$, $T=t^{M/9}$. Take $x_0=1$, $U_0=t$, and $U_i=A(x_1\ldots x_{i-1})$. As in the [previous note](power-overlap.md), write
$$
 C_{i,j}=-\Delta_j\left(x_i,U_i^{3^{(n-i-j-2)/2}}\right).
$$
These are actual terms of the telescoping expansion when $n-i-j-2$ is even and nonnegative. We select **whole terms**, ordered here to test successive cancellations. This order is a choice of grouping, not a digit-reading algorithm. All signs and leading degrees in the table refer to the running sum.

| Added term | First surviving power of $T$ | Degree in $t$ | Sign |
|---|---:|---:|---:|
| $C_{0,2}$ | 9 | $M$ | +1 |
| $C_{1,5}$ | 18 | $2M$ | +1 |
| $C_{2,8}$ | 20 | $20M/9$ | +1 |
| $C_{7,11}$ | 21 | $7M/3$ | +1 |
| $C_{1,7}$ | 22 | $22M/9$ | +1 |
| $C_{0,4}$ | 21 | $7M/3$ | +1 |

The first three rows hold for $k\ge7$ and words beginning with 11 or 12. The full table holds for $k\ge11$ and words beginning with 1100121 or 1100122. At the smallest three-term instance $M=2187$, the survivor moves from 4374 to **4860**. The factor five appears because $4860=20\cdot243$.

## Derivation through degree 22 in T

Compare rational coefficients modulo $3\mathbb Z_{(3)}$. For the indicated prefixes set
$$
 Y=A(\emptyset)(T)=-T-T^2,\qquad Z=A(1)(T)=-T^2+O(T^3),\qquad
 V=A(110012)(T)=-T^{20}+O(T^{23}).
$$
Take integral lifts of these coefficients. The first two follow from the empty word and the small-word proofs. The last one is a finite ghost calculation, including zeros at degrees 21 and 22.

The finite scalar windows used here, after rescaling and substitution, give
$$
\begin{aligned}
 C_{0,2}&\equiv P(T)+T^{18}, & C_{1,5}&\equiv P(Y),\\
 C_{2,8}&\equiv Z^9, & C_{7,11}&\equiv V,\\
 C_{1,7}&\equiv Y^{21}, & C_{0,4}&\equiv T^{21},\\
 P(X)&=X^9+X^{15}+X^{19}+X^{20}+\tfrac43 X^{21}-X^{22}.
\end{aligned}
$$
In particular the two fractions at degree 21 must be kept until after substitution. Expanding yields
$$
 C_{0,2}+C_{1,5}\equiv T^{18}+T^{20}+T^{21}+T^{22}
 \quad\text{through degree 22}.
$$
The coefficient at 19 vanishes. At 20 the contribution $-19$ from $Y^{19}$ matters. At 21 the $4/3$ terms cancel. Now $Z^9\equiv-T^{18}$, $V\equiv-T^{20}$, and $Y^{21}\equiv-T^{21}$ to this precision. The last sum with $C_{0,4}$ restores $T^{21}$. The terms $C_{1,7}$ and $C_{0,4}$ cancel one another through degree 22.

**Sign control.** Replace 110012 with 110021. This gives $V=T^{20}+O(T^{23})$. Adding the fourth term changes the coefficient at 20 from $+1$ to $-1$, with no rise. Both prefixes have the same first order.

### Why one finite calculation covers every larger k

For a nonzero scalar term of degree $l$ at $(i,j)$ put $u=3^{(i+j)/2}$ and $d=\operatorname{ord}U_i$. Only $ld\le22u$ is relevant. The script computes every coefficient up to this bound, multiplying by $3^{j+3}$ before reducing modulo $3^{j+4}$. All retained exponents have $l=eu$ for an integer $e$. Thus the power of the input is $eM/9$ exactly. For integral coefficients reduce by Frobenius. For the single fractional coefficient, $e=21$ is divisible by three. The two lifts $U_i(t)^{M/9}$ and $U_i(T)$ agree modulo three, so their 21st powers agree modulo nine by the binomial theorem. Division by three is safe in this comparison. The calculation also works at $k=7$ for the first three terms, with both signs at position 2.

## Full-word controls

All three words below contain the same three selected summands. The actual Witt coefficient at the cancelled degree can still take every value.

| Interior word | First order | Full coefficient at 4374 |
|---|---:|---:|
| 110000000000 | 5 | 0 |
| 110000000001 | 10 | −1 |
| 110000000022 | 25 | +1 |

In particular the partial sums cannot certify the first order of a full word. To go further one needs to include all terms able to contribute through a common cutoff, including the lower terms and the fractional ones. The separate [tie-count argument](06-2.md) concerns genuine first orders directly.

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt-suffix
python3 exploration/third_term.py --fast-suffix /tmp/witt-suffix
~~~
