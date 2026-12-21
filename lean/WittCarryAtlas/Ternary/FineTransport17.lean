import WittCarryAtlas.Ternary.FineParameter17

/-! # Strict propagation of the first error through arbitrary unit pairs -/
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

def Error17 (x : 𝒫) (n m : ℕ) := Van x n ∧ (n < m → x.coeff n ≠ 0)

theorem Error17.transfer (h : Error17 x n m) (hv : Van (y-x) j)
    (hj : n ≤ j) (hs : n < m → n < j) : Error17 y n m :=
  ⟨hv.perturb h.1 hj,fun hn => by rw [hv.eq n (hs hn)]; exact h.2 hn⟩

theorem Error17.cube (h : Error17 x n m) : Error17 (x^3) (3*n) (3*m) := by
  refine ⟨h.1.pow 3,fun hn => ?_⟩
  exact ((show First x n (x.coeff n) from ⟨h.1,rfl,h.2 (by omega)⟩).pow 3).2.1.trans_ne
    (pow_ne_zero _ (h.2 (by omega)))

def FineTrack (w : List 𝔽) (x y : 𝒫) (k j : ℕ) :=
  At17 w ∧ depth w = 9*k ∧ 0 < j ∧ j ≤ 12*k ∧
    Error17 (A w^3-x) (27*k+j) (39*k) ∧ Van (B w^3-y) (54*k+j)

theorem FineTrack.step (h : FineTrack w x y k j) (hi : i ≠ 0) (hc : c ≠ 0) :
    FineTrack (unitPair w i c) (modA17 x y i c) (modB17 x y i) (3*k) (3*j) := by
  obtain ⟨hw,hd,hj,hl,ha,hb⟩ := h
  have he := hw.2
  obtain ⟨hw',hd',_⟩ := hw.pair_step hi hc
  obtain ⟨hz,ht⟩ := hw.sharp hi hc
  have hx := ((depth_first w).1.pow 3).cut (show 27*k ≤ 3*depth w by omega)
  have hy := ((second_first w).1.pow 3).cut (show 51*k ≤ 3*secondDepth w by omega)
  have hx' : Van x (27*k) := by simpa using hx.sub (ha.1.cut (by omega))
  have hy' : Van y (51*k) := by simpa using hy.sub (hb.cut (by omega))
  have hs := ha.1.squares hx hx'
  have ha' := ha.cube
  rw [show 3*(27*k+j) = 27*(3*k)+3*j by omega,show 3*(39*k) = 39*(3*k) by omega] at ha'
  refine ⟨hw',by rw [hd',hd]; ring,by omega,by omega,
    ha'.transfer (j := 105*k+j) ?_ (by omega) (by omega),?_⟩
  · have h₁ := (hb.squares hy hy').left (C c)
    have h₂ := (hb.mul (hx.pow 2)).left (C i*C c)
    have h₃ := (hy'.mul hs).left (C i*C c)
    have h₄ := (ha.1.raise hx' (by omega) 3).left (C (i-c))
    simp only [modA17,sub_pow_char] at hz ⊢
    have hu := hz.cube
    simp only [add_pow_char,sub_pow_char,mul_pow,cube_const] at hu
    apply (((((hu.cut (show 105*k+j ≤ 3*((9*depth w+1)/2) by omega)).sub
      (h₁.cut (by omega))).sub (h₂.cut (by omega))).sub (h₃.cut (by omega))).add
      (h₄.cut (by omega))).rewrite_poly
    ring
  · have hu := ht.cube
    rw [modB17,sub_pow_char,mul_pow,cube_const] at hu
    apply (((hu.cut (show 54*(3*k)+3*j ≤ 3*(4*secondDepth w) by omega)).add
      (hb.cube.cut (by omega))).sub ((hs.cube.left (C i)).cut (by omega))).rewrite_poly
    unfold modB17; ring

theorem FineTrack.iterate (h : FineTrack w (x.comp t) (y.comp t) k j) (hd : validSteps ds) :
    FineTrack (pairs17 w ds) ((model17 x y ds).1.comp t) ((model17 x y ds).2.comp t)
      (3^ds.length*k) (3^ds.length*j) := by
  induction ds with
  | nil => simpa only [model17,pairs17,List.length_nil,pow_zero,one_mul] using h
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hd
    rw [model17,pairs17,List.length_cons,pow_succ',mul_assoc,mul_assoc]
    simpa only [modA17,modB17,add_comp,sub_comp,mul_comp,pow_comp,C_comp] using (ih ht).step hi hc


theorem FineTrack.residual (h : FineTrack w x y k j) :
    Error17 (R w^3-(y^9-x^17)) (459*k+j) (471*k) := by
  obtain ⟨hw,hd,hj,hl,ha,hb⟩ := h
  have he := hw.2
  have hx := (depth_first w).pow 3
  rw [show 3*depth w = 27*k by omega] at hx
  have hx' := hx.congr (y := x) (m := 27*k+j) (by
    simpa using (Van.zero _).sub ha.1) (by omega)
  have hu : Error17 (x^16*(A w^3-x)) (459*k+j) (471*k) := by
    rw [show 459*k+j = 16*(27*k)+(27*k+j) by omega]
    refine ⟨(hx'.1.pow 16).mul ha.1,fun hn => ?_⟩
    have h' : First (A w^3-x) (27*k+j) ((A w^3-x).coeff (27*k+j)) :=
      ⟨ha.1,rfl,ha.2 (by omega)⟩
    have ht := (hx'.pow 16).mul h'
    exact ht.2.1.trans_ne ht.2.2
  have h₁ := (ha.1.raise hx'.1 (by omega) 4).cube.mul (hx.1.pow 2)
  have h₂ := (hx'.1.pow 15).mul (ha.1.pow 2)
  apply hu.transfer (j := 459*k+j+1) _ (by omega) (by omega)
  rw [R,sub_pow_char]
  apply (((hb.cube.cube.cut (show 459*k+j+1 ≤ 3*(3*(54*k+j)) by omega)).sub
    (h₁.cut (by omega))).sub (h₂.cut (by omega))).rewrite_poly
  have h3 : (3:𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3
  linear_combination -(x^16*(A w^3-x))*h3

theorem At17.fine_track (hw : At17 w) (hd : depth w = 9*k)
    (hr : Van (R w^3) (466*k)) (hj : 0 < j) (hl : j ≤ 12*k)
    (hf : Error17 (fine17 (A w) (B w) p q) (486*k+j) (498*k)) :
    ∃ t u, First t k u ∧ FineTrack w ((startFine17 p q).comp t) ((X^51).comp t) k j := by
  have he := hw.2
  have hx := depth_first w
  have hy := second_first w
  rw [hd] at hx
  rw [show secondDepth w = 17*k by omega] at hy
  obtain ⟨t,u,ht,ha,hb⟩ := fine_parameter hx hy hr
  have hv := fine_window hx ht ha hb p q
  have hg := hf.transfer (y := t^459*(A w^3-(startFine17 p q).comp t)) (j := 498*k)
    (by simpa using (Van.zero _).sub hv) (by omega) (by omega)
  refine ⟨t,u,ht,hw,hd,hj,hl,?_,?_⟩
  · rw [show 486*k+j = 459*k+(27*k+j) by omega] at hg
    have h₀ := (ht.pow 459).cancel17 hg.1
    refine ⟨h₀,fun hl' he' => ?_⟩
    apply hg.2 (by omega)
    rw [coeff_mul_of_order_ge (ht.1.pow 459) h₀,he',mul_zero]
  · rw [pow_comp,X_comp]
    apply (hb.cube.cut (show 54*k+j ≤ 3*(22*k) by omega)).rewrite_poly
    ring

end WittCarryAtlas.Ternary
