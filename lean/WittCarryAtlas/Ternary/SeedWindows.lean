import WittCarryAtlas.Ternary.Small17

/-! # From the short certificate to the 18/17 pivot -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

open Certificates

private theorem seed_x (ha : Van x 16) (hb : Van y 24)
    (hh : ∀ i ≤ 21, x.coeff (i+16) = seedP i ∧ y.coeff (i+24) = seedH i) :
    Van (x^3-y^2-x^2*y-(X^68+X^69)) 70 := by
  obtain ⟨f,hf⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp ha)
  obtain ⟨g,hg⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp hb)
  simp only [hf,hg,coeff_X_pow_mul] at hh
  have hp := fun i hi => (hh i hi).1
  have hq := fun i hi => (hh i hi).2
  have he : Van (f^2*f-g^2-X^8*(f^2*g)-(X^20+X^21)) 22 := by
    apply Van.of_eq
    intro i hi
    have ht := checkX ⟨i,by omega⟩
    dsimp only [shortX] at ht
    rw [coeff_sub,coeff_sub,mul_prefix (square_prefix hp) hp _ (by omega),
      square_prefix hq _ (by omega),coeff_X_pow_mul',coeff_add,coeff_X_pow,coeff_X_pow]
    rw [Int.cast_sub,Int.cast_sub] at ht
    split
    · rw [mul_prefix (square_prefix hp) hq _ (by omega)]
      rw [if_pos (by omega)] at ht
      rw [ht]
      split_ifs <;> first | omega | simp_all only [add_zero,zero_add]
    · rw [if_neg (by omega),Int.cast_zero] at ht
      rw [ht]
      simp [show ¬20 ≤ i by omega,show i ≠ 20 by omega,show i ≠ 21 by omega]
  have hv : Van (X^48 : 𝒫) 48 := le_order_iff.mpr fun i hi => by
    rw [coeff_X_pow,if_neg (by omega)]
  apply (hv.mul he).rewrite_poly
  rw [hf,hg]
  ring

private theorem seed_y (ha : Van x 16) (hb : Van y 24)
    (hh : ∀ i ≤ 21, x.coeff (i+16) = seedP i ∧ y.coeff (i+24) = seedH i) :
    Van ((y-x^2)^3-(X^72-X^81)) 82 := by
  have ht : Van (y-(X^24-X^27)) 28 := by
    apply Van.of_eq
    intro i hi
    rw [coeff_sub,coeff_X_pow,coeff_X_pow]
    by_cases hl : i < 24
    · rw [le_order_iff.mp hb i hl,if_neg (by omega),if_neg (by omega),sub_zero]
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (show 24 ≤ i by omega)
    rw [add_comm 24,(hh j (by omega)).2]
    have hj : j ≤ 3 := by omega
    interval_cases j <;> decide
  have hu : Van (y-x^2-(X^24-X^27)) 28 := by
    rw [sub_right_comm]; exact ht.sub ((ha.pow 2).cut (by decide))
  have hh' := hu.cube
  rw [sub_pow_char (X^24 : 𝒫) (X^27)] at hh'
  apply (hh'.cut (by decide : 82 ≤ 3*28)).rewrite_poly
  ring

abbrev pivot17 := short17++[1,1]

theorem seed_windows :
    Safe pivot17 ∧ Van (A pivot17-(X^68+X^69)) 70 ∧ Van (B pivot17-(X^72-X^81)) 82 := by
  obtain ⟨hd,he,hh⟩ := short_data
  have hs := Examples.safe_below72 (w := short17) (by omega)
  have hu : unitEnd short17 := ⟨[1,0,2,0,2],1,one_ne_zero,rfl⟩
  obtain ⟨hx,hy⟩ := half_pair hs hu (by omega) (b := 1) one_ne_zero
  rw [map_one,one_mul] at hx hy
  have ha := (depth_first short17).1.cut hd.ge
  have hb := (second_first short17).1.cut he.ge
  exact ⟨(hs.unit one_ne_zero).unit one_ne_zero,
    (hx.cut (by omega)).trans (seed_x ha hb hh), (hy.cut (by omega)).trans (seed_y ha hb hh)⟩


private theorem xp (n : ℕ) : First (X^n : 𝒫) n 1 :=
  ⟨le_order_iff.mpr fun i hi => by rw [coeff_X_pow,if_neg (by omega)],
    by simp,one_ne_zero⟩

private theorem seed_diff (hx : Van (x-(X^68+X^69)) 70) (hy : Van (y-(X^72-X^81)) 82) :
    First (x^18-y^17) 1233 1 := by
  have h₁ : Van (x^9-(X^612+X^621)) 630 := by
    have h := hx.cube.cube
    rw [add_pow_char,add_pow_char] at h
    apply h.rewrite_poly
    ring
  have h₂ := (xp 612).1.add ((xp 621).1.cut (by decide))
  have h₃ := h₁.squares (h₁.perturb h₂ (by decide)) h₂
  have h₄ : Van (y-X^72) 81 := by
    apply ((hy.cut (by decide : 81 ≤ 82)).sub (xp 81).1).rewrite_poly
    ring
  have h₅ := (h₄.raise (xp 72).1 (by decide) 4).cube
  have h₆ : Van (y^2-((X^72)^2+X^72*X^81)) 154 := by
    apply (((h₄.pow 2).cut (by decide : 154 ≤ 2*81)).sub ((xp 72).1.mul hy)).rewrite_poly
    grind only
  have h₇ := h₅.mul ((h₄.perturb (xp 72).1 (by decide)).pow 2)
  have h₈ := (xp 1080).1.mul h₆
  apply (xp 1233).congr (m := 1234) _ (by decide)
  apply ((((h₃.cut (by decide : 1234 ≤ 630+612)).add ((xp 1242).1.cut (by decide))).sub
    (h₇.cut (by decide))).sub h₈).rewrite_poly
  ring

theorem pivot_data :
    EntryBase pivot17 ∧ depth pivot17 = 68 ∧ secondDepth pivot17 = 72 ∧
    lowSign pivot17 = 1 ∧ secondSign pivot17 = 1 ∧
    First (A pivot17^18-B pivot17^17) 1233 1 := by
  obtain ⟨hs,hx,hy⟩ := seed_windows
  have hx' : Van (A pivot17-X^68) 69 := by
    apply ((hx.cut (by decide : 69 ≤ 70)).add (xp 69).1).rewrite_poly
    ring
  have hy' : Van (B pivot17-X^72) 81 := by
    apply ((hy.cut (by decide : 81 ≤ 82)).sub (xp 81).1).rewrite_poly
    ring
  obtain ⟨hd,ha⟩ := ((xp 68).congr hx' (by decide)).depth_sign
  obtain ⟨he,hb⟩ := ((xp 72).congr hy' (by decide)).second_sign
  exact ⟨⟨hs,⟨short17++[1],1,one_ne_zero,rfl⟩,by omega⟩,hd,he,ha,hb,seed_diff hx hy⟩

end WittCarryAtlas.Ternary
