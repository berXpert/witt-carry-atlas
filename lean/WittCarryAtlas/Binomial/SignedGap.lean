import WittCarryAtlas.Binomial.HighGap

/-! # Choosing the matching sign on every reduced rational slope -/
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

private theorem odd_pow (hi : i ≠ 0) (ha : Odd a) : i^a = i := by
  obtain ⟨k,rfl⟩ := ha
  rw [pow_succ,pow_mul,unit_sq hi,one_pow,one_mul]

theorem choose_signs (hab : Nat.Coprime a b) (hs : s ≠ 0) :
    ∃ i c : 𝔽, i ≠ 0 ∧ c ≠ 0 ∧ s*i^a = c^b := by
  by_cases ha : Odd a
  · exact ⟨s,1,hs,one_ne_zero,by rw [odd_pow hs ha,← pow_two,unit_sq hs,one_pow]⟩
  have hb : Odd b := by
    by_contra hn
    rw [Nat.odd_iff] at ha hn
    have := Nat.eq_one_of_dvd_coprimes hab (by omega : 2 ∣ a) (by omega)
    omega
  exact ⟨1,s,one_ne_zero,hs,by rw [odd_pow hs hb,one_pow,mul_one]⟩

private theorem reduced_integer (hb : 0 < b) (hab : Nat.Coprime a b)
    {m : ℕ} (hr : (a : ℚ)/b = m) : a = m ∧ b = 1 := by
  have hp : (0 : ℚ) < b := by exact_mod_cast hb
  have he : a = m*b := by exact_mod_cast (div_eq_iff hp.ne').mp hr
  have ht := Nat.eq_one_of_dvd_coprimes hab (show b ∣ a by rw [he]; exact dvd_mul_left _ _)
    (dvd_refl b)
  exact ⟨by simpa [ht] using he,ht⟩

private theorem match_ratio (hb : 0 < b) (hab : Nat.Coprime a b) (hs : s ≠ 0)
    (hr : (a : ℚ)/b = r) (hl : 1 ≤ r) (n h : ℕ) (hh : 0 < h) :
    ∃ w, ratio w = r ∧ n ≤ depth w ∧ s*lowSign w^a = secondSign w^b ∧ Gap w h := by
  obtain ⟨i,c,hi,hc,hic⟩ := choose_signs hab hs
  have use_rich (hv : Rich r i c) :
      ∃ w, ratio w = r ∧ n ≤ depth w ∧ s*lowSign w^a = secondSign w^b ∧ Gap w h := by
    obtain ⟨w,hw,hd,hx,hy,hg⟩ := hv n h hh
    exact ⟨w,hw,hd,by rw [hx,hy,hic],hg⟩
  rcases hl.eq_or_lt with he|he
  · subst he
    obtain ⟨ha,hb'⟩ := reduced_integer (m := 1) hb hab (by simpa using hr)
    have hv : Rich 1 1 s := by
      rcases sq_eq_one_iff.mp (unit_sq hs) with rfl|rfl
      · exact one_same
      · exact one_opposite
    obtain ⟨w,hw,hd,hx,hy,hg⟩ := hv n h hh
    exact ⟨w,hw,hd,by rw [ha,hb',hx,hy,pow_one,pow_one,mul_one],hg⟩
  rcases lt_trichotomy r 2 with hu|hu|hu
  · apply use_rich
    intro N H _
    obtain ⟨w,_,hr',hd,hx,hy,hg⟩ := interior_gap he hu hi hc N H
    exact ⟨w,hr',hd,hx,hy,hg⟩
  · subst hu
    obtain ⟨ha,hb'⟩ := reduced_integer (m := 2) hb hab (by norm_num; exact hr)
    obtain ⟨w,hw,hd,hy,hg⟩ := tie_gap hs n h
    refine ⟨w,ratio_eq_iff.mpr ?_,hd,by rw [ha,hb',hy,unit_sq (low_ne _),mul_one,pow_one],hg⟩
    rw [hw.2.2]
    push_cast
    rfl
  rcases lt_or_ge r 3 with ht|ht
  · apply use_rich
    intro N H hH
    obtain ⟨w,_,_,hv⟩ := middle_gap hu ht hi hc N H hH
    exact ⟨w,hv⟩
  obtain ⟨t,g,h₁,h₂,rfl⟩ := split_upper ht
  rcases h₁.eq_or_lt with rfl|h₁
  · obtain ⟨ha,hb'⟩ := reduced_integer (m := 3+2*g) hb hab (by push_cast; exact hr)
    obtain ⟨w,hw,hd,hy,hg⟩ := odd_gap hs g n h hh
    have ho : Odd (3+2*g) := ⟨g+1,by omega⟩
    exact ⟨w,hw,hd,by rw [ha,hb',pow_one,odd_pow (low_ne _) ho,hy],hg⟩
  · exact use_rich (upper_gap h₁ h₂ hi hc g)

/-- Depth and precision are independent lower bounds. The sign is fixed
before the word is chosen. -/
theorem signed_gap (hb : 0 < b) (hle : b ≤ a) (hab : Nat.Coprime a b) (hs : s ≠ 0)
    (n h : ℕ) (hh : 0 < h) :
    ∃ w, b*secondDepth w = a*depth w ∧ n ≤ depth w ∧
      s*lowSign w^a = secondSign w^b ∧ Gap w h := by
  have hp : (0 : ℚ) < b := by exact_mod_cast hb
  have hr : (1 : ℚ) ≤ a/(b : ℚ) := (le_div_iff₀ hp).mpr (by rw [one_mul]; exact_mod_cast hle)
  obtain ⟨w,hw,hv⟩ := match_ratio hb hab hs rfl hr n h hh
  exact ⟨w,(ratio_fraction_iff hb).mp hw,hv⟩

end WittCarryAtlas.Binomial
