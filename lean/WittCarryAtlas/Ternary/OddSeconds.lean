import WittCarryAtlas.Ternary.ZeroTail
import WittCarryAtlas.Ternary.FiniteRows

/-! # The exact signed second response along the all-zero ray -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}
variable {j i m k : ℕ}

private def startTest (s z n : ℕ) (b : 𝔽) : Prop :=
  Rows.labels 15 5 s z = (1,n) ∧ Rows.head 15 5 s 1 = 2 ∧
    (Rows.head 15 5 z n : 𝔽) = (Rows.head 15 5 s n : 𝔽) + b

private theorem start_read {z : ℕ} (hs : Rows.Sim 15 5 w s)
    (hz : Rows.Sim 15 5 (w++[0]) z) (hn : n ≤ 15) (ht : startTest s z n b) :
    depth w = 1 ∧ lowSign w = -1 ∧ secondDepth w = n ∧ secondSign w = b := by
  obtain ⟨hl,ha,hb⟩ := ht
  rw [hs.labels hz (by decide),cappedPair,Prod.mk.injEq] at hl
  have hd : depth w = 1 := by omega
  have he : secondDepth w = n := by omega
  rw [hs.head_eq (by decide) (by decide)] at ha
  rw [hz.head_eq (by decide) hn,hs.head_eq (by decide) hn,ZMod.natCast_zmod_val,
    ZMod.natCast_zmod_val,show A (w++[0]) = A w+B w from U_append_zero _,coeff_add] at hb
  refine ⟨hd,?_,he,by rw [secondSign,he]; exact add_left_cancel hb⟩
  rw [lowSign,hd,← ZMod.natCast_zmod_val ((A w).coeff 1),ha]
  decide

set_option maxHeartbeats 2000000 in
private theorem computed :
    let s := Rows.initial 15 5
    let f := fun t => Rows.step 15 5 t 0
    startTest s (f s) 4 (-1) ∧ startTest (f s) (f (f s)) 10 (-1) ∧
    startTest (f (f s)) (f (f (f s))) 15 1 := by
  unfold startTest
  decide +kernel

theorem zero_starts :
    (depth [] = 1 ∧ lowSign [] = -1 ∧ secondDepth [] = 4 ∧ secondSign [] = -1) ∧
    (depth [0] = 1 ∧ lowSign [0] = -1 ∧ secondDepth [0] = 10 ∧ secondSign [0] = -1) ∧
    (depth [0,0] = 1 ∧ lowSign [0,0] = -1 ∧ secondDepth [0,0] = 15 ∧ secondSign [0,0] = 1) := by
  have hs := Rows.initial_sim 15 5
  have ht := hs.step (by decide) (by decide) 0
  have hu := ht.step (by decide) (by decide) 0
  have hv := hu.step (by decide) (by decide) 0
  exact ⟨start_read hs ht (by decide : 4 ≤ 15) computed.1,
    start_read ht hu (by decide : 10 ≤ 15) computed.2.1,
    start_read hu hv (by decide : 15 ≤ 15) computed.2.2⟩

private theorem empty_growth (hj : 2 ≤ j) : 15+2*(j-1) < H (j+3) := by
  induction j, hj using Nat.le_induction with
  | base => decide
  | succ j hj ih =>
    have := H_step_cost (j+3)
    rw [show j+1+3 = j+3+1 by omega]
    omega

theorem empty_error_low (hH : i < H (j+1)) (hp : i < 3^j) :
    AtWeight (errorRow [] j) i 0 := by
  apply error_from_ghost _ (by rw [initial_depth,mul_one]; exact hp)
  rw [wordGhost_empty]
  have hz : AtWeight (scalarD j 0) i 0 := by
    intro t ht
    rw [scalarD_zero_digit,coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X_pow,
      if_neg (by rw [pow_succ]; omega),if_neg (by omega)]
    exact ⟨0,by simp,by simp⟩
  simpa using hz.sub ((scalar_unit_at (b := 1) one_ne_zero j).lower hH)

theorem empty_error_bound (hj : 2 ≤ j) (hi : i < H (j+1)) :
    AtWeight (errorRow [] j) i 0 := by
  have hx : H (j+1) ≤ 3^j := by
    clear hi
    induction j, hj using Nat.le_induction with
    | base => decide
    | succ j hj ih =>
      have h := H_step (j+1+1)
      rw [show j+1+1+1 = j+3 by omega,H] at h
      rw [pow_succ]
      omega
  exact empty_error_low hi (hi.trans_le hx)

theorem two_zero_tail : zeroTail [0,0] := by
  obtain ⟨⟨hd,_,he,_⟩,⟨hd',_,he',_⟩,hd'',_,he'',_⟩ := zero_starts
  refine ⟨by omega,?_⟩
  intro j hj
  rw [hd'',he'',mul_one]
  have ht := triple_gap hj
  apply error_shift_low (w := [0]) (by omega) (by rw [hd',mul_one]; omega)
  apply error_shift_low (w := []) (by omega) (by rw [hd,mul_one,pow_succ]; omega)
  exact empty_error_bound (by omega) (empty_growth hj)

theorem odd_seconds (g : ℕ) :
    let w := List.replicate (2+g) (0 : 𝔽)
    depth w = 1 ∧ lowSign w = -1 ∧ secondDepth w = 15+2*g ∧ secondSign w = (-1)^g := by
  obtain ⟨hd,ha,he,hb⟩ := zero_starts.2.2
  have h := two_zero_tail.iterate g
  have hx : List.replicate (2+g) (0 : 𝔽) = gap [0,0] g := by
    rw [gap_eq,List.replicate_add]; rfl
  dsimp only
  rw [hx,h.1,h.2.1,h.2.2.1,h.2.2.2.1,hd,ha,he,hb,mul_one,mul_one]
  exact ⟨rfl,rfl,rfl,rfl⟩


/-- An explicit family of first depth one, including every odd order from fifteen. -/
theorem odd_second_word (hn : 15 ≤ n) (ho : Odd n) :
    let w := List.replicate ((n-11)/2) (0 : 𝔽)
    depth w = 1 ∧ lowSign w = -1 ∧ secondDepth w = n ∧ secondSign w = (-1)^((n-15)/2) := by
  obtain ⟨k,hk⟩ := ho
  have h := odd_seconds ((n-15)/2)
  dsimp only at h ⊢
  rwa [show 2+(n-15)/2 = (n-11)/2 by omega,show 15+2*((n-15)/2) = n by omega] at h

theorem second_power_three (hj : 3 ≤ j) :
    secondDepth (List.replicate ((3^j-11)/2) (0 : 𝔽)) = 3^j := by
  have := Nat.pow_le_pow_right (by decide : 0 < 3) hj
  exact (odd_second_word (n := 3^j) (by omega) ((by decide : Odd (3:ℕ)).pow)).2.2.1

end WittCarryAtlas.Ternary
