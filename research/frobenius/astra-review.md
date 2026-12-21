# Review of Astra's three-step argument

[Source at 1411f4b](https://github.com/berXpert/witt-carry-atlas/blob/1411f4b49dd91dd7f1f9003cd2ffaebeff2dc035/research/frobenius/astra/README.md) · [Earlier proof](two-rates.md) · [Next coefficients](next-coefficients.md) · [Single changes](single-change.md)

**Verdict.** I found no mathematical error in (1)–(4), the endpoint argument, or the resulting signed excess law. The degree-54 seed suffices. This is a paper review with reproduced computations. No new Lean proofs are claimed. The source links pin the reviewed branch revision.

Throughout, $s=t-1$, $q=3^k$, $w_k=1^{2k}2$, $R_k=(B_{w_k}-A_{w_k}^3)(1+s)$. Astra uses $x_k=f_{2k+1}$ and $y_k=f_{2k+2}$, called $a_k,b_k$ in the earlier proof. Her normalized $V=(y_k-x_k^2)^{1/q}/s^4$ differs from the earlier helper $s^{-5p}b_i$. The two notes also use different meanings of $U$.

## Equations (1) and (2)

The centered ghost recurrence follows by subtracting the constant term of each normalized ghost and then subtracting consecutive rows. Lift changes are safe before the division by $3^r$ because the $3^r$-th power gains $r$ additional factors of three. Agreement modulo $3\mathbb Z_{(3)}$ is additive. Only the reduced, truncated identities are cubed.

I checked the two scalar extensions against the [05.2 input](../../exploration/scalar-bounds.md). For $Q=3^m$ and even row $2m$ with $m\ge1$, at $3Q<d\le10Q/3$ only the denominator $3Q$ contributes to the product difference modulo $Q$. This gives $-2Q/3$. Before the endpoint $v_3(d)<m-1$, so division leaves a multiple of three. At $d=10Q/3$ the prefactor gives $(-b)^{d-1}(-2/10)=b/5\equiv-b$. Taking the difference of the two signs gives $+1$. The odd-degree $3Q$ cancels between signs. At $m=0$ there is no new even degree. For the odd row, $5Q<d<6Q$ has $v_3(d)<m$ and all product corrections are divisible by $Q$. This also covers the empty gaps at the smallest indices.

In (2) the scalar limits for the four types of split are respectively $5Q$ inclusive, $5Q/2$ inclusive, $3Q$ exclusive and $9Q/2$ exclusive. This keeps the divided cube out of the substituted comparisons. Cubing (2) in the field recovers (1) at the stated precisions. The extra $s^{10q}$ in the first update occurs only at $k=0$, since the direct endpoint first appears at $k=1$ and subsequently cancels with its cubed predecessor. The older [tripling proof](two-rates.md#1-the-centered-input) supplies a wider first window for $k\ge2$.

## Equation (3)

Substituting the exact sibling identities and writing $v=y-x^2$ gives the compact check

$$
2x^5-x^3y-xy^2=-xv^2.
$$

Thus at $k=3j+2$ the displayed degree-$10q$ correction vanishes since $o(v)>4q$. This also explains why the endpoint is safe when the main product starts exactly at $10q$ for $k=2$. The original sibling expansion has no other term through that degree.

## Equation (4) and the critical tie

Write $X=x^{1/q}/s^2$, $Y=y^{1/q}/s^4$, $U=X^2$, $V=Y-U$, $h=s^{4/3}$. The first update has $Y^2-X^4=V(V-U)$ in the field. The $x^5$ term contributes $-h$ since $X(0)=-1$. In the second update the new square cancels exactly and $-y^4$ gives $-Y(0)^4h$.

At the initial tie $d=2$, $c=-1$, the operator $L$ moves the first term to degree $4/3$. The numerical coefficients of the increments at this degree are

| Increment | Coefficient |
|---|---:|
| $X'-X$ | $-c-1=0$ |
| $U'-U$ | $0$ |
| $V'-U$ | $-1$ |
| $V'-U'$ | $-1=c$ |

The two endpoint corrections enter different rows and cancel on subtraction. Dropping either one alone changes the result. For $1<d<2$ both corrections lie strictly beyond $a=1+(d-1)/3$. At either endpoint or in the interior, $V'-U'$ starts at $a$ with coefficient $c$. The next step gives $U''-U'$ at $b=1+(d-1)/9<a$ with the same coefficient. Since $3U'=0$, the term at $b$ survives in $Y''$ and then $V'''$. This proves the stated contraction. The sign reverses exactly once in returning to $R_k$.

The odd-prefix formula uses a strict $18q$ window. The actual value $56$ for 1112 is beyond that window, so the separate seed is essential. In the double-zero calculation the lift of $H=P+T$ must be the sum of the chosen lifts before dividing the cube difference by three. Both mixed products remain, and $P^2T$ wins precisely under the stated strict inequality $o(P)<6q$. The separate endpoint 00 is handled by direct computation.

## Reproduction and scope

I built Astra's driver from [the reviewed sources](https://github.com/berXpert/witt-carry-atlas/tree/1411f4b49dd91dd7f1f9003cd2ffaebeff2dc035/research/frobenius/astra) and ran the following checks.

- Her schoolbook seed and exceptions passed. The entire nearby log reproduced, including 363 nonempty words through length five, retained coefficients on seven steps, and 63 nearby suffix cases.
- Her sparse log reproduced byte for byte through $k=26$. The large cases rely on (1) and (3), without using the three-step contraction.
- A separately written [centered driver](centered_audit.cpp) compared genuine ghosts at $k=11$ against the [pre-existing forecast](predicted-k11.csv). All 419 nonzero and 12,703 zero positions matched, with no earlier term. The longer run reached degree 1,660,000, independently of the recurrence. Both implementations exploit reflection and GMP packing. All its centered coefficients of both responses agreed with the original Atlas driver on 364 complete words through length five, including the empty word. This driver uses Euclidean inversion for the binomial units and parallelizes the powers of earlier coordinates.

The new [coefficient analysis](next-coefficients.md) and [single-change study](single-change.md) go beyond the reviewed claim. These extensions need their own review.
