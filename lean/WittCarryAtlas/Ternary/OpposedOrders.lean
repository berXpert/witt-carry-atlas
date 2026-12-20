import WittCarryAtlas.Ternary.OpposedStart

/-! # Reading the formal survivor in a genuine Witt response -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

variable {a b x : 𝔽} {l : List (List 𝔽)} {S : List 𝔽} {p j r : ℕ} {digs : Steps}

theorem middle_drop (a b : 𝔽) (digs : Steps) :
    (middle a b digs).dropLast ++ [endDigit b digs] = middle a b digs := by
  cases digs with
  | nil => rfl
  | cons q digs => obtain ⟨h,c⟩ := q; simp [middle,endDigit]

theorem middle_weight (v : List 𝔽) (hv : activeRun v = []) (hu : 0 ∉ middle a b digs) :
    W (v ++ middle a b digs) = W v * (4*3^digs.length) := by
  rw [W_run _ _ hv hu, (middle_spec ..).1, H_even]

theorem middle_tracks (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hx : blockSign l ≠ 0) (hw : W (baseWord l ++ S) = 2*p)
    (ha : a ≠ 0) (hb : b ≠ 0) (hd : validSteps digs) :
    let v := baseWord (S::l)
    let y := A v
    let z := incoming l S
    let q := 3^digs.length
    tracks a (balance a b digs) (q*p) (y^q) (z^q)
      (A (v ++ (middle a b digs).dropLast)) (A (v ++ middle a b digs))
      (labelsE y z a b digs) (labelsV y z a b digs) := by
  let v := baseWord (S::l)
  let y := A v
  let z := incoming l S
  have hw' : W v = 2*p := by unfold v; rw [baseWord,W_zero,hw]
  have hy : Van y (2*p) := hw' ▸ van_A v
  have hz : Van z (9*p) := (left_terms hv hu hs hx hw).2.1.1
  induction digs with
  | nil =>
    obtain ⟨hj,he,_⟩ := first_pair_error hv hu hs hx hw ha hb
    simp only [List.length_nil, pow_zero, pow_one, one_mul, labelsE, labelsV, transferState,
      realize_zero, middle, balance, tracks, sub_zero]
    exact ⟨hj.cut (by omega), he.cut (by omega), he, ((hy.pow 2).mul hj).cut (by omega)⟩
  | cons q digs ih =>
    obtain ⟨h,c⟩ := q
    have hhc := hd (h,c) (by simp)
    have hd' : validSteps digs := fun q hq => hd q (by simp [hq])
    specialize ih hd'
    let M := middle a b digs
    let L := M.dropLast
    have he : L ++ [endDigit b digs] = M := middle_drop ..
    have hm : 0 ∉ M := (middle_spec ..).2.2.1.mpr ⟨ha,hb,hd'⟩
    have hl := hm
    rw [← he, List.mem_append, List.mem_singleton, not_or] at hl
    have hn : M.length = 2*digs.length+2 := (middle_spec ..).1
    have hn' : L.length = 2*digs.length+1 := by unfold L; rw [List.length_dropLast,hn]; omega
    have hv' : validBlocks (S::l) := by simpa [validBlocks] using And.intro hu hv
    have wt : W (v++M) = 8*(3^digs.length*p) := by
      rw [middle_weight v (base_boundary _) hm,hw']; ring
    have wt' : W (v++L) = 4*(3^digs.length*p) := by
      rw [W_run _ _ (base_boundary _) hl.1,hn',H_odd,hw']; ring
    have ho : Van (A (v++M++[h]) - (A (v++L)^3+C (endDigit b digs)*A (v++L)^4 -
        C h*A (v++M)^2)) (18*(3^digs.length*p)) := by
      apply Van.of_eq
      intro i hi
      have ht := append_two_window hv' L hl.1 (by omega) (Ne.symm hl.2) hhc.1
        (N := i) (by rw [wt', width, if_pos (by omega)]; omega) i le_rfl
      rw [← he, ← List.append_assoc]
      simpa only [List.append_assoc,List.singleton_append] using ht
    have hu' : Van (A (v++M++[h,c]) - (A (v++M)^3-C c*A (v++M++[h])^2))
        (30*(3^digs.length*p)) := by
      have he' : Van (A (v++M++[h,c]) - (A (v++M)^3+C h*A (v++M)^4-C c*A (v++M++[h])^2))
          (30*(3^digs.length*p)) := by
        apply Van.of_eq
        intro i hi
        exact append_two_window hv' M hm (by omega) hhc.1 hhc.2
          (N := i) (by rw [wt,width, if_neg (by omega)]; omega) i le_rfl
      have hvM := van_A (v++M)
      rw [wt] at hvM
      convert he'.add (((hvM.pow 4).left (C h)).cut (by omega)) using 1
      ring
    have hy' := (hy.pow (3^digs.length)).cut (show 2*(3^digs.length*p) ≤ _ by ring_nf; omega)
    have hz' := (hz.pow (3^digs.length)).cut (show 9*(3^digs.length*p) ≤ _ by ring_nf; omega)
    have step := tracks_step ha hy' hz' ho hu' ih
    have hh := labels_step y z a b h c digs
    dsimp only at step hh ⊢
    rw [hh.2, hh.1, List.length_cons, pow_succ, pow_mul, pow_mul z,
      mul_comm (3^digs.length) 3, mul_assoc, balance, middle]
    simpa only [M, v, y, z, List.dropLast_append_of_ne_nil (by simp : [h,c] ≠ []),
      List.dropLast_cons_cons, List.dropLast_singleton, List.append_assoc] using step


/-- Family zero is reserved for the two-digit center. For a long
center x is the formal label coefficient before the outer signs. -/
def survivor (a b : 𝔽) (digs : Steps) (r j : ℕ) (x : 𝔽) :=
  if digs = [] then r = 0 ∧ j = 0 ∧ x = 1 else
    1 ≤ j ∧ j ≤ digs.length ∧
    selected (transferState a b 1 0 digs).1 (transferState a b 0 1 digs).1 j r x

def correctionSize (n r j : ℕ) :=
  if n = 0 then 11 else 10*3^n - (if r = 1 then 2 else 1)*3^(n-j)

theorem survivor_exists (ha : a ≠ 0) (hb : b ≠ 0) (hd : validSteps digs) :
    ∃ r j x, survivor a b digs r j x := by
  by_cases he : digs = []
  · exact ⟨0,0,1,by simp [survivor,he]⟩
  obtain ⟨j,r,x,h⟩ := selected_exists ha hb hd he
  exact ⟨r,j,x,by rwa [survivor, if_neg he]⟩

theorem survivor_size (h : survivor a b digs r j x) :
    9*3^digs.length < correctionSize digs.length r j ∧
    correctionSize digs.length r j ≤ 11*3^digs.length ∧
    (digs ≠ [] → correctionSize digs.length r j < 10*3^digs.length) := by
  by_cases he : digs = []
  · simp [he,correctionSize]
  rw [survivor, if_neg he] at h
  have hh := Nat.pow_le_pow_right (by decide : 0 < 3)
    (show digs.length-j+1 ≤ digs.length by omega)
  have hp : 0 < 3^(digs.length-j) := by positivity
  rw [pow_succ] at hh
  rw [correctionSize,if_neg (List.length_pos_iff.mpr he).ne']
  split <;> omega

theorem center_first (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hx : blockSign l ≠ 0) (ht : blockSign (S::l) ≠ 0)
    (hw : W (baseWord l ++ S) = 2*p)
    (ha : a ≠ 0) (hb : b ≠ 0) (hd : validSteps digs) (hc : balance a b digs = 0)
    (h : survivor a b digs r j x) :
    First (A (baseWord (middle a b digs::S::l)) - incoming l S ^ (3^digs.length))
      (correctionSize digs.length r j * p)
      (if r = 1 then x else x*(-S.headD 0)) := by
  let v := baseWord (S::l)
  have hp : 0 < p := by have := W_pos (baseWord l ++ S); omega
  have hv' : validBlocks (S::l) := by simpa [validBlocks] using And.intro hu hv
  have hw' : W v = 2*p := by unfold v; rw [baseWord,W_zero,hw]
  have hy : First (A v) (2*p) (blockSign (S::l)) :=
    ⟨hw' ▸ van_A v,by rw [← hw']; exact blockSign_eq hv',ht⟩
  obtain ⟨hB,hz,_⟩ := left_terms hv hu hs hx hw
  have hm := (middle_spec a b digs).2.2.1.mpr ⟨ha,hb,hd⟩
  have hh := middle_weight v (base_boundary _) hm
  rw [hw'] at hh
  have hn := Nat.mul_le_mul_right p (survivor_size h).2.1
  have hq : 0 < 3^digs.length*p := by positivity
  suffices First (A (v++middle a b digs) - incoming l S ^ (3^digs.length))
      (correctionSize digs.length r j * p) (if r = 1 then x else x*(-S.headD 0)) by
    apply this.congr (m := 12*3^digs.length*p)
    · rw [baseWord, sub_sub_sub_cancel_right]
      apply van_zero_append
      rw [hh]; ring_nf; omega
    · ring_nf at hn hq ⊢; omega
  by_cases he : digs = []
  · subst digs
    rw [survivor,if_pos rfl] at h
    obtain ⟨rfl,rfl,rfl⟩ := h
    have he : a = b := sub_eq_zero.mp hc
    obtain ⟨_,_,hs'⟩ := first_pair_error hv hu hs hx hw ha hb
    have hl : First (A (baseWord l ++ S)) (2*p) (blockSign (S::l)) := by
      have hh := blockSign_eq hv'
      rw [baseWord,coeff_W_zero,hw] at hh
      exact ⟨hw ▸ van_A _,hh,ht⟩
    have hf := ((hy.pow 3).mul hl).mul hB
    rw [show 3*(2*p)+2*p+3*p = 11*p by omega, ← pow_succ,
      show blockSign (S::l)^4 = 1 by
        rw [show 4 = 2*2 by decide, pow_mul, unit_sq ht, one_pow], one_mul] at hf
    simp only [middle, List.length_nil, correctionSize, if_pos, pow_zero,pow_one, one_mul,
      if_neg (by decide : (0 : ℕ) ≠ 1)]
    exact hf.congr (hs' he) (Nat.lt_succ_self _)
  · have hg := middle_tracks hv hu hs hx hw ha hb hd
    dsimp only [tracks] at hg
    have hD := hg.2.2.1
    rw [errE,hc,map_zero,zero_mul,sub_zero] at hD
    rw [survivor,if_neg he] at h
    obtain ⟨d,hd',hdn⟩ := realize_first hy hz hp h.2.2 h.2.1
    have ht' : correctionSize digs.length r j * p = d := by
      rw [correctionSize, if_neg (List.length_pos_iff.mpr he).ne',Nat.sub_mul]; omega
    rw [ht']
    apply hd'.congr hD
    have hlt := Nat.mul_lt_mul_of_pos_right ((survivor_size
      (show survivor a b digs r j x by rwa [survivor,if_neg he])).2.2 he) hp
    rw [ht',mul_assoc 10] at hlt
    exact hlt

end WittCarryAtlas.Ternary
