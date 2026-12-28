import WittCarryAtlas.Binomial.Lift22

/-! # First disagreement of linear shift and linked parent transport

The source window ends at 414 inclusive and the target at 1224.
The word application uses full discrepancy agreement, including cube slots.
-/
noncomputable section
open Polynomial
set_option maxRecDepth 8192
namespace WittCarryAtlas.Binomial.Lift23
open Witt Ternary Lift18 Lift22 Response18 List18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {s u c x β a b : 𝔽} {D Q Y Z E₁ E₂ P R f g : 𝒫} {j r n : ℕ} {w : List 𝔽}

/-- Linked output Q agrees with the negative cube of the source difference D. -/
def Linked (D Q : 𝒫) := Van (Q - (-(D^3))) 1225

theorem shift_formula (hs : s ≠ 0) (u : 𝔽) (D : 𝒫) :
    mapA u s (-s) D = C (-u)*X^810*D := by
  change C (u*s/(-s))*X^810*D = _
  rw [div_neg_eq_neg_div,mul_div_cancel_right₀ _ hs]

private theorem mon (j : ℕ) : First (X^j : 𝒫) j 1 :=
  ⟨le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _)),by simp,one_ne_zero⟩

theorem formal_first (hs : s ≠ 0) (hu : u ≠ 0) (hd : First D j c) :
    First (mapA u s (-s) D) (810+j) (-u*c) := by
  rw [shift_formula hs]
  simpa using ((mon 810).scale (neg_ne_zero.mpr hu)).mul hd

theorem actual_first (hl : Linked D Q) (hd : First D j c) (hj : 3*j < 1225) :
    First Q (3*j) (-c) := by
  have he := (hd.pow 3).scale (show (-1:𝔽) ≠ 0 by decide)
  rw [show c^3 = c from (show ∀ x : 𝔽, x^3 = x by decide) c] at he
  have hv : First (-(D^3)) (3*j) (-c) := by simpa using he
  exact hv.congr hl hj

theorem actual_silent (hl : Linked D Q) (hd : Van D 409) : Van Q 1225 := by
  simpa using hl.sub ((hd.pow 3).cut (show 1225 ≤ 3*409 by decide))

/-- Any degree strictly after 405 shifts before the cube appears. -/
theorem mismatch (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked D Q)
    (hd : First D j c) (lo : 405 < j) (hi : j < 415) :
    First (mapA u s (-s) D-Q) (810+j) (-u*c) := by
  have hf := formal_first hs hu hd
  have hq : Van Q (810+j+1) := by
    have he := Van.cut hl (show 810+j+1 ≤ 1225 by omega)
    simpa using he.sub ((hd.1.pow 3).cut (show 810+j+1 ≤ 3*j by omega))
  apply hf.congr _ (show 810+j < 810+j+1 by omega)
  simpa using (Van.zero (810+j+1)).sub hq

theorem agreement (hs : s ≠ 0) (hu : u ≠ 0) (hl : Linked D Q) (hd : Van D 406) :
    Van (mapA u s (-s) D-Q) 1225 ↔ Van D 415 := by
  constructor
  · intro he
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
      exact hf.2.2 (hf.2.1.symm.trans (le_order_iff.mp he _ (by omega)))
  · intro hv
    rw [shift_formula hs]
    exact (((mon 810).1.left _).mul hv).sub (actual_silent hl (hv.cut (by decide)))

/-- The strict lower bound matters even when the source jet is nonzero. -/
theorem boundary (hs : s ≠ 0) :
    mapA 1 s (-s) (X^405) = -((X^405 : 𝒫)^3) ∧ ¬ Van (X^405) 415 := by
  constructor
  · rw [shift_formula hs,map_neg,map_one,neg_mul,one_mul,neg_mul,← pow_add,← pow_mul]
  · intro h
    have hz := le_order_iff.mp h 405 (by decide)
    simp at hz

/-- Survival here means that a formal h exists, independently of word occurrence. -/
theorem survives (hs : s ≠ 0) (hg : HasOrder g 486) (hr : r ≤ 30) (hd : First D j c) :
    (∃ h, Kernel s g (729+r) D h) ↔ 1215+r ≤ 3*j := by
  rw [kernel_iff hs hg (by omega) (by omega)]
  constructor
  · intro hv
    by_contra h
    exact hd.2.2 (hd.2.1.symm.trans (le_order_iff.mp hv j (by omega)))
  · intro h
    exact hd.1.cut (by omega)

theorem last_slot (hs : s ≠ 0) (hg : HasOrder g 486) (hr : r ≤ 30) :
    (∃ D h, Kernel s g (729+r) D h ∧ ¬ Van D 415) ↔ r ≤ 27 := by
  constructor
  · rintro ⟨d,h,hk,hn⟩
    have hv := (kernel_iff hs hg (m:=729+r) (by omega) (by omega)).mp ⟨h,hk⟩
    by_contra h
    exact hn (hv.cut (by omega))
  · intro h
    obtain ⟨v,hv⟩ := (survives hs hg hr (mon 414)).mpr (by omega)
    refine ⟨X^414,v,hv,?_⟩
    intro he
    have hz := le_order_iff.mp he 414 (by decide)
    simp at hz

/-- The parent formula for one history, before fixing an observation. -/
def Step (s : 𝔽) (Y E P : 𝒫) := Van (P - (-(Y^3)-C s*E)) 1296

theorem linked (h₁ : Step s Y E₁ P) (h₂ : Step s Z E₂ R)
    (he : Van (E₁-E₂) 1225) : Linked (Y-Z) (P-R) := by
  unfold Linked
  rw [sub_pow_char]
  have hv := (Van.sub h₁ h₂).cut (show 1225 ≤ 1296 by decide)
  convert hv.sub (he.left (C s)) using 1
  ring

theorem Step.subst (h : Step s Y E₁ P) (hf : HasOrder f 1) :
    Step s (Y.comp f) (E₁.comp f) (P.comp f) := by
  obtain ⟨q,hq⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp (show Van _ 1296 from h))
  have hv : Van f 1 := le_of_eq hf.symm
  have he := (hv.pow 1296).right (q.comp f)
  have hh := congrArg (fun p : 𝒫 => p.comp f) hq
  simp only [sub_comp,neg_comp,pow_comp,mul_comp,C_comp,X_comp] at hh
  unfold Step
  rw [hh]
  simpa using he

private theorem append (w : List 𝔽) (hs : s ≠ 0) :
    A (w++[-s]) = -(B w)-C s*E w s := by
  rw [show A (w++[-s]) = B w-C (-s)*A w^2 from
    U_append_sign w (sq_eq_one_iff.mp (unit_sq (neg_ne_zero.mpr hs))),E,map_neg]
  have hc : (C s : 𝒫)^2 = 1 := by rw [← map_pow,unit_sq hs,map_one]
  have htwo : (2:𝒫) = -1 := by
    rw [show (2:𝒫) = C (2:𝔽) by rw [map_ofNat],
      show (2:𝔽) = -1 by decide,map_neg,map_one]
  rw [mul_sub,← mul_assoc,← sq,hc,one_mul]
  have hneg : -(B w)-B w = B w := by
    rw [sub_eq_add_neg,← two_mul,htwo,neg_one_mul,neg_neg]
  calc
    _ = B w + C s*A w^2 := by ring
    _ = _ := by
      exact (congrArg (fun p => p+C s*A w^2) hneg.symm).trans (by ring)

/-- Nine units in a Start state, followed by the last two source units.
No tie assumption is needed for the polynomial identity. -/
theorem word_step (hw : Start w 27 x β) (ha : a ≠ 0) (hb : b ≠ 0) (hs : s ≠ 0) :
    Step s (A (w++[a])) (E (w++[a]++[b]) s) (A (w++[a]++[b]++[-s])) := by
  have he := (hw.v ha hb).cut (show 1296 ≤ 54*27 by decide)
  have hv := ((hw.first_low ha).pow 4).left (C b)
  have hc := he.add hv
  unfold Step
  rw [append _ hs]
  convert (Van.zero 1296).sub hc using 1
  ring

/-- Any number of leading zeroes, nine initial units, then two further
units a,b. The source is w++[a]++[b] and the appended parent uses -s. -/
theorem eleven (z : ℕ) {i j k l o : 𝔽} {v : Pairs}
    (hi : i ≠ 0) (hj : j ≠ 0) (hk : k ≠ 0) (hl : l ≠ 0) (ho : o ≠ 0)
    (hv : List18.Units v) (hn : v.length = 2) (ha : a ≠ 0) (hb : b ≠ 0) (hs : s ≠ 0) :
    let w := run (seed z i j k l o) v
    Step s (A (w++[a])) (E (w++[a]++[b]) s) (A (w++[a]++[b]++[-s])) := by
  have hw := word_start z hi hj hk hl ho hv
  rw [hn,show 3*3^2 = 27 by decide] at hw
  exact word_step hw ha hb hs

/-- The same parameter change travels with each history. The two
histories may use different parameters before their keys are compared. -/
theorem transformed (hs : s ≠ 0) (hu : u ≠ 0)
    (h₁ : Step s Y E₁ P) (h₂ : Step s Z E₂ R) (hf : HasOrder f 1) (hg : HasOrder g 1)
    (he : Van (E₁.comp f-E₂.comp g) 1245)
    (hd : First (Y.comp f-Z.comp g) j c) (lo : 408 ≤ j) (hi : j ≤ 414) :
    First (mapA u s (-s) (Y.comp f-Z.comp g)-(P.comp f-R.comp g)) (810+j) (-u*c) :=
  mismatch hs hu (linked (h₁.subst hf) (h₂.subst hg) (he.cut (by decide))) hd
    (by omega) (by omega)

theorem raw (hs : s ≠ 0) (hu : u ≠ 0) (h₁ : Step s Y E₁ P) (h₂ : Step s Z E₂ R)
    (he : Van (E₁-E₂) 1245) (hd : First (Y-Z) j c) (lo : 408 ≤ j) (hi : j ≤ 414) :
    First (mapA u s (-s) (Y-Z)-(P-R)) (810+j) (-u*c) :=
  mismatch hs hu (linked h₁ h₂ (he.cut (by decide))) hd (by omega) (by omega)

end WittCarryAtlas.Binomial.Lift23
