import WittCarryAtlas.Ternary.EntrySource

/-! # Strict polynomial comparisons from a single predecessor -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev zeroA (w : List 𝔽) := A (w++[0])

theorem Van.perturb (h : Van (x-y) n) (hy : Van y m) (hm : m ≤ n) : Van x m := by
  simpa using (h.cut hm).add hy

theorem Van.raise (h : Van (x-y) n) (hy : Van y m) (hm : m ≤ n) (j : ℕ) :
    Van (x^(j+1)-y^(j+1)) (n+j*m) := by
  induction j with
  | zero => simpa using h
  | succ j ih =>
    have hx := h.perturb hy hm
    convert (ih.mul hx).add ((hy.pow (j+1)).mul h |>.cut
      (show n+j*m+m ≤ (j+1)*m+n by rw [Nat.succ_mul]; omega)) using 1
    · ring
    · ring

theorem const_sq (hb : b ≠ 0) : (C b : 𝒫)^2 = 1 := by
  rw [← map_pow,unit_sq hb,map_one]

theorem EntryBase.first_A (hw : EntryBase w) (hb : b ≠ 0) :
    Van (A (entryOne w b) - (-(C b)*zeroA w^2)) (3*depth w) := by
  rw [entryOne,A,U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb))]
  convert (second_first _).1.cut hw.zero.2.2.2 using 1
  unfold zeroA; ring

theorem EntryBase.first_B (hw : EntryBase w) (hb : b ≠ 0)
    (hh : 10*depth w ≤ 9*secondDepth w) :
    Van (B (entryOne w b) - (B w^3 + C b*zeroA w^4)) (5*depth w) := by
  have := hw.zero.2.1
  have h := hw.open_window (n := 5*depth w) hb (by omega) (by omega)
  convert h.add (((depth_first (w++[0])).1.pow 5).cut (by omega)) using 1
  unfold zeroA; ring

theorem EntryBase.second_A (hw : EntryBase w) (hb : b ≠ 0) (hc : c ≠ 0)
    (hh : 10*depth w ≤ 9*secondDepth w) :
    Van (A (entryTwo w b c) - (B w^3 + C (b-c)*zeroA w^4)) (5*depth w) := by
  have hz : Van (zeroA w) (depth w) := hw.zero.2.1 ▸ (depth_first (w++[0])).1
  have hs := hw.first_A hb
  have hy := (hz.pow 2).left (-(C b))
  have hx := (hs.squares (hs.perturb hy (by omega)) hy).left (C c)
  rw [entryTwo,A,U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc)),map_sub]
  convert (hw.first_B hb hh).sub (hx.cut (by omega)) using 1
  rw [mul_pow,neg_sq,const_sq hb]; ring

theorem EntryBase.second_B (hw : EntryBase w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (B (entryTwo w b c) - (-(C b)*zeroA w^6 + C c*zeroA w^8)) (9*depth w) := by
  obtain ⟨hs,hd,_,_⟩ := hw.zero
  have he := hw.2.2
  have hq := (zero_scales w).2
  have hp : P (entryOne w b) = 3*Q (w++[0]) := (hs.scale_unit hb).1
  have hd' : depth (entryOne w b) = 2*depth w := (depth_high hs.high_zero hb).1.trans (by rw [hd])
  have hz : Van (zeroA w) (depth w) := (depth_first (w++[0])).1.cut hd.ge
  have ha := hw.first_A hb
  have hu := hw.open_window (n := 3*depth w) hb (by omega) (by omega)
  have hj : Van (B (entryOne w b)) (3*depth w) :=
    hu.perturb ((((second_first w).1.pow 3).cut (by omega)).add
      (((hz.pow 4).left _).cut (by omega)) |>.add ((hz.pow 5).cut (by omega))) le_rfl
  have he' : 3*depth w ≤ secondDepth (entryOne w b) :=
    ENat.coe_le_coe.mp (le_trans hj (e_eq_natTrailingDegree _).le)
  have h₀ := unit_terms (w := entryOne w b) (n := 9*depth w) hc (by omega) (by omega) (by omega)
  have h₁ := Safe.aux_window (w := entryOne w b) (hs.unit hb) (n := 9*depth w) ⟨_,_,hb,rfl⟩ (by omega) (by omega)
  have h₂ := ha.cube.cut (m := 9*depth w) (by omega)
  have h₃ := ((ha.raise ((hz.pow 2).left _) (by omega) 3).left (C c)).cut (m := 9*depth w)
    (by omega)
  have h₄ := ((depth_first (entryOne w b)).1.pow 5).cut (m := 9*depth w) (by omega)
  unfold entryTwo
  convert (((h₀.add h₁).add h₂).add h₃).add h₄ using 1
  rw [mul_pow,neg_pow,cube_const, mul_pow (-(C b)) _ 4,show (-(C b):𝒫)^4 = 1 by
    rw [show 4 = 2*2 by rfl,pow_mul,neg_sq,const_sq hb,one_pow]]
  ring

theorem TwoSource.repeated (hw : TwoSource w) (hb : b ≠ 0) :
    Van (A (entryTwo w b b) - (B w^3 + zeroA w^3*A w*B w)) (2*secondDepth w+3*depth w) := by
  obtain ⟨_,hd,_,he⟩ := hw.base.zero
  have hp := hw.2.1.scales.1
  have hr := hw.2.2
  have hx := hw.1.aux_window hw.2.1 (n := 3*secondDepth w) (by omega) le_rfl
  have hu := hw.base.shift (n := 2*secondDepth w+3*depth w) (by omega) (by omega)
  have hz := (depth_first (w++[0])).1
  have hf := repeat_window hb (w := w++[0]) (by omega)
  have hv : Van (A w - zeroA w) (secondDepth w) := by
    rw [show zeroA w = A w + B w from U_append_zero w,← sub_sub,sub_self]; exact (Van.zero _).sub (second_first _).1
  have hk := ((hz.pow 2).mul (hx.trans hv.cube)).cut
    (m := 2*secondDepth w+3*depth w) (by omega)
  rw [show entryTwo w b b = w++[0]++[b,b] by simp [entryTwo,entryOne]]
  convert ((hf.cut (by omega)).add hu).sub hk using 1
  rw [K,B_append_zero,← show zeroA w = A w+B w from U_append_zero w]
  unfold zeroA; ring

end WittCarryAtlas.Ternary
