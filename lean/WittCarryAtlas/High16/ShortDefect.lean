import WittCarryAtlas.High16.ShortScalar
import WittCarryAtlas.High16.TwoUnits
import WittCarryAtlas.High16.Necessary
import WittCarryAtlas.Ternary.GapScale

/-! Identify the first correction in a short window by its scalar endpoint. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding Van P
open Transport (win window_agreement defect defect_append rep Van P exact_add)
local notation "𝔽" => ZMod 3
variable {w z y : List 𝔽} {c a b : 𝔽}

private theorem no_delta {j N : ℕ} (hb : b ≠ 0) (hn : N < triplingLimit j * depth w) :
    AgreeThrough 3 N (defect (w++[b]) j) (defect w (j+1)) := by
  have hp : 0 < triplingLimit j := by
    by_contra! hh
    rw [Nat.eq_zero_of_le_zero hh,zero_mul] at hn
    omega
  have eq : AgreeThrough 3 (triplingLimit j - 1) (triplingDelta j (digitLift b)) 0 := by
    intro i hi
    rw [triplingDelta,coeff_sub,coeff_zero,sub_zero]
    exact scalar_tripling (digitLift_sign hb) (j:=j) (N:=i) (by omega) i le_rfl
  have e := eq.comp_zeroLift (m:=depth w) (u:=A w) (depth_first w).1 (M:=N)
    (by rw [Nat.sub_add_cancel hp]; exact hn)
  rw [zero_comp] at e
  have h := (defect_append w b j N).trans ((AgreeThrough.refl 3 N _).sub e)
  rwa [sub_zero] at h

private theorem correction (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (h3 : 36*depth y-1 < win y 3) (h1 : 36*depth y-1 < 21*depth (y++[c]))
    (h0 : 36*depth y-1 < 9*depth (y++[c]++[a])) :
    Through (36*depth y-1) (defect (y++[c]++[a]++[b]) 0) (A y^27) := by
  let N := 36*depth y-1
  have hd : AgreeThrough 3 35 (triplingDelta 2 (digitLift c)) (C (-1)*X^27) :=
    row_two (digitLift_sign hc)
  have hd' := hd.comp_zeroLift (u:=A y) (m:=depth y) (depth_first y).1 (M:=N)
    (by unfold N; have := depth_pos y; omega)
  have hz : AgreeThrough 3 N (defect y 3) 0 := by
    intro i hi
    rw [defect, coeff_sub,coeff_zero,sub_zero]
    exact window_agreement y 3 N h3 i hi
  have hh := (defect_append y c 2 N).trans (hz.sub hd')
  rw [zero_sub,mul_comp,C_comp,pow_comp,X_comp,map_neg,map_one, neg_one_mul,neg_neg] at hh
  have ht := through_int ((zeroLift (A y))^27) N
  rw [map_pow,map_pow,reduce_zeroLift] at ht
  apply ht.transfer
  exact (no_delta (j:=0) hb h0).trans ((no_delta (j:=1) ha h1).trans hh)

private theorem exact_power (w : List 𝔽) (k : ℕ) : HasOrder (A w^k) (k*depth w) := by
  induction k with
  | zero => simp [HasOrder]
  | succ k ih =>
    rw [pow_succ,Nat.succ_mul]
    exact ih.mul (d_eq_natTrailingDegree w)

theorem ordinary_defect (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    let v := z++[a]++[b]
    Van (6*depth v) (auxC v - A v^3) := by
  let v := z++[a]++[b]
  have h := ordinary_safe_window hs ha hb ht hn
  have t := tie_of_safe hs ht
  have hp := depth_pos v
  have hc := ghost_two_C_of_van v (N:=6*depth v-1) (n:=depth v) (m:=2*depth v)
    t.first.ge t.second.ge (by omega) (by omega)
  have hw := window_agreement v 0 (6*depth v-1) (by change 6*depth v ≤ win v 0 at h; omega)
  have he := hc.unique ((Through.expand_low (Through.start v _)).transfer hw)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ 6*depth v)] at he
  exact he

theorem short_defect (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b])) :
    let v := y++[c]++[a]++[b]
    depth v = 6*depth y ∧
    Van (36*depth y) ((auxC v - A v^3) - A y^27) := by
  have hy : Safe y := hs.prefix.prefix.prefix
  have hd := (depth_high (hy.high hn) hc).1
  have hza := (before_tie ⟨_,a,ha,rfl⟩ hb ht).1
  obtain ⟨hm,he⟩ := two_before ⟨y,c,hc,rfl⟩ ha hb ht
  have hyc := clear_prefix (clear_prefix (clear_of_safe hs))
  obtain ⟨p,q,mode,_,_,_,h3,_⟩ := scales (clear_prefix hyc)
  have hg := (mode.unit_step hc (hyc y c [] (by simp))).1
  have hp := depth_pos y
  have h := correction hc ha hb (y:=y) (by omega) (by omega) (by omega)
  let v := y++[c]++[a]++[b]
  have hm' : depth v = 6*depth y := by unfold v; omega
  refine ⟨hm',?_⟩
  have t := tie_of_safe hs ht
  have ha := ghost_two_C_of_van v (N:=36*depth y-1) (n:=depth v) (m:=2*depth v)
    t.first.ge t.second.ge (by omega) (by omega)
  have he := (ha.sub (Through.expand_low (Through.start v _))).unique h
  rw [Nat.sub_add_cancel (by omega : 1 ≤ 36*depth y)] at he
  exact he

theorem short_match (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b]))
    (hh : highStem (y++[c]++[a]++[b])) :
    let v := y++[c]++[a]++[b]
    Van (5*depth v) (A v^2 * A (v++[trigger v]) - A y^27) := by
  obtain ⟨hm,hd⟩ := short_defect hs hn hc ha hb ht
  have h := high_match (clear_of_safe hs) ⟨_,b,hb,rfl⟩ ht hh
  have h' := h.add (hd.lower (by omega))
  rwa [sub_add_sub_cancel] at h'

theorem short_high (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b]))
    (hh : highStem (y++[c]++[a]++[b])) :
    2*delay (y++[c]++[a]++[b]) = 5*depth (y++[c]++[a]++[b]) := by
  let v := y++[c]++[a]++[b]
  have hm := (short_defect hs hn hc ha hb ht).1
  have h := short_match hs hn hc ha hb ht hh
  have hp := depth_pos y
  have h' := h.lower (by omega : 27*depth y+1 ≤ _)
  have h'' := exact_add (exact_power y 27) h'
  rw [add_sub_cancel] at h''
  have hmul : HasOrder (A v^2*A (v++[trigger v])) (2*depth v + delay v) :=
    (exact_power v 2).mul (d_eq_natTrailingDegree _)
  have eq : 2*depth v + delay v = 27*depth y := ENat.coe_inj.mp (hmul.symm.trans h'')
  unfold v at eq
  omega

/-- Complementary paths exchange depths without any response-depth hypothesis. -/
theorem mirror_of_delay (hw : clear w) (hu : unitEnd w) (ht : tied w)
    (hk : 2*delay w < 5*depth w) (path : List Bool) :
    (depths (walk w (depth w) path) (2^path.length*depth w)).swap =
      depths (walk w (depth w) (path.map (!·))) (2^path.length*depth w) := by
  have h0 := (clear_cutoffs hw hu ht).1
  have t := tie_of_clear hw hu ht
  obtain ⟨hf,hg⟩ := short_pair t (by omega) (by omega)
  exact t.mirror (by omega) (by omega) path

end WittCarryAtlas.High16
