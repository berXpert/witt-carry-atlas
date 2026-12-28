import WittCarryAtlas.Binomial.Lift23

/-! # Width-dependent parent kernels and the degree-405 boundary

All cutoffs are exclusive. The formal algebra works at arbitrary widths.
The application to the word identity uses 1 ≤ w ≤ 81.
-/
noncomputable section
open Polynomial
set_option maxRecDepth 8192
namespace WittCarryAtlas.Binomial.Lift24
open Witt Ternary Lift18 Lift22
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {s u c : 𝔽} {D Q g h k Y Z E₁ E₂ P R f : 𝒫} {w r j q : ℕ}

def slots (w : ℕ) := (w+2)/3

def Ker (s : 𝔽) (g : 𝒫) (w r : ℕ) (D h : 𝒫) :=
  Van D 405 ∧ Van h (729+r) ∧ Van (δ s g D h) (1215+w)

theorem kernel (hs : s ≠ 0) (hg : HasOrder g 486) (hr : r ≤ w) :
    (∃ h, Ker s g w r D h) ↔ Van D (405+slots r) := by
  unfold slots
  constructor
  · rintro ⟨h,_,hh,hk⟩
    have hv : Van g 486 := le_of_eq hg.symm
    have hx : Van (C s * D^3) (486+(729+r)) := by
      simpa [δ] using (hk.cut (show 486+(729+r) ≤ 1215+w by omega)).sub (hv.mul hh)
    apply le_order_iff.mpr
    intro i hi
    have he := le_order_iff.mp hx (i*3) (by omega)
    rw [coeff_C_mul,← expand_cube,coeff_expand_mul (by decide : 0 < 3)] at he
    exact (mul_eq_zero.mp he).resolve_left hs
  · intro hd
    have hh : Van (0-C s*D^3) (486+(729+r)) :=
      (Van.zero _).sub (((hd.pow 3).left _).cut (by omega))
    obtain ⟨h,hv,hk⟩ := fill hg hh (1215+w)
    refine ⟨h,hd.cut (by omega),hv,?_⟩
    rw [show 0-C s*D^3-g*h = 0-δ s g D h by unfold δ; ring] at hk
    simpa using (Van.zero (1215+w)).sub hk

theorem unique (hg : HasOrder g 486) {B : 𝒫} (hd : Van (D-B) (405+slots w))
    (hk : Ker s g w r D h) (hl : Ker s g w r B k) : Van (h-k) (729+w) := by
  have hx := hk.2.2.sub hl.2.2
  rw [← delta_sub,δ] at hx
  have hv : Van (g*(h-k)) (1215+w) := by
    simpa using hx.sub (((hd.pow 3).left (C s)).cut
      (show 1215+w ≤ 3*(405+slots w) by unfold slots; omega))
  unfold Van at hv ⊢
  rwa [trailingDegree_mul,hg,show 1215+w = 486+(729+w) by omega,ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)] at hv

theorem survives (hs : s ≠ 0) (hg : HasOrder g 486) (hr : r ≤ w)
    (hd : First D (405+j) c) :
    (∃ h, Ker s g w r D h) ↔ r ≤ 3*j := by
  rw [kernel hs hg hr]
  unfold slots
  constructor
  · intro hv
    by_contra h
    exact hd.2.2 (hd.2.1.symm.trans (le_order_iff.mp hv _ (by omega)))
  · intro h
    exact hd.1.cut (by omega)

private theorem mon (j : ℕ) : First (X^j : 𝒫) j 1 :=
  ⟨le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _)),by simp,one_ne_zero⟩

/-- Both components are zero as jets precisely from r = 3⌈w/3⌉−2. -/
theorem cutoff (hs : s ≠ 0) (hg : HasOrder g 486) (hr : r ≤ w) :
    (∀ D h, Ker s g w r D h → Van D (405+slots w) ∧ Van h (729+w)) ↔
      3*slots w-2 ≤ r := by
  constructor
  · intro h
    by_contra ht
    obtain ⟨k,hk⟩ := (kernel (D:=X^(405+slots r)) hs hg hr).mpr (mon _).1
    have he := (h _ _ hk).1
    have hz := le_order_iff.mp he (405+slots r) (by unfold slots at *; omega)
    simp at hz
  · intro ht D h hk
    have hp := (kernel hs hg hr).mp ⟨h,hk⟩
    have hd := hp.cut (show 405+slots w ≤ 405+slots r by unfold slots at *; omega)
    have h0 : Ker s g w r 0 0 := ⟨Van.zero _,Van.zero _,by simpa [δ] using Van.zero (1215+w)⟩
    exact ⟨hd,by simpa using unique hg (by simpa using hd) hk h0⟩

def Linked (q : ℕ) (D Q : 𝒫) := Van (Q - (-(D^3))) (1215+q)

def Equal (q : ℕ) (s u : 𝔽) (D Q : 𝒫) := Van (mapA u s (-s) D-Q) (1215+q)

theorem mismatch (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked q D Q)
    (hd : First D j c) (lo : 405 < j) (hi : j < 405+q) :
    First (mapA u s (-s) D-Q) (810+j) (-u*c) := by
  have hf := Lift23.formal_first hs hu hd
  have hq : Van Q (810+j+1) := by
    have he := Van.cut hl (show 810+j+1 ≤ 1215+q by omega)
    simpa using he.sub ((hd.1.pow 3).cut (show 810+j+1 ≤ 3*j by omega))
  apply hf.congr _ (show 810+j < 810+j+1 by omega)
  simpa using (Van.zero (810+j+1)).sub hq

private theorem positive (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked q D Q) (hd : Van D 406) :
    Equal q s u D Q → Van D (405+q) := by
  intro he
  apply le_order_iff.mpr
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    by_cases h : i < 406
    · exact le_order_iff.mp hd i h
    by_contra hc
    have hv : First D i (D.coeff i) :=
      ⟨le_order_iff.mpr (fun k hk => ih k hk (by omega)),rfl,hc⟩
    have hf := mismatch hs hu hl hv (by omega) hi
    exact hf.2.2 (hf.2.1.symm.trans (le_order_iff.mp (show Van _ (1215+q) from he) _ (by omega)))

private theorem zero_case (hs : s ≠ 0) (hl : Linked q D Q) (hd : Van D (405+q)) :
    Equal q s u D Q := by
  have hq : Van Q (1215+q) := by
    simpa using Van.sub hl ((hd.pow 3).cut (show 1215+q ≤ 3*(405+q) by omega))
  unfold Equal
  rw [Lift23.shift_formula hs]
  exact ((((mon 810).1.left _).mul hd).cut (by omega)).sub hq

private theorem pure (hs : s ≠ 0) (c : 𝔽) :
    mapA 1 s (-s) (slot 405 c) = -((slot 405 c)^3) := by
  rw [Lift23.shift_formula hs,slot,mul_pow,cube_const,← pow_mul,map_neg,map_one]
  rw [show 405*3 = 810+405 by decide,pow_add]
  ring

private theorem strip (hl : Linked q D Q) (p : 𝒫) :
    Linked q (D-p) (Q-(-(p^3))) := by
  unfold Linked
  rw [sub_pow_char]
  convert (show Van _ (1215+q) from hl) using 1
  ring

private theorem strip_eq (hs : s ≠ 0) (c : 𝔽) :
    Equal q s 1 (D-slot 405 c) (Q-(-((slot 405 c)^3))) ↔ Equal q s 1 D Q := by
  unfold Equal
  rw [map_sub,pure hs,sub_sub_sub_cancel_right]

/-- Exactly the zero jet and, at multiplier one, a single pure slot agree. -/
theorem agreement (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked q D Q) (hd : Van D 405) :
    Equal q s u D Q ↔ Van D (405+q) ∨
      (u = 1 ∧ Van (D-slot 405 (D.coeff 405)) (405+q)) := by
  constructor
  · intro he
    by_cases hz : D.coeff 405 = 0
    · left
      apply positive hs hu hl _ he
      apply le_order_iff.mpr
      intro i hi
      rcases Nat.lt_or_eq_of_le (Nat.lt_succ_iff.mp hi) with h|rfl
      · exact le_order_iff.mp hd i h
      · exact hz
    by_cases hq : q = 0
    · exact Or.inl (hd.cut (by omega))
    have hf := Lift23.formal_first hs hu (show First D 405 (D.coeff 405) from ⟨hd,rfl,hz⟩)
    have hc := Van.eq he 1215 (by omega)
    have ha := Van.eq hl 1215 (by omega)
    have hcub : (D^3).coeff 1215 = D.coeff 405 := by
      simpa only [show (D.coeff 405)^3 = D.coeff 405 from
        (show ∀ x : 𝔽, x^3 = x by decide) _] using
          ((show First D 405 (D.coeff 405) from ⟨hd,rfl,hz⟩).pow 3).2.1
    rw [coeff_neg,hcub] at ha
    have hu1 : u = 1 := by
      have heq : -u*D.coeff 405 = -D.coeff 405 := by
        exact hf.2.1.symm.trans (hc.trans ha)
      exact neg_injective (mul_right_cancel₀ hz (by simpa using heq : -u*D.coeff 405 = -1*D.coeff 405))
    subst u
    right
    refine ⟨rfl,positive hs one_ne_zero (strip hl _) ?_ ((strip_eq hs _).mpr he)⟩
    apply le_order_iff.mpr
    intro i hi
    rw [coeff_sub,slot,coeff_C_mul_X_pow]
    split
    · subst i; exact sub_self _
    · rw [le_order_iff.mp hd i (by omega),sub_zero]
  · rintro (hv|⟨rfl,hv⟩)
    · exact zero_case hs hl hv
    · exact (strip_eq hs _).mp (zero_case hs (strip hl _) hv)


theorem at405 (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked q D Q)
    (hd : First D 405 c) (hq : 1 ≤ q) :
    Equal q s u D Q ↔ u = 1 ∧ Van (D-slot 405 c) (405+q) := by
  rw [agreement hs hu hl hd.1,hd.2.1,or_iff_right]
  intro hv
  exact hd.2.2 (hd.2.1.symm.trans (le_order_iff.mp hv _ (by omega)))

theorem nonzero_equal (hs : s ≠ 0) (hu : u ≠ 0) (hg : HasOrder g 486)
    (hw : 1 ≤ w) (hr : r ≤ w) :
    (∃ D h Q, Ker s g w r D h ∧ ¬ Van D (405+slots w) ∧
      Linked (slots w) D Q ∧ Equal (slots w) s u D Q) ↔ r = 0 ∧ u = 1 := by
  constructor
  · rintro ⟨D,h,Q,hk,hn,hl,he⟩
    obtain ⟨hu1,hp⟩ := ((agreement hs hu hl hk.1).mp he).resolve_left hn
    refine ⟨?_,hu1⟩
    by_contra hz
    have hv := (kernel hs hg hr).mp ⟨h,hk⟩
    have hc := le_order_iff.mp hv 405 (by unfold slots; omega)
    apply hn
    simpa [hc,slot] using hp
  · rintro ⟨rfl,rfl⟩
    obtain ⟨h,hk⟩ := (kernel (D:=X^405) hs hg hr).mpr (mon 405).1
    refine ⟨X^405,h,-((X^405)^3),hk,?_,?_,?_⟩
    · intro h0
      have hx := le_order_iff.mp h0 405 (by unfold slots; omega)
      simp at hx
    · unfold Linked
      rw [sub_self]
      exact Van.zero _
    · unfold Equal
      rw [(Lift23.boundary hs).1,sub_self]
      exact Van.zero _

/-- Only the first q slots are needed after the old discrepancy origin. -/
theorem linked (hw : w ≤ 81) (h₁ : Lift23.Step s Y E₁ P) (h₂ : Lift23.Step s Z E₂ R)
    (he : Van (E₁-E₂) (1215+w)) : Linked (slots w) (Y-Z) (P-R) := by
  have hv := (Van.sub h₁ h₂).cut
    (show 1215+slots w ≤ 1296 by unfold slots; omega)
  have hc := he.cut (show 1215+slots w ≤ 1215+w by unfold slots; omega)
  unfold Linked
  rw [sub_pow_char]
  convert hv.sub (hc.left (C s)) using 1
  ring

theorem transformed (hw : w ≤ 81) (hs : s ≠ 0) (hu : u ≠ 0)
    (h₁ : Lift23.Step s Y E₁ P) (h₂ : Lift23.Step s Z E₂ R)
    (hf : HasOrder f 1) (hg : HasOrder g 1)
    (he : Van (E₁.comp f-E₂.comp g) (1215+w)) (hd : Van (Y.comp f-Z.comp g) 405) :
    let d := Y.comp f-Z.comp g
    Equal (slots w) s u d (P.comp f-R.comp g) ↔ Van d (405+slots w) ∨
      (u = 1 ∧ Van (d-slot 405 (d.coeff 405)) (405+slots w)) :=
  agreement hs hu (linked hw (h₁.subst hf) (h₂.subst hg) he) hd

end WittCarryAtlas.Binomial.Lift24
