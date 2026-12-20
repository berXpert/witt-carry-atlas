# The first failure of scalar tripling

[06.1 handoff](06-1.md) · [Independent check](tripling.py) · [Spacing manuscript](../ternary/cancellation/cancellation.md#tripling-lemma) · [Divisibility manuscript](../ternary/divisibility/witt-divisibility.md#1-a-carry-estimate-with-a-larger-range-of-agreement)

**[Verified in 06.1a](../lean/WittCarryAtlas/Ternary/ScalarTripling.lean).** The proof of the table uses a [quadratic product estimate](../lean/WittCarryAtlas/Ternary/TriplingProduct.lean) and reflection at twice the distinguished denominator. [06.1b](../lean/STATUS.md#milestone-061-results) transports the strict agreements to genuine word inputs. The discussion of endpoint coefficients after substitution below is a separate paper observation.

Let $b=\pm1$, $F_j(b,Z)=((b+Z)^{3^j}-b^{3^j})/3^j$ and $D_j=F_{j+1}-F_j$. Compare rational coefficients modulo $3\mathbb Z_{(3)}$. A first disagreement is the smallest degree with difference outside that additive subgroup. It may have negative valuation.

## Three rows repeat at nine times the degree

Define $\Delta_j=D_{j+2}(b,Z)-D_j(b,Z^3)$. In the [earlier notation](growth.md) this is $\psi_{j+2}$. For $q=9^m$ the exact first disagreements are

| Lower index $j$ | Degree $L_j$ | Representative |
|---|---:|---:|
| $3m$ | $9q$ | $-1/3$ |
| $3m+1$ | $21q$ | $-1$ |
| $3m+2$ | $27q$ | $-1$ |

In particular $L_{j+3}=9L_j$. The first and third rows together give all powers of three from 9 onward. These are the errors of a scalar comparison, not the orders of actual words. The $-1/3$ row must be retained before reduction. The two signs give the same results.

For the [spacing argument](../ternary/cancellation/cancellation.md), $L_j>3\cdot2^{j+1}$ for $j\ge3$. Check $j=3,4,5$ and use $9>8$ every three steps. For the [divisibility argument](../ternary/divisibility/witt-divisibility.md), $L_{2k}\ge9\cdot3^k$ and $L_{2k+1}\ge18\cdot3^k$. Check $j=0,\ldots,5$ and advance six steps using $81>27$. These last cutoffs are strict. For example $L_2=27$.

## 1. A product identity that removes the linear term

The three base cases $j=0,1,2$ can be checked directly through degrees 9, 21 and 27 by [scalarD_coeff_choose](../lean/WittCarryAtlas/Ternary/Scalar.lean). For $j\ge3$ put $n=3^j$. All three target degrees satisfy $L_j\le3n$, by checking the first three cases and advancing by three.

For $1\le l\le L_j$ use the verified product formula
$$
 P_N(l)=\prod_{1\le i<l}(1-N/i),\qquad
 [Z^l]D_j=\frac{(-b)^{l-1}}{l}(P_{3n}(l)-P_n(l)).
$$
The constant terms vanish. If $3\nmid l$, each factor in the upper products for $D_{j+2}$ differs from one by a negligible term, since $i<3n$. Division by $l$ is harmless. The lower term has zero coefficient.

If $l=3k$, $1\le k\le n$, strip the multiples of three out of each upper product. The multiples alone give $P_{3n}(k)$ for $P_{9n}(3k)$ and $P_{9n}(k)$ for $P_{27n}(3k)$. The complementary products are one modulo $9n\mathbb Z_{(3)}$. All retained factors are integral at three, and $9n/(3k)$ is negligible. The signs agree since $3k-k$ is even. Therefore
$$
 [Z^{3k}]\Delta_j\equiv
 \frac{(-b)^{k-1}}{3k}\big(P_{9n}(k)-4P_{3n}(k)+3P_n(k)\big).
$$
Write $e_t$ for the elementary symmetric sum of degree $t$ in $1,1/2,\ldots,1/(k-1)$. In the product expansion both the constant and the linear terms vanish exactly. For $t\ge2$ the coefficient multiplying $(-n)^t e_t/k$ after the division by three is $3^{2t-1}-4\cdot3^{t-1}+1$, an integer. At $t=2$ it is 16.

## 2. Why only pairs of denominators survive

Let $a=2m$, so $q=3^a$, and write $v=v_3$. A term of degree at least three uses three distinct denominators from the product and the distinct divisor $k$. It suffices to bound the valuation of their product strictly below $3j$. Every further factor $n/i$ is integral at three.

| $j$ | Upper bound on $k$ | Valuation sum for four distinct indices | Reason |
|---|---:|---:|---|
| $3m$ | $3q$ | $\le4a$ | At most one at $a+1$, two more at $a$, fourth at most $a-1$ |
| $3m+1$ | $7q$ | $\le4a+2$ | Only $3q,6q$ reach $a+1$ |
| $3m+2$ | $9q$ | $\le4a+4$ | Only $9q$ reaches $a+2$, only $3q,6q$ reach $a+1$ exactly |

Each bound is $<3j$ since $m\ge1$. Thus the comparison reduces to
$$
 \boxed{[Z^{3k}]\Delta_j\equiv
 (-b)^{k-1}\frac{16n^2}{k}\sum_{1\le i<h<k}\frac1{ih}.}
$$
The factors of three were counted before discarding any term involving a denominator.

## 3. Two endpoints that are powers of three

For $j=3m$ take $B=q$ and $c=1$. For $j=3m+2$ take $B=3q$ and $c=3$. In both cases $n^2=cB^3$ and the endpoint is $k=3B$.

For $k<3B$ at most two of $i,h,k$ are multiples of $B$. The quadratic expression is negligible. At $k=3B$ retain the pair $B,2B$. Pairs using neither multiple are negligible since two extra powers of three pay for the outer 3. For pairs using just one multiple, sum the two choices first. The factor $1/B+1/(2B)=3/(2B)$ gains the missing power. Thus the endpoint is
$$
 \frac{16cB^3}{3B\cdot B\cdot2B}=\frac{8c}{3}
 \equiv\begin{cases}-1/3&c=1,\\-1&c=3.\end{cases}
$$
Here $8/3-(-1/3)=3$.

## 4. Why the middle row skips 18q

For $j=3m+1$ use $n^2=9q^3$. Below $k=6q$ at most one of the three distinct indices is divisible by $3q$, so all terms are negligible. At $k=6q$ only pairs using $3q$ and one of $q,2q,4q,5q$ could contribute. Their sum contains
$$
 1+\tfrac12+\tfrac14+\tfrac15\equiv0\pmod3 .
$$
Thus degree $18q$ cancels. For $6q<k<7q$, $q\nmid k$ and the two inner denominators can each cost at most $a+1$, so the total cost is at most $3a+1$. At $k=7q$ only $3q,6q$ survive. The endpoint is
$$
 \frac{16\cdot9q^3}{7q\cdot3q\cdot6q}=\frac87\equiv-1 .
$$
In all three cases the surviving $k$ is odd, eliminating the sign dependence.

## 5. Transport and checks

For a field polynomial $A$ of finite order $x>0$ use a zero-preserving integral lift $u$. Substitution gives agreement strictly below $xL_j$ by `AgreeThrough.comp_zeroLift`. At degree $xL_j$ the entry in the first table is multiplied by the leading coefficient of $u$ raised to $L_j$. For a signed lift this is just the leading sign. For any other compatible lift use the 05.1 congruences on the original divided differences. In particular $u(t)^3\equiv u(t^3)$ modulo 3, so lift stability lets the lower expression use $D_j(b,u(t^3))$. The endpoint statement with raw powers presumes an order-preserving lift. All word updates subtract the scalar correction, reversing its sign.

For $b=0$ use the exact divided monomials separately. The first difference in $\Delta_j$ then occurs at $3^{j+1}$ with coefficient $1/3^j$. No statement here compares arbitrary products of rational congruences.

Run `python3 exploration/tripling.py` from the repository root. It checks both signs at every positive degree through each proposed endpoint for $0\le j\le14$, totaling 841,434 signed checks. Scaling by $3^{j+3}$ allows integer computation modulo $3^{j+4}$. It recomputes the binomials directly through $j=6$ as a cross-check. This is finite evidence outside the Lean audit.
