# Verification status

**Milestones 01 and 02 are complete.** The ternary empty word has response
$-X-X^2$ and first order 1 under genuine Witt addition. The two milestone 01
examples remain polynomial examples, with no claim of realization by a word.
All proved results have only the displayed hypotheses and no unresolved dependencies.

| Milestone | Depends on | Scope | Status |
|---|---|---|---|
| 01 | mathlib polynomials | Finite orders and the unique cancelling sign | Proved for polynomials |
| 02a | mathlib Witt vectors | [Response](WittCarryAtlas/Witt/Response.lean), locality and change of ring | Proved for every prime and commutative ring |
| 02b | 01, 02a | [Word encoding and orders](WittCarryAtlas/Witt/Experiment.lean) | Proved for Witt words over every prime field |
| 02c | 01, 02a, 02b | [Empty ternary response](WittCarryAtlas/Ternary/Empty.lean) and its order | Proved for the empty Witt word |
| 03 | 01, 02a, 02b | Derive the child recurrence and apply the polynomial theorems | Open |

## Scope and interpretation

- **Experiment** refers to [README, The experiment](../README.md#the-experiment).
- **Classification** refers to [Ternary Witt carries, Classification](../ternary/cancellation/cancellation.md#classification) and its [tie definition](../ternary/cancellation/cancellation.md#the-result).
- **Examples** refers to [the proof plan](../LEAN-PLAN.md), milestone 01, item 3.
- **Setup** refers to [the run law, Setup](../ternary/orders/run-law.md#setup) and [the response definition](../foundations/witt-response-proof.md#result).
- **Lift** refers to [the response proof, §1](../foundations/witt-response-proof.md#1-make-the-carry-polynomial-precise) and the empty-word target in [the proof plan](../LEAN-PLAN.md), milestone 02.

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

**Open for Witt words.** Milestone 03 still needs $U(wb)=B(w)-bA(w)^2$
for $p=3$ and $b=±1$, with finite orders established wherever needed.
No general nonvanishing result, spacing law or [open conjecture](../OPEN-QUESTIONS.md)
is claimed.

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
| Setup | `WittCarryAtlas.Witt.coeff_add_of_zero_below` | If $y_i=0$ for $i<n$, then $(x+y)_n=x_n+y_n$ | `eq_iterate_verschiebung`, `iterate_map_add`, `coeff_add_of_disjoint`, `add_coeff_zero` | Proved for Witt vectors |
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
| Lift | `WittCarryAtlas.Ternary.response_one` | $p=3$, any commutative $R$, $t∈R ⇒ u_1(1,t)=-t-t^2$ | `integral_response`, `map_response` | Proved for Witt vectors |
| Lift | `WittCarryAtlas.Ternary.U_nil` | $p=3 ⇒ U([])=-X-X^2$ in $𝔽_3[X]$ | `input_nil`, `response_one` | Proved for Witt words |
| Lift | `WittCarryAtlas.Ternary.d_nil` | $p=3 ⇒ d([])=1$ | `U_nil`, `HasOrder.sub_of_ne`, `trailingDegree_X_pow` | Proved for Witt words |

### Integral calculation and future comparisons

In `integral_response`, let $s=1+[X]$ over $ℤ[X]$. Applying
`ghostComponent 1` to the sum and expanding `wittPolynomial_one` gives
$3s_1+(1+X)^3=1+X^3$. Cancel the nonzero factor 3 in the integral
domain $ℤ[X]$. The result is $s_1=-X-X^2$. Then `map_response` transports
the identity along the ring homomorphism $ℤ[X]→R$ sending $X$ to $t$.
For the atlas, $R=𝔽_3[X]$ and $t=X$ remains formal. This argument needs
neither a division in characteristic three nor injectivity of a ghost map.

No alternate recurrence is used. Any future proposed response $F_p(w)$ must
satisfy $F_p(w)=U(w)$ for every prime and word in its claimed domain.
For a recurrence defined on every coordinate the corresponding goal is
$F_p(x,t,n)=u_n(x,t)$ under its stated input hypotheses. A recurrence
using integral lifts also needs integrality and independence of lift
where applicable. Those comparisons remain open for the experimental code.

## Verification

[Build instructions and pins](README.md#build-and-audit) use Lean and mathlib v4.30.0.

| Command | Observed result |
|---|---|
| `lake build` in `lean/` | Build completed successfully (1933 jobs). |
| `lake env lean Audit.lean` in `lean/` | All 35 public theorems and eight of the nine definitions report exactly `propext`, `Classical.choice`, `Quot.sound`. `HasOrder` reports only `propext` and `Quot.sound`. |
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
```
