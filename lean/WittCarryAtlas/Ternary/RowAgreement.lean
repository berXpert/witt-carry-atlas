import WittCarryAtlas.Ternary.ScalarTripling
import WittCarryAtlas.Ternary.OpposedStart

/-! # Normalizing by parity without reducing rational rows to field polynomials -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

abbrev depth (w : List 𝔽) := (A w).natTrailingDegree

theorem depth_pos (w : List 𝔽) : 0 < depth w := by
  have h := (d_bounds w).1
  rw [d_eq_natTrailingDegree,show (1 : ℕ∞) = ↑(1 : ℕ) by rfl, ENat.coe_le_coe] at h
  exact h

theorem depth_first (w : List 𝔽) :
    First (A w) (depth w) ((A w).coeff (depth w)) :=
  ⟨(d_eq_natTrailingDegree w).ge,rfl,coeff_natTrailingDegree_ne_zero.mpr (A_ne_zero w)⟩

theorem ghost_B_below (h : N < 3*depth w) : Through N (wordGhost w 1) (B w) :=
  ghost_one_B_of_van w (depth_first w).1 h

theorem AtWeight.via {f : ℚ[X]} {x : 𝒫} (h : Through n f x) :
    AtWeight f n a ↔ Van x n ∧ x.coeff n = a := by
  have he : AgreeThrough 3 n f (rational (zeroLift x)) := by
    intro i hi
    obtain ⟨z,hz,hx⟩ := h i hi
    have hh : (z : ℚ)-(rational (zeroLift x)).coeff i ∈ negligible 3 := by
      rw [rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom,← Int.cast_sub,
        negligible_int,Int.cast_sub,coeff_zeroLift,hx]; simp
    simpa using (negligible 3).add_mem hz hh
  rw [← reduce_zeroLift x,Van,← atWeight_rational]
  exact ⟨fun e => e.congr he.symm, fun e => e.congr he⟩

theorem row_zero_iff : AtWeight (wordGhost w 0) n a ↔ Van (A w) n ∧ (A w).coeff n = a :=
  AtWeight.via (Through.start w n)

theorem row_one_iff (hn : n < 3*depth w) :
    AtWeight (wordGhost w 1) n a ↔ Van (B w) n ∧ (B w).coeff n = a :=
  AtWeight.via (ghost_B_below hn)

def cutoff (b : 𝔽) (j : ℕ) := if b = 0 then 3^(j+1) else triplingLimit j

theorem cutoff_pos (b : 𝔽) (j : ℕ) : 0 < cutoff b j := by
  unfold cutoff
  split
  · positivity
  induction j using Nat.strong_induction_on with
  | h j ih =>
    by_cases h : j < 3
    · interval_cases j <;> decide
    exact (show j-3+3 = j by omega) ▸
      (show 0 < triplingLimit (j-3+3) by rw [triplingLimit]; exact Nat.mul_pos (by decide) (ih _ (by omega)))

theorem scalar_cut (hn : N < cutoff b j) :
    AgreeThrough 3 N (scalarD (j+2) (digitLift b)) (expand ℚ 3 (scalarD j (digitLift b))) := by
  unfold cutoff at hn
  split at hn
  · subst b
    intro i hi
    change (scalarD (j+2) 0).coeff i - (expand ℚ 3 (scalarD j 0)).coeff i ∈ _
    rw [← coeff_sub,← triplingDelta,tripling_zero_digit j (by omega),if_neg (by omega)]
    exact (negligible 3).zero_mem
  · exact scalar_tripling (digitLift_sign (by assumption)) hn

theorem expand_cube (x : 𝒫) : expand 𝔽 3 x = x^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map,frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _

theorem lift_tripling {u : 𝒫} (hv : Van u m) (hn : N < cutoff b j*m) :
    let r := rational (zeroLift u)
    AgreeThrough 3 N ((scalarD (j+2) (digitLift b)).comp r)
      (expand ℚ 3 ((scalarD j (digitLift b)).comp r)) := by
  let v := zeroLift u
  have hh := (scalar_cut (b := b) (j := j) (N := cutoff b j-1)
    (by have := cutoff_pos b j; omega)).comp_zeroLift hv (M := N)
      (by rw [Nat.sub_add_cancel (cutoff_pos _ _)]; exact hn)
  have he : reducePoly 3 (v^3) = reducePoly 3 (expand ℤ 3 v) := by
    rw [map_pow,reducePoly,coe_mapRingHom,map_expand,expand_cube]
  have hr : rational (expand ℤ 3 v) = expand ℚ 3 (rational v) := map_expand
  have ht := ((carryF_congr (b := C (digitLift b)) rfl he (j+1)).sub
    (carryF_congr (b := C (digitLift b)) rfl he j)).agree N
  rw [← scalarD_comp,← scalarD_comp, map_pow,hr,expand_eq_comp_X_pow] at ht
  rw [expand_eq_comp_X_pow,comp_assoc,pow_comp,X_comp] at hh
  dsimp only
  rw [expand_eq_comp_X_pow,comp_assoc]
  exact hh.trans ht

def rowAgree (w : List 𝔽) (j N : ℕ) :=
  AgreeThrough 3 N (wordGhost w (j+2)) (expand ℚ 3 (wordGhost w j))

theorem rowAgree.mono (h : rowAgree w j n) (hm : m ≤ n) : rowAgree w j m :=
  AgreeThrough.mono h hm

theorem expand_agree {f g : ℚ[X]} (h : AgreeThrough 3 N f g) :
    AgreeThrough 3 N (expand ℚ 3 f) (expand ℚ 3 g) := by
  intro i hi
  rw [coeff_expand (by decide : 0 < 3),coeff_expand (by decide : 0 < 3)]
  split
  · exact h _ (by omega)
  · simp

theorem rowAgree.shift (h : rowAgree w (j+1) N) (hn : N < cutoff b j*depth w) :
    rowAgree (w++[b]) j N := by
  have hi := expand_agree (wordGhost_append w b j N)
  rw [map_sub] at hi
  exact (wordGhost_append _ _ _ _).trans
    ((AgreeThrough.sub h (lift_tripling (depth_first w).1 hn)).trans hi.symm)

theorem rowAgree.initial (hu : N < triplingLimit j) (hz : N < 3^(j+1)) :
    rowAgree [] j N := by
  rw [rowAgree,wordGhost_empty,wordGhost_empty,map_sub]
  exact (scalar_cut (b := 0) hz).sub (scalar_tripling (b := 1) (.inl rfl) hu)

end WittCarryAtlas.Ternary
