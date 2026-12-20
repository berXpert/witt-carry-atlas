import WittCarryAtlas.Ternary.OpposedTriple

/-! # Propagating the signed ratio through arbitrary surviving contexts -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

variable {l more : List (List 𝔽)} {w R S : List 𝔽} {a b x : 𝔽} {n r j D T : ℕ} {digs : Steps}

def latest (x : 𝔽) : List (List 𝔽) → 𝔽
  | [] => x
  | R::l => if R = [] then latest x l else mu R

def signedRatio (w : List 𝔽) (D T : ℕ) (x : 𝔽) : Prop :=
  ∃ k : ℕ, 0 < k ∧ 2 ∣ k ∧ W w = T*k ∧ First (A w) (D*k) x

theorem First.unclose (h : First (A (w++[0])) n x) (hn : 2*n < 3*W w) :
    First (A w) n x := by
  apply h.congr (m := n+1)
  · apply Van.of_eq
    intro i hi
    exact (A_trailing_zero w hn i (by omega)).symm
  · omega

theorem signedRatio.unclose (h : signedRatio (w++[0]) D T x) (hD : 16*D ≤ 19*T) :
    signedRatio w D T x := by
  obtain ⟨k,hk,he,hw,hf⟩ := h
  rw [W_zero] at hw
  refine ⟨k,hk,he,hw,hf.unclose ?_⟩
  have := W_pos w
  have hh := Nat.mul_le_mul_right k hD
  rw [mul_assoc,mul_assoc] at hh
  omega

theorem signedRatio.extend (hv : validBlocks (more++l)) (hc : blockSign l = 0)
    (ht : blockSign l.tail = 0) (hs : ∀ U ∈ more, survives U)
    (h : signedRatio (baseWord l) D T x) (hD : 16*D ≤ 19*T) (hT : 4 ≤ T) :
    signedRatio (baseWord (more++l)) D T (latest x more) := by
  have hz (post : List (List 𝔽)) :
      blockSign (post++l) = 0 ∧ blockSign (post++l).tail = 0 := by
    induction post with
    | nil => exact ⟨hc,ht⟩
    | cons U post ih => simp [blockSign,ih.1]
  induction more with
  | nil => exact h
  | cons U more ih =>
    have hu := hv U (by simp)
    have hv' : validBlocks (more++l) := fun _ hi => hv _ (List.mem_cons_of_mem _ hi)
    obtain ⟨hsu,hsm⟩ := List.forall_mem_cons.mp hs
    obtain ⟨k,hk,he,hw,hf⟩ := ih hv' hsm
    have hw' : 4 ≤ W (baseWord (more++l)) := by rw [hw]; exact hT.trans (Nat.le_mul_of_pos_right _ hk)
    have hh := Nat.mul_le_mul_right k hD
    rw [mul_assoc,mul_assoc,← hw] at hh
    rw [List.cons_append,latest]
    by_cases hn : U = []
    · subst U
      rw [if_pos rfl,baseWord,List.append_nil]
      exact ⟨k,hk,he,by rw [W_zero,hw],hf.congr (van_zero_append _ (k := D*k+1)
        (by omega)) (by omega)⟩
    rw [if_neg hn]
    have hm := hsu.resolve_left hn
    have hp := H_pos U.length
    refine ⟨k*H U.length,Nat.mul_pos hk hp,dvd_mul_of_dvd_left he _,?_,?_⟩
    · rw [base_weight _ hu,hw,mul_assoc]
    have hl := Nat.mul_le_mul_right (H U.length) hh
    rw [mul_assoc,mul_assoc 19,← base_weight _ hu,mul_assoc] at hl
    have hwU := W_pos (baseWord (U::(more++l)))
    have hh' := raised_window hv' (hz more).1 hw' hn hu (N := D*(k*H U.length)) (by omega)
    have hg := raised_crossing hv' (hz more).2 hu (N := D*(k*H U.length)) (by omega)
    have hfirst := (even_power_first hf (List.length_pos_iff.mpr hn)).scale hm
    rw [mul_one,show H U.length*(D*k) = D*(k*H U.length) by ring] at hfirst
    exact hfirst.congr (hh'.trans (by rw [add_sub_cancel_right]; exact hg)) (by omega)

theorem opposed_ratio (hw : baseWord (more ++ R::middle a b digs::S::l) = w++[0])
    (hv : validBlocks (more ++ R::middle a b digs::S::l))
    (hp : ∀ U ∈ S::l, survives U) (hs : posEven S.length) (hr : posEven R.length)
    (hc : balance a b digs = 0) (hm : mu R = a) (hs' : ∀ U ∈ more, survives U)
    (h : survivor a b digs r j x) :
    signedRatio w (27*3^digs.length + correctionSize digs.length r j) (32*3^digs.length)
      (latest (a*((-S.headD 0)*(if r = 1 then x else x*(-S.headD 0)))) more) := by
  have hu := hv S (by simp)
  have hv' : validBlocks l := fun _ hi => hv _ (by simp [hi])
  have hx := (blockSign_ne_iff _).mpr (List.forall_mem_cons.mp hp).2
  have ht := (blockSign_ne_iff _).mpr hp
  obtain ⟨ha,hb,hd⟩ := (middle_spec a b digs).2.2.1.mp (hv _ (by simp))
  have h4 : 4 ∣ W (baseWord l ++ S) := by
    rw [W_run _ _ (base_boundary _) hu]
    exact dvd_mul_of_dvd_right (four_dvd_H hs) _
  obtain ⟨p,hw'⟩ := h4
  obtain ⟨t,hr'⟩ : ∃ t, R.length = 2*t+2 := ⟨R.length/2-1,by unfold posEven at hr; omega⟩
  have hq : 0 < 3^digs.length := by positivity
  have hh := (survivor_size h).2.1
  have hf := triple_first hv' hu hs hx ht (p := 2*p) (by omega) ha hb hd hc h hr'
    (hv R (by simp)) hm
  have hp' := W_pos (baseWord l ++ S)
  have hpp : 0 < p := by omega
  apply signedRatio.unclose _ (by omega)
  rw [← hw]
  apply signedRatio.extend hv (by rw [blockSign,middle_cancel hc]; simp) (middle_cancel hc _) hs'
    _ (by omega) (by omega)
  exact ⟨2*p*3^t,by positivity,by rw [mul_assoc]; exact dvd_mul_right _ _,hf⟩

end WittCarryAtlas.Ternary
