import WittCarryAtlas.Binary.CubicTable
import WittCarryAtlas.Binary.Branches

/-! # Transport of the cubic table through genuine normalized Witt rows -/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt


def forecast (s : Fin 7) (j i : ℕ) : ℚ :=
  match j with
  | 0 => jet s i
  | 1 => (twiceAux s i : ℚ)/2
  | _ => 0

def tracks (w : List ℤ) (s : Fin 7) : Prop :=
  ∀ j i, i ≤ 3 → (normalized (row (integralSuffix 2 w)) j).coeff i -
    forecast s j i ∈ negligible 2

private theorem half_gap {a b : ℤ} (h : 4 ∣ a-2*b) :
    (a : ℚ)/2 - b ∈ negligible 2 := by
  obtain ⟨c,hc⟩ := h
  refine ⟨1,by decide,c,?_⟩
  have ht := congrArg (Int.castRingHom ℚ) hc
  simp at ht
  push_cast
  linarith

private theorem quarter_gap {a b : ℤ} (h : 8 ∣ a-2*b) :
    (a : ℚ)/4 - b/2 ∈ negligible 2 := by
  obtain ⟨c,hc⟩ := h
  refine ⟨1,by decide,c,?_⟩
  have ht := congrArg (Int.castRingHom ℚ) hc
  simp at ht
  push_cast
  linarith

theorem tracks_empty : tracks [] 0 := by
  intro j i hi
  rw [normalized_empty]
  have hx : ∀ t ≤ 3, jet 0 t = (X : ℤ[X]).coeff t := by
    intro t ht; interval_cases t <;> simp [jet,coeff_X]
  have hc (b : ℤ) := correction_coeff hx b j i hi
  have he := table_initial ⟨i,by omega⟩
  have h₀ := hc 0
  have h₁ := hc 1
  rw [map_zero] at h₀
  rw [map_one] at h₁
  rw [coeff_sub,coeff_sub,coeff_sub,
    show ∀ a b c d : ℚ, a-b-(c-d) = (d-c)-(b-a) by intros; ring,h₁,h₀]
  match j with
  | 0 =>
    convert half_gap he.1 using 1
    simp only [forecast,Int.cast_sub]; norm_num; ring
  | 1 =>
    convert quarter_gap he.2 using 1
    simp only [forecast,Int.cast_sub]; norm_num; ring
  | j+2 =>
    rw [← h₀,← h₁,forecast,sub_zero]
    have h := ((high_scalar (by omega : 2 ≤ j+2) 1 (.inr rfl)).sub
      (high_scalar (by omega : 2 ≤ j+2) 0 (.inl rfl))) i hi
    rw [map_one,map_zero,coeff_sub,coeff_sub] at h
    convert h using 1
    ring
    all_goals omega

theorem tracks_coeff {s : Fin 7} {w : List ℤ} (h : tracks w s) (i : ℕ) (hi : i ≤ 3) :
    (reducePoly 2 ((integralSuffix 2 w).coeff 0)).coeff i = (jet s i : ZMod 2) := by
  have he := h 0 i hi
  rw [normalized_zero,row_zero,rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom,
    forecast,← Int.cast_sub,negligible_int,Int.cast_sub,sub_eq_zero] at he
  simpa only [reducePoly,coe_mapRingHom,coeff_map,Int.coe_castRingHom] using he

theorem tracks_step {s : Fin 7} {w : List ℤ} (h : tracks w s) (b : Bool) :
    tracks (w++[(b.toNat : ℤ)]) (step s b) := by
  let u := (integralSuffix 2 w).coeff 0
  let v := zeroLift (reducePoly 2 u)
  have hv : ∀ i ≤ 3, jet s i = v.coeff i := by
    intro i hi
    dsimp only [v,u]
    rw [coeff_zeroLift, tracks_coeff h i hi]
    have he : jet s i = 0 ∨ jet s i = 1 := jet_bit s ⟨i,by omega⟩
    rcases he with he|he <;> rw [he] <;> decide
  have hz : v.coeff 0 = 0 := by
    rw [← hv 0 (by decide)]
    exact (by decide : ∀ t : Fin 7, jet t 0 = 0) s
  intro j i hi
  let t : ℤ := b.toNat
  have ht : t = 0 ∨ t = 1 := by cases b <;> decide
  have hr := h (j+1) i hi
  have hd := ((carryF_congr (b := C t) rfl (reduce_zeroLift (reducePoly 2 u)).symm j).sub
    (carryF_congr (b := C t) rfl (reduce_zeroLift (reducePoly 2 u)).symm (j+1))).agree 3 i hi
  rw [coeff_sub,coeff_sub] at hd
  have hs : forecast s (j+1) i + ((carryF 2 j (C t) v).coeff i -
      (carryF 2 (j+1) (C t) v).coeff i) - forecast (step s b) j i ∈ negligible 2 := by
    have he := table_step s b ⟨i,by omega⟩
    match j with
    | 0 =>
      rw [correction_coeff hv t 0 i hi]
      convert half_gap he.1 using 1
      simp only [forecast,t,Int.cast_add]; norm_num; ring
    | 1 =>
      rw [correction_coeff hv t 1 i hi]
      convert quarter_gap he.2 using 1
      simp only [forecast,t]; norm_num
    | j+2 =>
      rw [forecast,forecast,zero_add,sub_zero]
      exact high_carry (by omega : 2 ≤ j+2) ht hz i hi
      all_goals omega
  rw [normalized_append,coeff_add,coeff_sub]
  convert (negligible 2).add_mem ((negligible 2).add_mem hr hd) hs using 1
  dsimp only [t,u,v]
  ring

def state (w : List (ZMod 2)) : Fin 7 := w.foldl (fun s a => step s (decide (a = 1))) 0

theorem state_append (w : List (ZMod 2)) (b : ZMod 2) :
    state (w++[b]) = step (state w) (decide (b = 1)) := by simp [state]

theorem cubic_coeff (w : List (ZMod 2)) (i : ℕ) (hi : i ≤ 3) :
    (A w).coeff i = (jet (state w) i : ZMod 2) := by
  let f (a : ZMod 2) : ℤ := (decide (a = 1)).toNat
  have ht : tracks (w.map f) (state w) := by
    induction w using List.reverseRec with
    | nil => exact tracks_empty
    | append_singleton w b ih =>
      rw [List.map_append,List.map_singleton,state_append]
      exact tracks_step ih _
  have hm : (w.map f).map (Int.castRingHom (ZMod 2)) = w := by
    rw [List.map_map]
    have he : (Int.castRingHom (ZMod 2)) ∘ f = id := by
      funext a; rcases bit a with rfl|rfl <;> decide
    rw [he,List.map_id]
  have hh := tracks_coeff ht i hi
  rw [reducePoly,← WittVector.map_coeff,reduce_integralSuffix,hm,List.length_map,
    shift_coeff,Nat.add_zero,← U_eq_coeff] at hh
  exact hh

end WittCarryAtlas.Binary
