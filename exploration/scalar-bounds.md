# The first two surviving scalar coefficients

[05.2 assignment](05-2.md) · [Run-law manuscript](../ternary/orders/run-law.md#the-coefficient-estimate) · [Exact checks](scalar_bounds.py)

**[Verified in Lean](../lean/STATUS.md#milestone-052-results).**
The [sharp theorems](../lean/WittCarryAtlas/Ternary/ScalarBounds.lean)
cover the entire table, including the exception at index two. The [05.1 recurrence](../lean/STATUS.md#milestone-051-results) subtracts the scalar correction $D_r=F_{r+1}-F_r$. This note studies $D_r$ itself, before the minus sign in the update. A scalar coefficient survives if it lies outside $3\mathbb Z_{(3)}$. It need not be an integer at arbitrary degrees. The comparisons below concern rational coefficients in the formal variable $Z$.

For $b=1$ or $-1$, set
$$
F_r=\frac{(b+Z)^{3^r}-b^{3^r}}{3^r},\qquad q=3^s.
$$

| Index | First surviving term | Next surviving term |
|---|---|---|
| $r=2s+1$, $s\ge0$ | $-b Z^{4q}$ | $-Z^{5q}$ |
| $r=2s$, $s\ge2$ | $b Z^{2q}$ | $-Z^{3q}$ |
| $r=2$ | $b Z^6$ | $-b Z^{10}$ |

All displayed coefficients are representatives modulo $3\mathbb Z_{(3)}$. In particular $r=2$ skips degree 9. The other even rows have second exponents $27,81,243,729,\ldots$. These are exponents in the scalar correction polynomial. Attainability as the first response order of a word is a separate question.

The run-law proof needs only the first term through inclusive degree $\lfloor5q/2\rfloor$ for positive even $r$ and $\lfloor9q/2\rfloor$ for odd $r$. The stronger open intervals $k<3q$ and $k<5q$ suffice. For $r=0$ the exact expression is $bZ^2+Z^3/3$. For a zero digit at any index the exact expression is $Z^{3^{r+1}}/3^{r+1}-Z^{3^r}/3^r$.

## Avoid negative exponents

Put $N=3^r$ and $P_N(k)=\prod_{1\le j<k}(1-N/j)$ for $k\ge1$. Then
$$
[Z^k]D_r
=\frac{b^{k-1}}{k}\left(\binom{3N-1}{k-1}-\binom{N-1}{k-1}\right)
=\frac{(-b)^{k-1}}{k}\big(P_{3N}(k)-P_N(k)\big).
$$

For $k\le N$, use $k\binom Nk=N\binom{N-1}{k-1}$ and $b^{N-k}=b^{k-1}$ since $N$ is odd. For $k>N$ the binomial and the product both vanish, the latter because $j=N$ is present. This includes $r=1,k=4,5$. The constant and linear terms of $D_r$ vanish exactly.

## Ordinary indices

In this argument divisibility by $3^a$ means membership in $3^a\mathbb Z_{(3)}$. Products of integral-at-three factors congruent to 1 modulo $3^a$ remain congruent to 1 at that precision. Division by $k$ can consume $v_3(k)$ powers of three. Keep this extra precision until the end.

* For $r=2s\ge2$, $N=q^2$. When $k<3q$, every $j<k$ has $v_3(j)\le s$. Thus each $N/j$ and $3N/j$ is a multiple of $q$.
* For $r=2s+1$, $N=3q^2$. When $k\le5q$, every $j<k$ has $v_3(j)\le s+1$. Again all such ratios are multiples of $q$.

In both cases the product difference is a multiple of $q$. If $q\nmid k$, division still leaves at least one power of three. The remaining indices are simply the small multiples of $q$. At $k=q$ all denominators have valuation below $s$, or the product is empty, so the precision improves by at least one power and the coefficient vanishes.

## Even rows

At $k=2q$ only $j=q$ can contribute modulo $3q$. The difference of the two products is $-2q$ modulo $3q$. The prefactor $-b/(2q)$ gives $b$. This settles the required interval.

For the optional endpoint $k=3q$ we need precision $9q$ before division. Pair $j$ with $3q-j$ in the product for $M=N$ or $3N$. Their product is
$$
1+\frac{M(M-3q)}{j(3q-j)}.
$$
Outside the pair $q,2q$, both denominator valuations are at most $s-1$. The numerator is divisible by $3^{2s+s+1}$, so these factors equal 1 modulo $9q$. The exceptional pair contributes $(1-M/q)(1-M/(2q))$. Subtracting the two products and dividing by $3q$ leaves
$$
[Z^{3q}]D_{2s}\equiv \frac{-3q+4q^2}{3q}=-1+4q/3.
$$
For $s\ge2$ this is $-1$. For $s=1$ it is zero modulo three. Direct substitution gives $[Z^{10}]D_2=b\binom{27}{10}/27\equiv-b$.

## Odd rows

At $k=2q$ all $N/j$ and $3N/j$ are divisible by $3q$, so the coefficient vanishes. At $k=3q$ discard all but $q,2q$ modulo $9q$. Their two factors together give
$$
(1-M/q)(1-M/(2q))=1-3M/(2q)+M^2/(2q^2)\equiv1\pmod{9q}
$$
for both $M=3q^2$ and $M=9q^2$. The cancellation of the two linear contributions gives the additional power needed at this exponent, including $s=0$.

At $k=4q$ and $5q$, the only denominator of valuation $s+1$ is $3q$. The product difference is $-2q$ modulo $3q$. Multiplication by $-b/(4q)$ gives $b/2\equiv-b$ at $4q$. At $5q$ the result is $-2/5\equiv-1$. This proves the table.

## One boundary formula for both parities

The [formal pairing argument](../lean/WittCarryAtlas/Ternary/ScalarPrecision.lean)
uses $M=aq^2$ with any natural $a$. The difference between a reflected
pair and 1 factors as
$$
 aq(aq-3)\frac qj\frac q{3q-j}.
$$
If $q\nmid j$ the last two factors each belong to $3\mathbb Z_{(3)}$.
This gives precision $9q$ in the product without a case split on $s$.
The only exceptional pair is $q,2q$. Taking $3^r=tq^2$, applying the
product formula at $a=3t,t$ and dividing by $3q$ gives
$$
 [Z^{3q}]D_r\equiv -t+\frac{4t^2q}{3}\pmod{3\mathbb Z_{(3)}}.
$$
[`scalarD_boundary`](../lean/WittCarryAtlas/Ternary/ScalarCoefficients.lean)
covers both choices $t=1,3$. The odd cancellation includes $q=1$.
For $r=2$ the representative is $-1+4=3$. Lean also checks the
**exact** rational coefficients $[Z^9]D_2=173586$ and
$[Z^{10}]D_2=312455b$. The former is nonzero over the rationals and
vanishes in the additive comparison.

## Checks and limits

Run `python3 exploration/scalar_bounds.py` from the repository root. The default checks both signs for $1\le r\le15$, covering 52,476 positive-degree coefficients through the second survivor in each row. It uses the integer numerator $\binom{3N}{k}b^{3N-k}-3\binom Nk b^{N-k}$ and tests agreement after clearing the common denominator $3N$. Missing binomial terms are set to zero before exponentiation. These checks test the finite range only.

The coefficient comparisons are of $D_r$ in a scalar variable. Applying them to a response polynomial still requires controlling substitution and the terms outside the cutoff. The [sixth and seventh coordinate calculations](six-seven.md) use the different scalar comparison $D_j(Z)-D_{j-2}(Z^3)$.
