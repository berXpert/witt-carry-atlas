import WittCarryAtlas.Binomial.SignedGap

/-! # Prescribed signed binomial cancellation on every rational slope -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}
open Ratios
variable {r : ℚ}
set_option maxHeartbeats 1000000

variable {s : 𝔽}

/-- The degree of A divides twice the second exponent in an identity.
This argument uses the full top degrees, avoiding division by two. -/
theorem degree_dvd (hs : s ≠ 0) (hz : residual (A w) (B w) a b s = 0) :
    (A w).natDegree ∣ 2*b := by
  have he := congrArg Polynomial.natDegree (sub_eq_zero.mp hz)
  rw [natDegree_pow,natDegree_C_mul hs,natDegree_pow] at he
  have ht : (B w).natDegree = 3*(A w).natDegree+2 := by
    rw [(A_top w).1,(B_top w).1,pow_succ _ (w.length+1)]
    have : 0 < 3^(w.length+1) := by positivity
    omega
  rw [ht,mul_add,mul_comm b 2] at he
  have hd : (A w).natDegree ∣ b*(3*(A w).natDegree)+2*b := by
    rw [he]
    exact dvd_mul_left _ _
  exact (Nat.dvd_add_right (dvd_mul_of_dvd_right (dvd_mul_left (A w).natDegree 3) b)).mp hd

theorem finite_of_deep (hs : s ≠ 0) (hb : 0 < b) (hd : 2*b < depth w) (a : ℕ) :
    (residual (A w) (B w) a b s).trailingDegree < ⊤ := by
  apply lt_top_iff_ne_top.mpr
  intro h
  have ht := Nat.le_of_dvd (by omega : 0 < 2*b) (degree_dvd hs (trailingDegree_eq_top.mp h))
  exact hd.not_ge ((A w).natTrailingDegree_le_natDegree.trans ht)

theorem Gap.residual_window (hg : Gap w h) (ht : b*secondDepth w = a*depth w)
    (hs : s*lowSign w^a = secondSign w^b) :
    Van (residual (A w) (B w) a b s) (a*depth w+h) := by
  have power {x : 𝒫} (hx : Van (x-1) h) (k : ℕ) : Van (x^k-1) h := by
    rw [← show (1:𝒫)^k = 1 from one_pow _,← geom_sum₂_mul]
    exact hx.left _
  apply (window_iff (depth_first w) (second_first w) ht hs).mpr
  intro j hj
  exact ((power hg.2 b).eq j hj).trans ((power hg.1 a).eq j hj).symm

/-- D7, with independent lower bounds on depth and excess. -/
theorem prescribed_sign (hb : 0 < b) (hle : b ≤ a) (hab : Nat.Coprime a b)
    (hs : s ≠ 0) (hh : 0 < h) (n : ℕ) :
    ∃ w : List 𝔽, w ≠ [] ∧ n ≤ depth w ∧ b*secondDepth w = a*depth w ∧
      s*lowSign w^a = secondSign w^b ∧ Gap w h ∧
      ↑(a*depth w+h) ≤ (residual (A w) (B w) a b s).trailingDegree ∧
      (residual (A w) (B w) a b s).trailingDegree < ⊤ := by
  obtain ⟨w,ht,hd,hy,hg⟩ := signed_gap hb hle hab hs (max n (2*b+1)) h hh
  refine ⟨w,?_,by omega,ht,hy,hg,hg.residual_window ht hy,
    finite_of_deep hs hb (by omega) a⟩
  intro hw
  have hp : depth w ≤ 2 := by
    apply (A w).natTrailingDegree_le_natDegree.trans
    rw [(A_top w).1,hw]
    decide
  omega

/-- D7 in terms of the original extended orders and the actual polynomial. -/
theorem prescribed_orders (hb : 0 < b) (hle : b ≤ a) (hab : Nat.Coprime a b)
    (hs : s ≠ 0) (hh : 0 < h) :
    ∃ w : List 𝔽, w ≠ [] ∧ 0 < d w ∧ d w < ⊤ ∧ 0 < e w ∧ e w < ⊤ ∧
      (b : ℕ∞)*e w = (a : ℕ∞)*d w ∧
      (a : ℕ∞)*d w+h ≤ (B w^b-C s*A w^a).trailingDegree ∧
      (B w^b-C s*A w^a).trailingDegree < ⊤ := by
  obtain ⟨w,hw,_,ht,_,_,hl,hu⟩ := prescribed_sign hb hle hab hs hh 0
  obtain ⟨h₁,h₂,h₃,h₄⟩ := positive_orders w
  refine ⟨w,hw,h₁,h₂,h₃,h₄,?_,?_,hu⟩
  · rw [d_eq_natTrailingDegree,e_eq_natTrailingDegree,← Nat.cast_mul,← Nat.cast_mul]
    exact congrArg Nat.cast ht
  · rw [d_eq_natTrailingDegree,← Nat.cast_mul,← Nat.cast_add]
    exact hl

end WittCarryAtlas.Binomial
