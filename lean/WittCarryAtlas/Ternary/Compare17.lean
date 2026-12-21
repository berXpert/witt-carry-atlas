import WittCarryAtlas.Ternary.Parameter17
import WittCarryAtlas.Ternary.OpposedRatio

/-! # Transport through substitution, without fractional exponents -/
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

def pairs17 (w : List 𝔽) : Steps → List 𝔽
  | [] => w
  | (i,c)::ds => unitPair (pairs17 w ds) i c

theorem pairs17_all (hl : posEven l.length) (hu : 0 ∉ l) (w : List 𝔽) :
    ∃ ds, validSteps ds ∧ ds ≠ [] ∧ w++l = pairs17 w ds := by
  obtain ⟨i,c,ds,rfl⟩ := middle_of_even hl
  obtain ⟨hi,hc,hd⟩ := (middle_spec i c ds).2.2.1.mp hu
  refine ⟨ds++[(i,c)],?_,by simp,?_⟩
  · intro p hp
    rcases List.mem_append.mp hp with h|h
    · exact hd p h
    · rw [List.mem_singleton.mp h]; exact ⟨hi,hc⟩
  · clear hd hu hl
    induction ds with
    | nil => simp [middle,pairs17,unitPair]
    | cons p ds ih =>
      obtain ⟨a,b⟩ := p
      rw [middle,← List.append_assoc,ih,List.cons_append,pairs17]
      simp [unitPair]

def Tracks17 (w : List 𝔽) (x y : 𝒫) (k : ℕ) :=
  At17 w ∧ depth w = 9*k ∧ Van (A w-x) (13*k) ∧ Van (B w-y) (22*k)

theorem Tracks17.bounds (h : Tracks17 w x y k) :
    secondDepth w = 17*k ∧ Van (A w) (9*k) ∧ Van (B w) (17*k) ∧
    Van x (9*k) ∧ Van y (17*k) := by
  obtain ⟨hw,hd,ha,hb⟩ := h
  have he := hw.2
  have ht : secondDepth w = 17*k := by omega
  have hx := (depth_first w).1.cut hd.ge
  have hy := (second_first w).1.cut ht.ge
  exact ⟨ht,hx,hy,by simpa using hx.sub (ha.cut (by omega)),
    by simpa using hy.sub (hb.cut (by omega))⟩

theorem Tracks17.step (h : Tracks17 w x y k) (hi : i ≠ 0) (hc : c ≠ 0) :
    Tracks17 (unitPair w i c) (modA17 x y i c) (modB17 x y i) (3*k) := by
  obtain ⟨he,hx,hy,hx',hy'⟩ := h.bounds
  obtain ⟨hw,hd,ha,hb⟩ := h
  obtain ⟨hw',hd',_⟩ := hw.pair_step hi hc
  obtain ⟨ht,hu⟩ := hw.sharp hi hc
  have hs := ha.squares hx hx'
  refine ⟨hw',by omega,(ht.cut (by omega)).trans ?_,(hu.cut (by omega)).trans ?_⟩
  · have h₀ := ha.cube
    have h₁ := (hb.squares hy hy').left (C c)
    have h₂ := ((hb.mul (hx.pow 2)).left (C i*C c))
    have h₃ := ((hy'.mul hs).left (C i*C c))
    have h₄ := (ha.raise hx' (by omega) 3).left (C (i-c))
    apply (((((h₀.cut (show 13*(3*k) ≤ 3*(13*k) by omega)).sub
      (h₁.cut (by omega))).sub (h₂.cut (by omega))).sub (h₃.cut (by omega))).add
      (h₄.cut (by omega))).rewrite_poly
    unfold modA17; ring
  · apply ((hb.cube.cut (show 22*(3*k) ≤ 3*(22*k) by omega)).sub
      ((hs.cube.left (C i)).cut (by omega))).rewrite_poly
    unfold modB17; ring

theorem Tracks17.residual (h : Tracks17 w x y k) :
    Van (R w-(y^9-x^17)) (157*k) := by
  obtain ⟨_,_,_,hx,_⟩ := h.bounds
  obtain ⟨_,_,ha,hb⟩ := h
  apply ((hb.cube.cube.cut (show 157*k ≤ 3*(3*(22*k)) by omega)).sub
    ((ha.raise hx (by omega) 16).cut (by omega))).rewrite_poly
  unfold R; ring

theorem Tracks17.iterate (h : Tracks17 w (x.comp t) (y.comp t) k)
    (hd : validSteps ds) :
    Tracks17 (pairs17 w ds) ((model17 x y ds).1.comp t)
      ((model17 x y ds).2.comp t) (3^ds.length*k) := by
  induction ds with
  | nil => simpa only [model17,pairs17,List.length_nil,pow_zero,one_mul] using h
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hd
    rw [model17,pairs17,List.length_cons,pow_succ',mul_assoc]
    simpa only [modA17,modB17,add_comp,sub_comp,mul_comp,pow_comp,C_comp] using (ih ht).step hi hc


theorem Tracks17.detect (h : Tracks17 w (x.comp t) (y.comp t) k)
    (ht : First t m b) (hm : 0 < m) (hf : (y^9-x^17).coeff n ≠ 0) (hn : n*m < 157*k) :
    (R w).natTrailingDegree ≤ n*m := by
  let f := y^9-x^17
  have hz : f ≠ 0 := fun e => hf (by change f.coeff n = 0; rw [e,coeff_zero])
  have hv : First f f.natTrailingDegree f.trailingCoeff :=
    ⟨(trailingDegree_eq_natTrailingDegree hz).ge,rfl,
      trailingCoeff_nonzero_iff_nonzero.mpr hz⟩
  have he : f.natTrailingDegree ≤ n := le_of_not_gt fun hu => hf (le_order_iff.mp hv.1 n hu)
  have he' := Nat.mul_le_mul_right m he
  have hr : Van (R w - f.comp t) (157*k) := by
    rw [show f = y^9-x^17 by rfl,sub_comp,pow_comp,pow_comp]
    exact h.residual
  have hu := ((hv.subst17 ht hm).congr hr (he'.trans_lt hn)).order
  rw [natTrailingDegree_eq_of_trailingDegree_eq_some hu]
  exact he'

theorem At17.isolated_pairs (hw : At17 w) (hr : 157*depth w ≤ 9*(R w).natTrailingDegree)
    (hd : validSteps ds) (hn : ds ≠ []) :
    At17 (pairs17 w ds) ∧ depth (pairs17 w ds) = 3^ds.length*depth w ∧
    9*(R (pairs17 w ds)).natTrailingDegree + 5*depth w ≤ 157*depth (pairs17 w ds) := by
  obtain ⟨k,hk,hx,hy⟩ := hw.scale
  have ha := depth_first w
  have hb := second_first w
  rw [hx] at ha
  rw [hy] at hb
  have hv : Van (R w) (157*k) := by
    rw [Van,trailingDegree_eq_natTrailingDegree (R_ne_zero _),ENat.coe_le_coe]; omega
  obtain ⟨t,u,ht,ht₁,ht₂⟩ := parameter17 ha hb hv
  have h : Tracks17 w ((X^9).comp t) ((X^17).comp t) k := by
    rw [pow_comp,pow_comp,X_comp]; exact ⟨hw,hx,ht₁,ht₂⟩
  have H := h.iterate hd
  have hp : 0 < 3^ds.length := by positivity
  have hc := (model17_exact hd hn).2.2.1
  have he := H.detect ht hk hc (by
    rw [← mul_assoc]
    exact Nat.mul_lt_mul_of_pos_right (by omega) hk)
  rw [Nat.sub_mul, mul_assoc] at he
  have hh := Nat.mul_le_mul_right k (show 5 ≤ 157*3^ds.length by omega)
  rw [mul_assoc] at hh
  refine ⟨H.1,?_,?_⟩
  · rw [H.2.1,hx]; ring
  · rw [H.2.1,hx]; omega

theorem At17.isolation (hw : At17 w) (hr : 157*depth w ≤ 9*(R w).natTrailingDegree)
    (hl : posEven l.length) (hu : 0 ∉ l) :
    At17 (w++l) ∧ 9*(R (w++l)).natTrailingDegree < 157*depth (w++l) := by
  obtain ⟨ds,hd,hn,he⟩ := pairs17_all hl hu w
  rw [he]
  obtain ⟨ht,_,hh⟩ := hw.isolated_pairs hr hd hn
  exact ⟨ht,by have := depth_pos w; omega⟩

theorem At17.no_second_failure (hw : At17 w) (hr : 18*depth w ≤ (R w).natTrailingDegree)
    (hl : posEven l.length) (hu : 0 ∉ l) :
    (R (w++l)).natTrailingDegree < 18*depth (w++l) := by
  have := (hw.isolation (by omega) hl hu).2
  omega


theorem At17.run_parity (hw : At17 w) (hu : 0 ∉ l)
    (he : 9*secondDepth (w++l) = 17*depth (w++l)) : l.length%2 = 0 := by
  induction l using List.twoStepInduction generalizing w with
  | nil => rfl
  | singleton i =>
    have hd := depth_pos w
    have hr := hw.2
    obtain ⟨_,hx,hy,_⟩ := hw.1.2.1.regular.band_step
      ⟨by omega,by omega⟩ (show i ≠ 0 by simpa [ne_comm] using hu)
    omega
  | cons_cons i c l ih =>
    simp only [List.mem_cons,not_or] at hu
    have ht := (hw.pair_step (Ne.symm hu.1) (Ne.symm hu.2.1)).1
    have h := ih ht hu.2.2 (by simpa [unitPair] using he)
    simp only [List.length_cons]; omega

theorem At17.run_isolation (hw : At17 w) (hr : 157*depth w ≤ 9*(R w).natTrailingDegree)
    (hn : l ≠ []) (hu : 0 ∉ l) (he : 9*secondDepth (w++l) = 17*depth (w++l)) :
    9*(R (w++l)).natTrailingDegree < 157*depth (w++l) :=
  (hw.isolation hr ⟨List.length_pos_iff.mpr hn,hw.run_parity hu he⟩ hu).2

end WittCarryAtlas.Ternary
