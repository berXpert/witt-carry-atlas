# Verification status

**Milestones 01–03 and 04a are complete.** [The first witnesses](#milestone-04a-results)
have verified orders and initial coefficients. For every ternary word and either sign,
Lean proves $U(wb)=B(w)-bA(w)^2$ from genuine Witt addition. At a finite tie
exactly one sign raises the order. The two milestone 01
examples remain polynomial examples, with no claim of realization by a word.
All proved results have only the displayed hypotheses and no unresolved dependencies.

| Milestone | Depends on | Scope | Status |
|---|---|---|---|
| 01 | mathlib polynomials | Finite orders and the unique cancelling sign | Proved for polynomials |
| 02a | mathlib Witt vectors | [Response](WittCarryAtlas/Witt/Response.lean), locality and change of ring | Proved for every prime and commutative ring |
| 02b | 01, 02a | [Word encoding and orders](WittCarryAtlas/Witt/Experiment.lean) | Proved for Witt words over every prime field |
| 02c | 01, 02a, 02b | [Empty ternary response](WittCarryAtlas/Ternary/Empty.lean) and its order | Proved for the empty Witt word |
| 03a | 02a–02c, 01 sign definition | [Append a digit](WittCarryAtlas/Witt/Append.lean) and [derive the recurrence](WittCarryAtlas/Ternary/Recurrence.lean) | Proved for Witt words |
| 03b | 01, 03a | [Classify the two nonzero children](WittCarryAtlas/Ternary/Children.lean) | Proved for ternary Witt words |
| 03c | 01, 03a zero continuation | [Zero branch](WittCarryAtlas/Witt/ZeroBranch.lean) | Proved for Witt words at every prime |
| 04a | 01–03 | [Orders, first coefficients and cancellation for `1`, `11`, `12`](WittCarryAtlas/Examples/SmallWords.lean) | Proved for Witt words |
| 04b–04e | 04a checker and 03 | Proposed sequence `101` → `1011` → `10110` → `101101` | Open |
| 08 | Further certificate and transition proofs | Coverage, closure, overflow and minimal scales | Open |

## Scope and interpretation

- **Experiment** refers to [README, The experiment](../README.md#the-experiment).
- **Classification** refers to [Ternary Witt carries, Classification](../ternary/cancellation/cancellation.md#classification) and its [tie definition](../ternary/cancellation/cancellation.md#the-result).
- **Examples** refers to [the proof plan](../LEAN-PLAN.md), milestone 01, item 3.
- **Setup** refers to [the run law, Setup](../ternary/orders/run-law.md#setup) and [the response definition](../foundations/witt-response-proof.md#result).
- **Lift** refers to [the response proof, §1](../foundations/witt-response-proof.md#1-make-the-carry-polynomial-precise) and the empty-word target in [the proof plan](../LEAN-PLAN.md), milestone 02.
- **Carry** refers to [the divisibility note, §1](../ternary/divisibility/witt-divisibility.md#1-a-carry-estimate-with-a-larger-range-of-agreement), specifically the formula for the next response.
- **Witnesses** refers to [the proof plan](../LEAN-PLAN.md), milestone 04 items 1 and 3, and the [independent Python examples](../ternary/divisibility/examples.py).

Write $o(f)$ for `f.trailingDegree` and $f_i$ for `f.coeff i`. The
parameter $t$ is `Polynomial.X`. In the notes, “leading” at the origin
means the **lowest** nonzero coefficient. For $o(B)=2d$ this is $B_{2d}$,
which is `B.trailingCoeff`. Mathlib's `B.leadingCoeff` refers to the highest
degree. For instance, $t^4-t^5$ has first coefficient $1$ and highest
coefficient $-1$.

A strict rise permits $o(0)=∞$ by `Polynomial.trailingDegree_eq_top`.
The checked example $A=t^2$, $B=t^4$, $b=1$ shows why finite input
orders alone cannot guarantee a finite new order. No milestone 01 claim
required a correction.

**Scope of the order rules.** The unequal-order rules include infinity.
At a finite tie the strict rise can be to infinity. These results do not
require or prove that all word responses are nonzero. The top-term argument
in Classification, the spacing laws and the [open conjectures](../OPEN-QUESTIONS.md)
remain outside this verification.

## Milestone 01 results

The field $K$ is arbitrary in [Order](WittCarryAtlas/Algebra/Order.lean).
All indices are natural numbers, including zero. In [Sign](WittCarryAtlas/Ternary/Sign.lean)
and [Examples](WittCarryAtlas/Examples/Sign.lean), $K=𝔽_3$ and $P_b=B-bA^2$.
Dependencies list key lemmas, including private helpers where relevant.
The [exact signatures](#exact-signatures) include the binders.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Experiment | `WittCarryAtlas.HasOrder` | $o(f)=n$ as an equality in $ℕ∞$ | `Polynomial.trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.not_hasOrder_zero` | Zero has no finite order | `trailingDegree_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.HasOrder.coeff_ne_zero` | $o(f)=m ⇒ f_m≠0$ | `not_hasOrder_zero`, `coeff_natTrailingDegree_ne_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.hasOrder_iff` | $o(f)=m$ iff all lower coefficients vanish and $f_m≠0$ | `HasOrder.coeff_ne_zero`, `Finset.le_min`, `trailingDegree_le_of_ne_zero` | Proved for polynomials |
| Experiment | `WittCarryAtlas.lt_order_iff` | $m<o(f)$ iff $f_i=0$ for every $i≤m$ | `coeff_eq_zero_of_lt_trailingDegree`, `WithTop.coe_lt_iff`, `HasOrder.coeff_ne_zero` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.mul` | $o(f)=m, o(g)=n ⇒ o(fg)=m+n$ | `trailingDegree_mul` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sq` | $o(f)=m ⇒ o(f^2)=2m$ | `HasOrder.mul` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.coeff_sq` | $o(f)=m ⇒ (f^2)_{2m}=f_m^2$ | `coeff_mul_natTrailingDegree_add_natTrailingDegree` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sub_of_ne` | $o(f)=m, o(g)=n, m≠n ⇒ o(f-g)=\min(m,n)$ | `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.sub_of_coeff_ne` | $o(f)=o(g)=m, f_m≠g_m ⇒ o(f-g)=m$ | `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.HasOrder.lt_sub_iff` | If $o(f)=o(g)=m$, then $m<o(f-g)$ iff $f_m=g_m$ | `lt_order_iff`, `hasOrder_iff`, `coeff_sub` | Proved for polynomials |
| Experiment | `WittCarryAtlas.Ternary.IsSign` | $b=1$ or $b=-1$ in $𝔽_3$ | `ZMod 3` | Definition |
| Classification | `WittCarryAtlas.Ternary.order_of_ne` | $o(A)=d, o(B)=e, e≠2d, b=±1 ⇒ o(P_b)=\min(e,2d)$ | `HasOrder.sub_of_ne`, `scaled_sq_order` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.cancels_iff` | If $o(A)=d$, for arbitrary $B,b$, $(P_b)_{2d}=0$ iff $b=B_{2d}$ | `scaled_sq_coeff`, `coeff_sub` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.unique_cancelling_sign` | $o(A)=d, o(B)=2d ⇒$ exactly one sign kills $(P_b)_{2d}$ | `cancels_iff`, `sign_of_ne_zero`, `HasOrder.coeff_ne_zero` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.order_gt_iff` | For $o(A)=d, o(B)=2d, b=±1$, $2d<o(P_b)$ iff $b=B_{2d}$ | `HasOrder.lt_sub_iff`, `scaled_sq_order`, `scaled_sq_coeff` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.order_of_other_sign` | $o(A)=d, o(B)=2d, b=±1, b≠B_{2d} ⇒ o(P_b)=2d$ | `HasOrder.sub_of_coeff_ne`, `scaled_sq_order`, `scaled_sq_coeff` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.tie_iff_orders_ne` | If $o(A)=d, o(B)=e$, then $e=2d$ iff $o(P_1)≠o(P_{-1})$ | `order_of_ne`, `order_gt_iff`, `order_of_other_sign`, `sign_of_ne_zero` | Proved for polynomials |
| Examples | `WittCarryAtlas.Examples.one_step_rise` | $A=t^2, B=t^4+t^5$ give $o(P_1)=5, o(P_{-1})=4$ | `trailingDegree_X_pow`, `HasOrder.sub_of_ne`, `order_of_other_sign` | Proved for polynomials |
| Examples | `WittCarryAtlas.Examples.complete_cancellation` | $A=t^2, B=t^4$ give $P_1=0, o(P_1)=∞, o(P_{-1})=4$ | `trailingDegree_eq_top`, `trailingDegree_X_pow`, `order_of_other_sign` | Proved for polynomials |

The private helpers `sign_of_ne_zero` and `scaled_sq_coeff` use
`ZMod.pow_card_sub_one_eq_one` at $p=3$. The former uses `sq_eq_one_iff`,
and the latter uses `HasOrder.coeff_sq` and `coeff_C_mul`.
`scaled_sq_order` uses `HasOrder.sq`, `trailingDegree_mul` and `trailingDegree_C`.

## Milestone 02 results

For a prime $p$, write $[t]$ for `WittVector.teichmuller p t` and
$u_n(x,t)=(x+[t])_n-x_n$. Subtraction here is in the coefficient ring $R$.
The proof splits $x$ into a prefix and a tail. The tail is an $n$-fold
Verschiebung, so its contribution at $n$ is additive. Removing that contribution
leaves only the prefix, even when the terminal digit is nonzero.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Setup | `WittCarryAtlas.Witt.response` | $u_n(x,t)$ for any commutative $R$, $x∈W_p(R)$, $t∈R$, $n∈ℕ$ | Witt addition, `teichmuller` | Definition |
| Lift | `WittCarryAtlas.Witt.map_response` | Any ring homomorphism $f:R→S$ takes $u_n(x,t)$ to $u_n(W_p(f)x,f(t))$ | `WittVector.map_coeff`, `map_teichmuller` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.coeff_add_of_zero_below` | If $y_i=0$ for $i<n$, then $(x+y)_n=x_n+y_n$ | `eq_iterate_verschiebung`, `coeff_add_verschiebung_iterate`, `add_coeff_zero` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.response_congr` | Agreement at every $i<n$ gives equal responses at $n$ for fixed $t$ | `response_init`, `coeff_add_of_zero_below` | Proved for Witt vectors |
| Setup | `WittCarryAtlas.Witt.add_teichmuller_coeff_congr` | Agreement at every $i≤n$ gives equal raw sums at $n$ for fixed $t$ | `response_congr` | Proved for Witt vectors |

A word $w$ is a list of elements of $ℤ/pℤ$. Write $L$ for its length,
$x$ for its padded input and $s=x+[X]$. The encoding alone works for
any natural modulus. The Witt operations and orders below use a prime $p$.
The length is part of the experiment. In particular, the padded vector alone
cannot distinguish $w$ from $w0$. Their readout positions differ by one.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Experiment | `WittCarryAtlas.Witt.input` | $x=(1,C(w_0),…,C(w_{L-1}),0,0,…)$ | `WittVector.mk`, list lookup, `Polynomial.C` | Definition |
| Experiment | `WittCarryAtlas.Witt.input_zero` | $x_0=1$ | `input` | Proved for Witt words |
| Setup | `WittCarryAtlas.Witt.input_interior` | $i<L ⇒ x_{i+1}=C(w_i)$ | `List.getElem?_eq_getElem` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_padding` | $L≤i ⇒ x_{i+1}=0$ | `List.getElem?_eq_none` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_append_zero` | $w0$ and $w$ have identical padded inputs | `input_padding`, `List.getElem?_append_left` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.input_nil` | The empty list encodes Witt one for every prime | `input_zero`, `input_padding`, Witt one coefficients | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.U` | $U(w)=u_{L+1}(x,X)$ | `input`, `response` | Definition |
| Experiment | `WittCarryAtlas.Witt.A` | $A(w)=U(w)$ | `U` | Abbreviation |
| Experiment | `WittCarryAtlas.Witt.B` | $B(w)=U(w0)-A(w)$ | `U`, `A` | Definition |
| Experiment | `WittCarryAtlas.Witt.d` | $d(w)=o(A(w))$ in $ℕ∞$ | `A`, `trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.Witt.e` | $e(w)=o(B(w))$ in $ℕ∞$ | `B`, `trailingDegree` | Definition |
| Experiment | `WittCarryAtlas.Witt.d_eq_iff` | For $n∈ℕ$, $d(w)=n$ iff `HasOrder (A w) n` | `d`, `HasOrder` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.e_eq_iff` | For $n∈ℕ$, $e(w)=n$ iff `HasOrder (B w) n` | `e`, `HasOrder` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.U_eq_coeff` | $U(w)=s_{L+1}$ | `input_padding`, `response` | Proved for Witt words |
| Experiment | `WittCarryAtlas.Witt.B_eq_sub_coeff` | $B(w)=s_{L+2}-s_{L+1}$ from one sum | `input_append_zero`, `U_eq_coeff` | Proved for Witt words |
| Setup | `WittCarryAtlas.Witt.response_append` | For any suffix $v$, $u_{L+1}(\mathrm{input}(wv),X)=U(w)$ | `response_congr`, `List.getElem?_append_left` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.response_one` | $p=3$, any commutative $R$, $t∈R ⇒ u_1(1,t)=-t-t^2$ | `teichmuller_carry` at $a=1$ | Proved for Witt vectors |
| Lift | `WittCarryAtlas.Ternary.U_nil` | $p=3 ⇒ U([])=-X-X^2$ in $𝔽_3[X]$ | `input_nil`, `response_one` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.d_nil` | $p=3 ⇒ d([])=1$ | `U_nil`, `HasOrder.sub_of_ne`, `trailingDegree_X_pow` | Proved for Witt words |

### Integral calculation and future comparisons

Milestone 03 generalizes the empty-word calculation to two inputs.
For $s=[a]+[b]$, `integral_carry` expands `ghostComponent 1` to get
$3s_1+(a+b)^3=a^3+b^3$ and cancels 3 in a characteristic-zero integral
domain. Applying this to variables in `MvPolynomial R ℤ` and using
`map_response` along `MvPolynomial.counit R` gives $s_1=-a^2b-ab^2$
in any commutative ring $R$. Taking $a=1$ and $b=X$ in $𝔽_3[X]$
recovers $-X-X^2$. This uses neither division in characteristic three
nor injectivity of a ghost map.

The definition of the experiment uses ordinary Witt addition. Any alternate response $F_p(w)$ must
satisfy $F_p(w)=U(w)$ for every prime and word in its claimed domain.
For a recurrence defined on every coordinate the corresponding goal is
$F_p(x,t,n)=u_n(x,t)$ under its stated input hypotheses. A recurrence
using integral lifts also needs integrality and independence of lift
where applicable. Milestone 04a proves such a comparison for exact integral
prefix certificates. It does not verify the Python implementation or its
modular reduction strategy.

## Milestone 03 results

### 03a · Appending a digit

Let $N$ be the old terminal index, $V$ Verschiebung, and $x$ the padded
input. Appending $b$ adds $V^N[C(b)]$ to $x$ since the coordinate supports
are disjoint. Reassociate the Witt sum so that the digit is added after
the perturbation. Dropping the first $N$ coordinates of $x+[X]$ gives
a vector starting at $A(w)$. By locality, the change one coordinate
later depends only on that first entry. Thus the entire correction to
$U(w0)$ is coordinate one of $[A(w)]+[C(b)]$. In the ternary case this
is $-bA^2-b^2A$. For either sign, $b^2=1$ cancels the linear term of
$U(w0)=A+B$. This derives the recurrence directly from Witt addition
without requiring any agreement theorem for higher ghost residuals.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Setup | `WittCarryAtlas.Witt.coeff_add_verschiebung_iterate` | Any prime and commutative ring, $(x+V^n y)_{n+k}=(\mathrm{shift}_n(x)+y)_k$ | `init_add_tail`, `eq_iterate_verschiebung`, `iterate_map_add`, `coeff_add_of_disjoint` | Proved for Witt vectors |
| Experiment | `WittCarryAtlas.Witt.input_append_digit` | Any prime and digit, $x(wb)=x(w)+V^N[C(b)]$ | `input_padding`, `coeff_add_of_disjoint`, `iterate_verschiebung_coeff` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.U_append_zero` | Any prime, $U(w0)=A+B$ | Definition of `B` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.U_append_digit` | Any prime and digit, $U(wb)=U(w0)+u_1([A],C(b))$ | `input_append_digit`, `coeff_add_verschiebung_iterate`, `response_congr`, `U_eq_coeff` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.teichmuller_carry` | $p=3$, any commutative ring, $u_1([a],b)=-a^2b-ab^2$ | `integral_carry`, `map_response`, `MvPolynomial.counit` | Proved for Witt vectors |
| Classification | `WittCarryAtlas.Ternary.U_append_sign` | $p=3$, $b=±1 ⇒ U(wb)=B-bA^2$, no order hypotheses | `U_append_digit`, `U_append_zero`, `teichmuller_carry`, `sq_eq_one_iff` | Proved for Witt words |

### 03b · Nonzero children

Here $p=3$, $b$ is either sign, and $d,e$ are the orders of the parent.
A **finite tie** means $d=n$ and $e=2n$ for a natural number $n$. Using
$e=2d$ alone in extended orders would also include $d=e=∞$, where both
terms vanish and the children have identical responses. This is a logical
edge case, with no claim that such a parent occurs. For a finite tie,
the comparison of child orders remains valid even if one child is zero.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Classification | `WittCarryAtlas.order_sub_of_ne` | Any field, $o(f)≠o(g) ⇒ o(f-g)=\min(o(f),o(g))$, including infinity | `HasOrder.sub_of_ne`, `trailingDegree_eq_natTrailingDegree` | Proved for polynomials |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_of_ne` | $e≠2d ⇒ d(wb)=\min(e,2d)$ | `U_append_sign`, `order_sub_of_ne`, `trailingDegree_mul` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_eq_top_iff` | $d(wb)=∞$ iff $B=bA^2$ | `U_append_sign`, `trailingDegree_eq_top` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_sign_gt_iff` | At a finite tie, $d(wb)>2n$ iff $b=B_{2n}$ | `U_append_sign`, `order_gt_iff` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.d_append_other_sign` | At a finite tie, $b≠B_{2n} ⇒ d(wb)=2n$ | `U_append_sign`, `order_of_other_sign` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.unique_cancelling_digit` | At a finite tie, exactly one sign gives $d(wb)>2n$ | `unique_cancelling_sign`, `cancels_iff`, `d_append_sign_gt_iff` | Proved for Witt words |
| Classification | `WittCarryAtlas.Ternary.children_ne_iff_finite_tie` | For every word, the two sign orders differ iff the parent has a finite tie | `d_append_sign_of_ne`, `U_append_sign`, `tie_iff_orders_ne` | Proved for Witt words |

### 03c · Zero child

All four rules hold for every prime. At equal finite orders the criterion
is necessary and sufficient. It supplies no upper bound on the rise.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Carry | `WittCarryAtlas.Witt.d_append_zero_eq_top_iff` | $d(w0)=∞$ iff $A=-B$ | `U_append_zero`, `trailingDegree_eq_top` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_of_ne` | $d≠e ⇒ d(w0)=\min(d,e)$ | `U_append_zero`, `order_sub_of_ne`, `trailingDegree_neg` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_gt_iff` | For $d=e=n∈ℕ$, $d(w0)>n$ iff $A_n=-B_n$ | `U_append_zero`, `HasOrder.lt_sub_iff`, `coeff_neg` | Proved for Witt words |
| Carry | `WittCarryAtlas.Witt.d_append_zero_of_coeff_ne` | $d=e=n∈ℕ$, $A_n≠-B_n ⇒ d(w0)=n$ | `U_append_zero`, `HasOrder.sub_of_coeff_ne`, `coeff_neg` | Proved for Witt words |

## Milestone 04a results

All three statements concern genuine ternary Witt addition, with no
hypotheses on the orders or coefficients. A first coefficient means the
coefficient at the least nonzero degree in $𝔽_3[X]$.

| Interior word | $d$ | $e$ | $[X^d]A$ | $[X^e]B$ |
|---|---:|---:|---:|---:|
| `1` | 2 | 4 | −1 | 1 |
| `11` | 5 | 6 | −1 | −1 |
| `12` | 4 | 6 | −1 | −1 |

### Why the two signs differ

The checked parent coefficients give $A(1)=-X^2+X^3$ through degree 3
and $B(1)=X^4$ through degree 5. Consequently $A(1)^2=X^4+X^5$ through
degree 5 since $2(-1)(1)=-2=1$ in the field. The recurrence gives

$$
[X^4]A(1b)=1-b,\qquad [X^5]A(1b)=-b.
$$

Thus $b=1$ kills degree 4 and leaves $-1$ at degree 5. For $b=2=-1$,
degree 4 already has coefficient $-1$. Both first orders follow from
the parent and milestone 03. The child tables certify the second orders
and their coefficients independently of any general spacing claim.

### Why finite tables suffice

Let $x$ be the normalized input lifted to integer constants, $y=x+[X]$
the genuine Witt sum over $ℤ[X]$, and $T(i,r,k)$ a supplied integer.
The intended value is $[X^k]y_i^{3^r}$. For coordinate bound $m$ and
degree bound $N$, [the checker](WittCarryAtlas/Certificates/Ghost.lean)
checks every diagonal $i+r=n≤m$ and every $0≤k≤N$.

1. For $r>0$, check the entry by cubing the previous column using convolution.
   Products at degree $k$ only depend on degrees through $k$.
2. Check the integral ghost equation
   $\sum_{i=0}^n 3^i T(i,n-i,k)=[X^k]\left(\mathrm{ghost}_n(x)+X^{3^n}\right)$.
   The preceding cubing checks determine all terms with $i<n$. The last
   unknown is multiplied by $3^n$, which is cancellable over $ℤ$.
3. Induction therefore identifies $T(i,0,k)$ with the exact integral
   coefficient. Apply `WittVector.map` to reduce modulo three. No division
   or ghost injectivity in characteristic three is needed.

The generator uses signed representatives. The soundness theorem allows
**any integer lifts**. It checks the polynomial coefficients directly,
including degree zero. An all-zero prefix gives $o(f)>N$, allowing $∞$.
A finite order requires a nonzero coefficient within the checked range.

| Source | Lean declaration | Hypotheses and conclusion | Key dependencies | Status |
|---|---|---|---|---|
| Classification | `WittCarryAtlas.HasOrder.coeff_sq_succ` | Over any field, $o(f)=m ⇒ (f^2)_{2m+1}=2f_m f_{m+1}$ | `hasOrder_iff`, `coeff_mul`, `Finset.sum_subset` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Certificates.Table` | Integer lists indexed by coordinate, cubing count and degree | `List` | Abbreviation |
| Witnesses | `WittCarryAtlas.Certificates.entry` | $T(i,r,k)$, with missing entries treated as zero and checked as such | `Table` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.conv` | $\sum_{i=0}^k a_i b_{k-i}$ | `total` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.conv_coeff` | For integer polynomial prefixes correct through $N$, convolution gives product coefficients through $N$ | `coeff_mul`, `total_eq` | Proved for polynomials |
| Lift | `WittCarryAtlas.Certificates.digit` | Prepend one to the integer list, then zero-pad | List lookup | Definition |
| Witnesses | `WittCarryAtlas.Certificates.check` | Verify the triangle through coordinate $m$ and degree $N$ | `entry`, `cube`, `target` | Definition |
| Lift | `WittCarryAtlas.Certificates.word` | Map integer digits into $𝔽_3$ in order | `Int.cast`, `List.map` | Definition |
| Witnesses | `WittCarryAtlas.Certificates.check_sound` | If the check passes, every $i≤m,k≤N$ gives the actual sum coefficient $T(i,0,k)\bmod 3$ | `diagonal`, `reduce_input`, `map_teichmuller`, `coeff_map` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.A_coeff` | Passing check at $m=L+2$, $k≤N ⇒ A_k=T(L+1,0,k)\bmod 3$ | `check_sound`, `U_eq_coeff` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.B_coeff` | Same bounds, $B_k=(T(L+2,0,k)-T(L+1,0,k))\bmod 3$ | `check_sound`, `B_eq_sub_coeff` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Certificates.first_of_prefix` | Correct prefix through $N$, vanishing below $n≤N$, $f_n=c≠0 ⇒ o(f)=n$ and $f_n=c$ | `hasOrder_iff` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Certificates.above_of_prefix` | A correct prefix vanishing through $N$ implies $o(f)>N$ | `lt_order_iff` | Proved for polynomials |
| Witnesses | `WittCarryAtlas.Examples.witness_1` | `1` has $(d,e,A_d,B_e)=(2,4,-1,1)$ | `table1_ok`, `A_coeff`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Classification | `WittCarryAtlas.Examples.branch_coeffs` | Either sign $b$ gives coefficients $1-b,-b$ at degrees 4 and 5 of $A(1b)$ | `witness_1`, `square_1`, `U_append_sign` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Examples.witness_11` | `11` has $(d,e,A_d,B_e)=(5,6,-1,-1)$ | `branch_coeffs`, `d_append_sign_gt_iff`, `table11_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |
| Witnesses | `WittCarryAtlas.Examples.witness_12` | `12` has $(d,e,A_d,B_e)=(4,6,-1,-1)$ | `branch_coeffs`, `d_append_other_sign`, `table12_ok`, `B_coeff`, `first_of_prefix` | Proved for Witt words |

### Practical limits and next checks

- **Checked finite certificates.** The three private `table*_ok` proofs use
  `decide +kernel` through degree six. The [generator](tools/ghost_table.py)
  reproduced all three inputs exactly. In a separate negative test, changing
  the final degree-six entry of the `1` table from −10956 to −10955 failed
  the check at six and preserved the check at five. An empty table also failed.
- **04b–04e.** A [local test](README.md#checking-a-coefficient-prefix) of
  `120102` through coordinate 8 and degree 36 passed in about 14 seconds,
  including Lean startup. This measures a single table check. Start with
  `101` through degree 8, then use cutoffs 12, 36 and 36 for the remaining
  path. Increase a cutoff if the prefix vanishes.
- **08.** The triangle stores $(m+1)(m+2)(N+1)/2$ integer entries.
  Exact integer sizes grow, and the current nested convolution recomputes
  square coefficients. For larger cutoffs, first cache and check square
  rows, then consider modular precision with a separate proof of lift
  invariance. A single-word certificate does not establish graph closure,
  all-length coverage, or minimum scale.

## Verification

[Build instructions and pins](README.md#build-and-audit) use Lean and mathlib v4.30.0.

| Command | Observed result |
|---|---|
| `lake build` in `lean/` | Build completed successfully (1940 jobs). |
| `lake env lean Audit.lean` in `lean/` | All 63 public theorems and 15 definitions or abbreviations audited. Only `propext`, `Classical.choice` and `Quot.sound` occur. |
| `python3 check.py` at the repository root | Quick checks passed with Python 3.13.9. Both graph audits, ten examples and the certificate check (52 patterns, 32,768 itineraries) ran. These are independent computations. |

## Exact signatures

Lean's `#check` output for the public declarations follows. The examples
use `Polynomial.X : Polynomial (ZMod 3)` and the orders marked with
`↑` are coerced from natural numbers to `ℕ∞`.

```text
WittCarryAtlas.HasOrder.{u_1} {K : Type u_1} [Field K] (f : Polynomial K) (n : ℕ) : Prop

WittCarryAtlas.not_hasOrder_zero.{u_1} {K : Type u_1} [Field K] (n : ℕ) : ¬WittCarryAtlas.HasOrder 0 n

WittCarryAtlas.HasOrder.coeff_ne_zero.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : f.coeff m ≠ 0

WittCarryAtlas.hasOrder_iff.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ} :
  WittCarryAtlas.HasOrder f m ↔ (∀ i < m, f.coeff i = 0) ∧ f.coeff m ≠ 0

WittCarryAtlas.lt_order_iff.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ} :
  ↑m < f.trailingDegree ↔ ∀ i ≤ m, f.coeff i = 0

WittCarryAtlas.HasOrder.mul.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m n : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g n) : WittCarryAtlas.HasOrder (f * g) (m + n)

WittCarryAtlas.HasOrder.sq.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : WittCarryAtlas.HasOrder (f ^ 2) (2 * m)

WittCarryAtlas.HasOrder.coeff_sq.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : (f ^ 2).coeff (2 * m) = f.coeff m ^ 2

WittCarryAtlas.HasOrder.sub_of_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m n : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g n) (hne : m ≠ n) :
  WittCarryAtlas.HasOrder (f - g) (min m n)

WittCarryAtlas.HasOrder.sub_of_coeff_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g m) (hne : f.coeff m ≠ g.coeff m) :
  WittCarryAtlas.HasOrder (f - g) m

WittCarryAtlas.HasOrder.lt_sub_iff.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) (hg : WittCarryAtlas.HasOrder g m) :
  ↑m < (f - g).trailingDegree ↔ f.coeff m = g.coeff m

WittCarryAtlas.Ternary.IsSign (b : ZMod 3) : Prop

WittCarryAtlas.Ternary.order_of_ne {A B : Polynomial (ZMod 3)} {d e : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B e) (hne : e ≠ 2 * d) (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.HasOrder (B - Polynomial.C b * A ^ 2) (min e (2 * d))

WittCarryAtlas.Ternary.cancels_iff {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d) :
  (B - Polynomial.C b * A ^ 2).coeff (2 * d) = 0 ↔ b = B.coeff (2 * d)

WittCarryAtlas.Ternary.unique_cancelling_sign {A B : Polynomial (ZMod 3)} {d : ℕ} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B (2 * d)) :
  ∃! b, WittCarryAtlas.Ternary.IsSign b ∧ (B - Polynomial.C b * A ^ 2).coeff (2 * d) = 0

WittCarryAtlas.Ternary.order_gt_iff {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B (2 * d)) (hb : WittCarryAtlas.Ternary.IsSign b) :
  ↑(2 * d) < (B - Polynomial.C b * A ^ 2).trailingDegree ↔ b = B.coeff (2 * d)

WittCarryAtlas.Ternary.order_of_other_sign {A B : Polynomial (ZMod 3)} {d : ℕ} {b : ZMod 3}
  (hA : WittCarryAtlas.HasOrder A d) (hB : WittCarryAtlas.HasOrder B (2 * d)) (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : b ≠ B.coeff (2 * d)) : WittCarryAtlas.HasOrder (B - Polynomial.C b * A ^ 2) (2 * d)

WittCarryAtlas.Ternary.tie_iff_orders_ne {A B : Polynomial (ZMod 3)} {d e : ℕ} (hA : WittCarryAtlas.HasOrder A d)
  (hB : WittCarryAtlas.HasOrder B e) :
  e = 2 * d ↔ (B - Polynomial.C 1 * A ^ 2).trailingDegree ≠ (B - Polynomial.C (-1) * A ^ 2).trailingDegree

WittCarryAtlas.Examples.one_step_rise :
  WittCarryAtlas.HasOrder (Polynomial.X ^ 4 + Polynomial.X ^ 5 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2) 5 ∧
    WittCarryAtlas.HasOrder (Polynomial.X ^ 4 + Polynomial.X ^ 5 - Polynomial.C (-1) * (Polynomial.X ^ 2) ^ 2) 4

WittCarryAtlas.Examples.complete_cancellation :
  Polynomial.X ^ 4 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2 = 0 ∧
    (Polynomial.X ^ 4 - Polynomial.C 1 * (Polynomial.X ^ 2) ^ 2).trailingDegree = ⊤ ∧
      WittCarryAtlas.HasOrder (Polynomial.X ^ 4 - Polynomial.C (-1) * (Polynomial.X ^ 2) ^ 2) 4

WittCarryAtlas.Witt.response.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] (x : WittVector p R) (t : R)
  (n : ℕ) : R

WittCarryAtlas.Witt.map_response.{u_1, u_2} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] {S : Type u_2}
  [CommRing S] (f : R →+* S) (x : WittVector p R) (t : R) (n : ℕ) :
  f (WittCarryAtlas.Witt.response x t n) = WittCarryAtlas.Witt.response ((WittVector.map f) x) (f t) n

WittCarryAtlas.Witt.coeff_add_of_zero_below.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (x y : WittVector p R) {n : ℕ} (hy : ∀ i < n, y.coeff i = 0) : (x + y).coeff n = x.coeff n + y.coeff n

WittCarryAtlas.Witt.response_congr.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R] {x y : WittVector p R}
  (t : R) {n : ℕ} (h : ∀ i < n, x.coeff i = y.coeff i) :
  WittCarryAtlas.Witt.response x t n = WittCarryAtlas.Witt.response y t n

WittCarryAtlas.Witt.add_teichmuller_coeff_congr.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  {x y : WittVector p R} (t : R) {n : ℕ} (h : ∀ i ≤ n, x.coeff i = y.coeff i) :
  (x + (WittVector.teichmuller p) t).coeff n = (y + (WittVector.teichmuller p) t).coeff n

WittCarryAtlas.Witt.input {p : ℕ} (w : List (ZMod p)) : WittVector p (Polynomial (ZMod p))

WittCarryAtlas.Witt.input_zero {p : ℕ} (w : List (ZMod p)) : (WittCarryAtlas.Witt.input w).coeff 0 = 1

WittCarryAtlas.Witt.input_interior {p : ℕ} (w : List (ZMod p)) {i : ℕ} (hi : i < w.length) :
  (WittCarryAtlas.Witt.input w).coeff (i + 1) = Polynomial.C w[i]

WittCarryAtlas.Witt.input_padding {p : ℕ} (w : List (ZMod p)) {i : ℕ} (hi : w.length ≤ i) :
  (WittCarryAtlas.Witt.input w).coeff (i + 1) = 0

WittCarryAtlas.Witt.input_append_zero {p : ℕ} (w : List (ZMod p)) :
  WittCarryAtlas.Witt.input (w ++ [0]) = WittCarryAtlas.Witt.input w

WittCarryAtlas.Witt.input_nil {p : ℕ} [Fact (Nat.Prime p)] : WittCarryAtlas.Witt.input [] = 1

WittCarryAtlas.Witt.U {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.A {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.B {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : Polynomial (ZMod p)

WittCarryAtlas.Witt.d {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : ℕ∞

WittCarryAtlas.Witt.e {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) : ℕ∞

WittCarryAtlas.Witt.d_eq_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (n : ℕ) :
  WittCarryAtlas.Witt.d w = ↑n ↔ WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.A w) n

WittCarryAtlas.Witt.e_eq_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (n : ℕ) :
  WittCarryAtlas.Witt.e w = ↑n ↔ WittCarryAtlas.HasOrder (WittCarryAtlas.Witt.B w) n

WittCarryAtlas.Witt.U_eq_coeff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.U w = (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 1)

WittCarryAtlas.Witt.B_eq_sub_coeff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.B w =
    (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 2) -
      (WittCarryAtlas.Witt.input w + (WittVector.teichmuller p) Polynomial.X).coeff (w.length + 1)

WittCarryAtlas.Witt.response_append {p : ℕ} [Fact (Nat.Prime p)] (w v : List (ZMod p)) :
  WittCarryAtlas.Witt.response (WittCarryAtlas.Witt.input (w ++ v)) Polynomial.X (w.length + 1) =
    WittCarryAtlas.Witt.U w

WittCarryAtlas.Ternary.response_one.{u_1} {R : Type u_1} [CommRing R] (t : R) :
  WittCarryAtlas.Witt.response 1 t 1 = -t - t ^ 2

WittCarryAtlas.Ternary.U_nil : WittCarryAtlas.Witt.U [] = -Polynomial.X - Polynomial.X ^ 2

WittCarryAtlas.Ternary.d_nil : WittCarryAtlas.Witt.d [] = 1

WittCarryAtlas.Witt.coeff_add_verschiebung_iterate.{u_1} {p : ℕ} [Fact (Nat.Prime p)] {R : Type u_1} [CommRing R]
  (x y : WittVector p R) (n k : ℕ) : (x + (⇑WittVector.verschiebung)^[n] y).coeff (n + k) = (x.shift n + y).coeff k

WittCarryAtlas.Witt.input_append_digit {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.input (w ++ [b]) =
    WittCarryAtlas.Witt.input w +
      (⇑WittVector.verschiebung)^[w.length + 1] ((WittVector.teichmuller p) (Polynomial.C b))

WittCarryAtlas.Witt.U_append_zero {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.U (w ++ [0]) = WittCarryAtlas.Witt.A w + WittCarryAtlas.Witt.B w

WittCarryAtlas.Witt.U_append_digit {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) (b : ZMod p) :
  WittCarryAtlas.Witt.U (w ++ [b]) =
    WittCarryAtlas.Witt.U (w ++ [0]) +
      WittCarryAtlas.Witt.response ((WittVector.teichmuller p) (WittCarryAtlas.Witt.A w)) (Polynomial.C b) 1

WittCarryAtlas.Ternary.teichmuller_carry.{u_1} {R : Type u_1} [CommRing R] (a b : R) :
  WittCarryAtlas.Witt.response ((WittVector.teichmuller 3) a) b 1 = -(a ^ 2 * b) - a * b ^ 2

WittCarryAtlas.Ternary.U_append_sign (w : List (ZMod 3)) {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.U (w ++ [b]) = WittCarryAtlas.Witt.B w - Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.order_sub_of_ne.{u_1} {K : Type u_1} [Field K] {f g : Polynomial K}
  (hne : f.trailingDegree ≠ g.trailingDegree) : (f - g).trailingDegree = min f.trailingDegree g.trailingDegree

WittCarryAtlas.Ternary.d_append_sign_of_ne {w : List (ZMod 3)} {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : WittCarryAtlas.Witt.e w ≠ 2 * WittCarryAtlas.Witt.d w) :
  WittCarryAtlas.Witt.d (w ++ [b]) = min (WittCarryAtlas.Witt.e w) (2 * WittCarryAtlas.Witt.d w)

WittCarryAtlas.Ternary.d_append_sign_eq_top_iff {b : ZMod 3} (w : List (ZMod 3))
  (hb : WittCarryAtlas.Ternary.IsSign b) :
  WittCarryAtlas.Witt.d (w ++ [b]) = ⊤ ↔ WittCarryAtlas.Witt.B w = Polynomial.C b * WittCarryAtlas.Witt.A w ^ 2

WittCarryAtlas.Ternary.d_append_sign_gt_iff {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) (hb : WittCarryAtlas.Ternary.IsSign b) :
  ↑(2 * n) < WittCarryAtlas.Witt.d (w ++ [b]) ↔ b = (WittCarryAtlas.Witt.B w).coeff (2 * n)

WittCarryAtlas.Ternary.d_append_other_sign {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) (hb : WittCarryAtlas.Ternary.IsSign b)
  (hne : b ≠ (WittCarryAtlas.Witt.B w).coeff (2 * n)) : WittCarryAtlas.Witt.d (w ++ [b]) = ↑(2 * n)

WittCarryAtlas.Ternary.unique_cancelling_digit {w : List (ZMod 3)} {n : ℕ} (hd : WittCarryAtlas.Witt.d w = ↑n)
  (he : WittCarryAtlas.Witt.e w = ↑(2 * n)) :
  ∃! b, WittCarryAtlas.Ternary.IsSign b ∧ ↑(2 * n) < WittCarryAtlas.Witt.d (w ++ [b])

WittCarryAtlas.Ternary.children_ne_iff_finite_tie (w : List (ZMod 3)) :
  WittCarryAtlas.Witt.d (w ++ [1]) ≠ WittCarryAtlas.Witt.d (w ++ [-1]) ↔
    ∃ n, WittCarryAtlas.Witt.d w = ↑n ∧ WittCarryAtlas.Witt.e w = ↑(2 * n)

WittCarryAtlas.Witt.d_append_zero_eq_top_iff {p : ℕ} [Fact (Nat.Prime p)] (w : List (ZMod p)) :
  WittCarryAtlas.Witt.d (w ++ [0]) = ⊤ ↔ WittCarryAtlas.Witt.A w = -WittCarryAtlas.Witt.B w

WittCarryAtlas.Witt.d_append_zero_of_ne {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)}
  (hne : WittCarryAtlas.Witt.d w ≠ WittCarryAtlas.Witt.e w) :
  WittCarryAtlas.Witt.d (w ++ [0]) = min (WittCarryAtlas.Witt.d w) (WittCarryAtlas.Witt.e w)

WittCarryAtlas.Witt.d_append_zero_gt_iff {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)} {n : ℕ}
  (hd : WittCarryAtlas.Witt.d w = ↑n) (he : WittCarryAtlas.Witt.e w = ↑n) :
  ↑n < WittCarryAtlas.Witt.d (w ++ [0]) ↔ (WittCarryAtlas.Witt.A w).coeff n = -(WittCarryAtlas.Witt.B w).coeff n

WittCarryAtlas.Witt.d_append_zero_of_coeff_ne {p : ℕ} [Fact (Nat.Prime p)] {w : List (ZMod p)} {n : ℕ}
  (hd : WittCarryAtlas.Witt.d w = ↑n) (he : WittCarryAtlas.Witt.e w = ↑n)
  (hne : (WittCarryAtlas.Witt.A w).coeff n ≠ -(WittCarryAtlas.Witt.B w).coeff n) : WittCarryAtlas.Witt.d (w ++ [0]) = ↑n

WittCarryAtlas.HasOrder.coeff_sq_succ.{u_1} {K : Type u_1} [Field K] {f : Polynomial K} {m : ℕ}
  (hf : WittCarryAtlas.HasOrder f m) : (f ^ 2).coeff (2 * m + 1) = 2 * f.coeff m * f.coeff (m + 1)

WittCarryAtlas.Certificates.Table : Type

WittCarryAtlas.Certificates.entry (t : WittCarryAtlas.Certificates.Table) (i r k : ℕ) : ℤ

WittCarryAtlas.Certificates.conv (a b : ℕ → ℤ) (k : ℕ) : ℤ

WittCarryAtlas.Certificates.conv_coeff {a b : ℕ → ℤ} {f g : Polynomial ℤ} {N : ℕ} (ha : ∀ i ≤ N, a i = f.coeff i)
  (hb : ∀ i ≤ N, b i = g.coeff i) (k : ℕ) : k ≤ N → WittCarryAtlas.Certificates.conv a b k = (f * g).coeff k

WittCarryAtlas.Certificates.digit (w : List ℤ) (i : ℕ) : ℤ

WittCarryAtlas.Certificates.check (w : List ℤ) (t : WittCarryAtlas.Certificates.Table) (m N : ℕ) : Bool

WittCarryAtlas.Certificates.word (w : List ℤ) : List (ZMod 3)

WittCarryAtlas.Certificates.check_sound {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {m N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t m N = true) {i k : ℕ} (hi : i ≤ m) (hk : k ≤ N) :
  ((WittCarryAtlas.Witt.input (WittCarryAtlas.Certificates.word w) + (WittVector.teichmuller 3) Polynomial.X).coeff
          i).coeff
      k =
    ↑(WittCarryAtlas.Certificates.entry t i 0 k)

WittCarryAtlas.Certificates.A_coeff {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t (w.length + 2) N = true) (k : ℕ) :
  k ≤ N →
    (WittCarryAtlas.Witt.A (WittCarryAtlas.Certificates.word w)).coeff k =
      ↑(WittCarryAtlas.Certificates.entry t (w.length + 1) 0 k)

WittCarryAtlas.Certificates.B_coeff {w : List ℤ} {t : WittCarryAtlas.Certificates.Table} {N : ℕ}
  (h : WittCarryAtlas.Certificates.check w t (w.length + 2) N = true) (k : ℕ) :
  k ≤ N →
    (WittCarryAtlas.Witt.B (WittCarryAtlas.Certificates.word w)).coeff k =
      ↑(WittCarryAtlas.Certificates.entry t (w.length + 2) 0 k - WittCarryAtlas.Certificates.entry t (w.length + 1) 0 k)

WittCarryAtlas.Certificates.first_of_prefix {N : ℕ} {f : Polynomial (ZMod 3)} {a : ℕ → ℤ}
  (h : ∀ k ≤ N, f.coeff k = ↑(a k)) (n : ℕ) (c : ZMod 3) (hn : n ≤ N) (hc : c ≠ 0) (hz : ∀ (k : Fin n), ↑(a ↑k) = 0)
  (he : ↑(a n) = c) : WittCarryAtlas.HasOrder f n ∧ f.coeff n = c

WittCarryAtlas.Certificates.above_of_prefix {N : ℕ} {f : Polynomial (ZMod 3)} {a : ℕ → ℤ}
  (h : ∀ k ≤ N, f.coeff k = ↑(a k)) (hz : ∀ (k : Fin (N + 1)), ↑(a ↑k) = 0) : ↑N < f.trailingDegree

WittCarryAtlas.Examples.witness_1 :
  WittCarryAtlas.Witt.d [1] = 2 ∧
    WittCarryAtlas.Witt.e [1] = 4 ∧ (WittCarryAtlas.Witt.A [1]).coeff 2 = -1 ∧ (WittCarryAtlas.Witt.B [1]).coeff 4 = 1

WittCarryAtlas.Examples.branch_coeffs {b : ZMod 3} (hb : WittCarryAtlas.Ternary.IsSign b) :
  (WittCarryAtlas.Witt.A ([1] ++ [b])).coeff 4 = 1 - b ∧ (WittCarryAtlas.Witt.A ([1] ++ [b])).coeff 5 = -b

WittCarryAtlas.Examples.witness_11 :
  WittCarryAtlas.Witt.d [1, 1] = 5 ∧
    WittCarryAtlas.Witt.e [1, 1] = 6 ∧
      (WittCarryAtlas.Witt.A [1, 1]).coeff 5 = -1 ∧ (WittCarryAtlas.Witt.B [1, 1]).coeff 6 = -1

WittCarryAtlas.Examples.witness_12 :
  WittCarryAtlas.Witt.d [1, 2] = 4 ∧
    WittCarryAtlas.Witt.e [1, 2] = 6 ∧
      (WittCarryAtlas.Witt.A [1, 2]).coeff 4 = -1 ∧ (WittCarryAtlas.Witt.B [1, 2]).coeff 6 = -1
```
