import WittCarryAtlas.Ternary.FineModel17

/-! # A finite coefficient criterion for every pair continuation -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
local notation "Steps" => List (𝔽 × 𝔽)
variable {ds : Steps} {p q r : 𝔽} {g : ℕ}

private theorem order_subst (ht : First t k u) (hk : 0 < k) (hx : x ≠ 0) :
    HasOrder (x.comp t) (x.natTrailingDegree*k) := by
  have hf : First x x.natTrailingDegree x.trailingCoeff :=
    ⟨(trailingDegree_eq_natTrailingDegree hx).ge,rfl,trailingCoeff_nonzero_iff_nonzero.mpr hx⟩
  exact (hf.subst17 ht hk).order

theorem Error17.nonmultiple (ht : First t k u) (hk : 0 < k)
    (he : Error17 (R w^3-x.comp t) n m) (hn : n < m) (hd : ¬k ∣ n) :
    3*(R w).natTrailingDegree ≤ n := by
  by_contra! h
  have hv : Van (R w) (R w).natTrailingDegree := (trailingDegree_eq_natTrailingDegree
    (R_ne_zero w)).ge
  have hf : First (R w^3-x.comp t) n ((R w^3-x.comp t).coeff n) := ⟨he.1,rfl,he.2 hn⟩
  have hg := hf.negate.congr (y := x.comp t) (m := 3*(R w).natTrailingDegree)
    (by apply (hv.pow 3).rewrite_poly; ring) h
  have hx : x ≠ 0 := by
    intro e
    have hh := hg.2.1.trans_ne hg.2.2
    simp [e] at hh
  have hh := ENat.coe_inj.mp (hg.order.symm.trans (order_subst ht hk hx))
  apply hd; rw [hh]; exact dvd_mul_left _ _

theorem Error17.detect (ht : First t k u) (hk : 0 < k)
    (he : Error17 (R w^3-x.comp t) m m) (hc : x.coeff n ≠ 0) (hn : n*k < m) :
    3*(R w).natTrailingDegree < m := by
  have hx : x ≠ 0 := by intro e; simp [e] at hc
  have ho := order_subst ht hk hx
  have hl : x.natTrailingDegree ≤ n := le_of_not_gt fun h => hc
    (le_order_iff.mp (trailingDegree_eq_natTrailingDegree hx).ge n h)
  by_contra! hh
  have hv : Van (R w) (R w).natTrailingDegree := (trailingDegree_eq_natTrailingDegree
    (R_ne_zero w)).ge
  have hu : Van (x.comp t) m := by simpa using ((hv.pow 3).cut hh).sub he.1
  rw [Van,ho,ENat.coe_le_coe] at hu
  exact (not_lt_of_ge hu) ((Nat.mul_le_mul_right k hl).trans_lt hn)

/-- A surviving nontriadic error gives a quantitative bound for all pair extensions. -/
theorem At17.fine_error (hw : At17 w) (hd : depth w = 9*k)
    (hr : Van (R w^3) (466*k)) (hj : 0 < j) (hl : j < 12*k)
    (hf : HasOrder (fine17 (A w) (B w) p q) (486*k+j))
    (hn : ∀ n : ℕ, ¬k ∣ 3^n*j) (hs : validSteps ds) :
    3*(R (pairs17 w ds)).natTrailingDegree ≤ 3^ds.length*(459*k+j) ∧
    9*(R (pairs17 w ds)).natTrailingDegree < 157*depth (pairs17 w ds) := by
  have hk : 0 < k := by omega
  have he : Error17 (fine17 (A w) (B w) p q) (486*k+j) (498*k) :=
    ⟨hf.ge,fun _ => (hasOrder_iff.mp hf).2⟩
  obtain ⟨t,u,ht,h⟩ := hw.fine_track hd hr hj hl.le he
  have hv := h.iterate hs
  have hg := hv.residual
  rw [← pow_comp,← pow_comp,← sub_comp] at hg
  have hl' := Nat.mul_lt_mul_of_pos_left hl (show 0 < 3^ds.length by positivity)
  rw [mul_left_comm] at hl'
  have hu := hg.nonmultiple ht hk (by omega) (by
    intro he'
    have h₀ : k ∣ 459*(3^ds.length*k) := dvd_mul_of_dvd_right (dvd_mul_left _ _) _
    exact hn ds.length ((Nat.dvd_add_iff_right h₀).mpr he'))
  rw [mul_add,mul_left_comm (3^ds.length) 459]
  exact ⟨hu,by rw [hv.2.1]; omega⟩

/-- Long window exhausted. A nonzero model suffices even for the empty continuation. -/
theorem At17.fine_complete (hw : At17 w) (hd : depth w = 9*k)
    (hr : Van (R w^3) (466*k)) (hf : Van (fine17 (A w) (B w) p q) (498*k))
    (hs : validSteps ds) (hn : ds ≠ [] ∨ p ≠ 0 ∨ q ≠ 0) :
    9*(R (pairs17 w ds)).natTrailingDegree < 157*depth (pairs17 w ds) := by
  have hk : 0 < k := by have := depth_pos w; omega
  have he : Error17 (fine17 (A w) (B w) p q) (486*k+12*k) (498*k) :=
    ⟨hf.cut (by omega),fun h => by omega⟩
  obtain ⟨t,u,ht,h⟩ := hw.fine_track hd hr (by omega) le_rfl he
  have hv := h.iterate hs
  have hg := hv.residual
  rw [← pow_comp,← pow_comp,← sub_comp,
    show 459*(3^ds.length*k)+3^ds.length*(12*k) = 471*(3^ds.length*k) by ring] at hg
  obtain ⟨n,hl,hc⟩ := fine_survives (p := p) (q := q) hs hn
  have hu := hg.detect ht hk hc (by rw [← mul_assoc]; exact Nat.mul_lt_mul_of_pos_right hl hk)
  rw [hv.2.1]
  omega


theorem At17.low_run (hw : At17 w) (hl : 27*excess17 w < 7*depth w)
    (hs : validSteps ds) :
    excess17 (pairs17 w ds) = 3^ds.length*excess17 w ∧
    9*(R (pairs17 w ds)).natTrailingDegree < 157*depth (pairs17 w ds) := by
  suffices At17 (pairs17 w ds) ∧ excess17 (pairs17 w ds) = 3^ds.length*excess17 w ∧
      27*excess17 (pairs17 w ds) < 7*depth (pairs17 w ds) by
    obtain ⟨ht,hx,hy⟩ := this
    have he := natTrailingDegree_eq_of_trailingDegree_eq_some ht.R_first.order
    exact ⟨hx,by omega⟩
  induction ds with
  | nil => simpa [pairs17] using And.intro hw hl
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hs
    obtain ⟨hv,hx,hy⟩ := ih ht
    obtain ⟨hu,hd,_⟩ := hv.pair_step hi hc
    have he := (hv.pair_exact hi hc hy).1
    rw [pairs17,List.length_cons,pow_succ',mul_assoc]
    exact ⟨hu,by rw [he,hx],by rw [he,hd]; omega⟩

end WittCarryAtlas.Ternary
