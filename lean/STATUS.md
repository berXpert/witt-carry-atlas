# Verification status

**Milestone 01 is complete for polynomials.** All results below are unconditional
apart from the displayed mathematical hypotheses. None has an unresolved proof
dependency. The examples are polynomial identities, with no claim of realization
by a word.

## Scope and interpretation

- **Experiment** refers to [README, The experiment](../README.md#the-experiment).
- **Classification** refers to [Ternary Witt carries, Classification](../ternary/cancellation/cancellation.md#classification) and its [tie definition](../ternary/cancellation/cancellation.md#the-result).
- **Examples** refers to [the proof plan](../LEAN-PLAN.md), milestone 01, item 3.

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

**Open for Witt words.** To apply the classification to words one must define
$U$ using Witt addition, put $A=U(w)$ and $B=U(w0)-U(w)$, prove
$U(wb)=B-bA^2$ for the two signs, and establish finite orders wherever
required. The top-term argument in Classification is separate from the
polynomial lemma. Milestones 02 and 03 address the definitions and recurrence.
No result here proves a spacing law or any of the [open conjectures](../OPEN-QUESTIONS.md).

## Result index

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

## Verification

[Build instructions and pins](README.md#build-and-audit) use Lean and mathlib v4.30.0.

| Command | Observed result |
|---|---|
| `lake build` in `lean/` | Build completed successfully (1892 jobs). |
| `lake env lean Audit.lean` in `lean/` | All 18 public theorems and `IsSign` report exactly `propext`, `Classical.choice`, `Quot.sound`. `HasOrder` reports only `propext` and `Quot.sound`. |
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
```
