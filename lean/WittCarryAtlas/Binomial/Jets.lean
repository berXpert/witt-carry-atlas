import WittCarryAtlas.Binomial.SafeProgram

/-! # Relative monomial windows for finishing operations -/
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
variable {x y : 𝒫} {m k j : ℕ} {α β : 𝔽}

/-- Agreement with the signed monomial below degree n+h. The sign may vanish
when several contributions tie. -/
def Jet (x : 𝒫) (n : ℕ) (α : 𝔽) (h : ℕ) := Van (x - C α*X^n) (n+h)

theorem jet_iff (hx : First x n α) :
    Jet x n α h ↔ Van (unitPart x n α - 1) h := by
  rw [Jet,← strip_iff (d := n) (h := h) hx.2.2,← (normalize hx).1,mul_one]

theorem Jet.first (hx : Jet x n α h) (hα : α ≠ 0) (hh : 0 < h) : First x n α := by
  have hf := (first_X17 n).scale hα
  rw [mul_one] at hf
  exact hf.congr hx (by omega)

theorem Jet.van (hx : Jet x n α h) : Van x n :=
  Van.perturb hx ((first_X17 n).1.left _) (by omega)

theorem Jet.cut (hx : Jet x n α h) (hk : k ≤ h) : Jet x n α k :=
  Van.cut hx (by omega)

theorem Jet.transfer (hx : Jet x n α h) (hv : Van (y-x) m) (hl : n+h ≤ m) :
    Jet y n α h := (hv.cut hl).trans hx

theorem Jet.add (hx : Jet x n α h) (hy : Jet y n β h) : Jet (x+y) n (α+β) h := by
  unfold Jet at *
  rw [map_add,add_mul,add_sub_add_comm]
  exact hx.add hy

theorem Jet.sub (hx : Jet x n α h) (hy : Jet y n β h) : Jet (x-y) n (α-β) h := by
  unfold Jet at *
  rw [map_sub,sub_mul,sub_sub_sub_comm]
  exact hx.sub hy

theorem Jet.scale (hx : Jet x n α h) (β : 𝔽) : Jet (C β*x) n (β*α) h := by
  unfold Jet at *
  rw [map_mul,mul_assoc,← mul_sub]
  exact hx.left _

theorem Jet.mul (hx : Jet x n α h) (hy : Jet y m β h) : Jet (x*y) (n+m) (α*β) h := by
  have ha := hx.van
  unfold Jet at *
  have hv := hx.mul ((first_X17 m).1.left (C β))
  rw [show n+h+m = n+m+h by omega] at hv
  have hu := ha.mul hy
  rw [← add_assoc] at hu
  rw [map_mul,pow_add,mul_mul_mul_comm]
  convert hu.add hv using 1
  ring

theorem Jet.sq (hx : Jet x n α h) (hα : α ≠ 0) : Jet (x^2) (2*n) 1 h := by
  have ht := hx.mul hx
  rw [← pow_two,← pow_two,unit_sq hα,← two_mul] at ht
  exact ht

theorem Jet.cube (hx : Jet x n α h) : Jet (x^3) (3*n) α (3*h) := by
  unfold Jet at *
  have ht := hx.cube
  rw [mul_pow,cube_const,← pow_mul,Nat.mul_comm n 3,Nat.mul_add] at ht
  exact ht

theorem Jet.third (hx : Jet x n α h) : Jet (x^3) (3*n) α h :=
  hx.cube.cut (by omega)

theorem Jet.zero (hx : Van x m) (hn : n+h ≤ m) : Jet x n 0 h := by
  simpa [Jet] using hx.cut hn

theorem Gap.jets (hg : Gap w h) :
    Jet (A w) (depth w) (lowSign w) h ∧ Jet (B w) (secondDepth w) (secondSign w) h :=
  ⟨(jet_iff (depth_first w)).mpr hg.1,(jet_iff (second_first w)).mpr hg.2⟩

theorem jet_pair (ha : Jet (A w) n α h) (hb : Jet (B w) m β h)
    (hα : α ≠ 0) (hβ : β ≠ 0) (hh : 0 < h) :
    depth w = n ∧ secondDepth w = m ∧ lowSign w = α ∧ secondSign w = β ∧ Gap w h := by
  obtain ⟨hd,hx⟩ := (ha.first hα hh).depth_sign
  obtain ⟨he,hy⟩ := (hb.first hβ hh).second_sign
  refine ⟨hd,he,hx,hy,?_⟩
  unfold Gap unitA unitB
  rw [hd,he,hx,hy]
  exact ⟨(jet_iff (ha.first hα hh)).mp ha,(jet_iff (hb.first hβ hh)).mp hb⟩

theorem low_ne (w : List 𝔽) : lowSign w ≠ 0 := (depth_first w).2.2

theorem high_ne (w : List 𝔽) : secondSign w ≠ 0 := (second_first w).2.2

/-- Any requested gap and depth at a prescribed ratio and signs. -/
def Rich (r : ℚ) (i c : 𝔽) :=
  ∀ n h : ℕ, 0 < h → ∃ w, ratio w = r ∧ n ≤ depth w ∧ lowSign w = i ∧
    secondSign w = c ∧ Gap w h

end WittCarryAtlas.Binomial
