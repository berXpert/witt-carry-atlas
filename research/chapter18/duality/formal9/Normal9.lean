import Shift8

noncomputable section
namespace Normal9
open Polynomial Shift8
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {U W V : P} {I n w : ℕ}

def err (I : ℕ) (V U : P) := U^I * V.comp (X*U) - 1

theorem powers (I : ℕ) (W U : P) :
    ∃ p : P, W^I-U^I = (W-U)*p ∧
      (W.coeff 0 = 1 → U.coeff 0 = 1 → p.coeff 0 = I) := by
  induction I with
  | zero => exact ⟨0, by simp⟩
  | succ I ih =>
    obtain ⟨p,e,h⟩ := ih
    refine ⟨p*W+U^I, ?_, ?_⟩
    · rw [mul_add, ← mul_assoc, ← e, pow_succ, pow_succ]
      ring
    · intro hw hu
      change constantCoeff (p*W+U^I) = _
      rw [map_add, map_mul, map_pow,
        show constantCoeff W = 1 from hw, show constantCoeff U = 1 from hu,
        show constantCoeff p = I from h hw hu, one_pow, mul_one, Nat.cast_succ]

theorem substitution (V f g : P) :
    ∃ q : P, V.comp f - V.comp g = (f-g)*q := by
  induction V using Polynomial.induction_on' with
  | add a b ia ib =>
    obtain ⟨p,hp⟩ := ia
    obtain ⟨q,hq⟩ := ib
    exact ⟨p+q, by rw [add_comp, add_comp, add_sub_add_comm, hp,hq,mul_add]⟩
  | monomial n a =>
    obtain ⟨p,hp,_⟩ := powers n f g
    refine ⟨C a*p, ?_⟩
    rw [monomial_comp, monomial_comp, ← mul_sub, hp]
    ring

theorem slope (I : ℕ) (hv : V.coeff 0 = 1) (hw : W.coeff 0 = 1)
    (hu : U.coeff 0 = 1) :
    ∃ p : P, err I V W - err I V U = (W-U)*p ∧ p.coeff 0 = I := by
  obtain ⟨p,hp,hc⟩ := powers I W U
  obtain ⟨q,hq⟩ := substitution V (X*W) (X*U)
  refine ⟨p*V.comp (X*U) + X*(q*W^I), ?_, ?_⟩
  · have e : V.comp (X*W) = (X*W-X*U)*q + V.comp (X*U) := sub_eq_iff_eq_add.mp hq
    unfold err
    rw [e, mul_add (W-U), ← mul_assoc (W-U) p, ← hp]
    ring
  · rw [coeff_add, coeff_X_mul_zero, add_zero]
    change constantCoeff (p * V.comp (X*U)) = _
    rw [map_mul, show constantCoeff p = I from hc hw hu,
      show constantCoeff (V.comp (X*U)) = 1 from (compHead hu hv).1, mul_one]

theorem changeAt (I : ℕ) (hv : V.coeff 0 = 1) (hw : W.coeff 0 = 1)
    (hu : U.coeff 0 = 1) (h : X^n ∣ W-U) :
    X^n ∣ err I V W - err I V U ∧
    (err I V W).coeff n - (err I V U).coeff n =
      (W.coeff n - U.coeff n) * I := by
  obtain ⟨p,hp,hc⟩ := slope I hv hw hu
  refine ⟨hp.symm ▸ dvd_mul_of_dvd_left h p, ?_⟩
  obtain ⟨q,hq⟩ := h
  rw [← coeff_sub, ← coeff_sub, hp, hq, mul_assoc, coeff_X_pow_mul', coeff_X_pow_mul',
    if_pos le_rfl, if_pos le_rfl, Nat.sub_self]
  change constantCoeff (q*p) = constantCoeff q * _
  rw [map_mul, show constantCoeff p = I from hc]

theorem nextCut {p : P} (h : X^n ∣ p) (e : p.coeff n = 0) : X^(n+1) ∣ p := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  rcases (Nat.le_of_lt_succ hi).eq_or_lt with rfl|hlt
  · exact e
  · exact X_pow_dvd_iff.mp h i hlt

def update (I n : ℕ) (V U : P) :=
  U + C (-(err I V U).coeff n / I) * X^n

theorem step (hv : V.coeff 0 = 1) (hu : U.coeff 0 = 1) (hi : (I : K) ≠ 0)
    (hn : 0 < n) (he : X^n ∣ err I V U) :
    (update I n V U).coeff 0 = 1 ∧ X^(n+1) ∣ err I V (update I n V U) := by
  let W := update I n V U
  have hw : W.coeff 0 = 1 := by
    unfold W update
    rw [coeff_add, coeff_C_mul_X_pow, if_neg hn.ne, add_zero, hu]
  have hd : X^n ∣ W-U := by
    unfold W update
    rw [add_sub_cancel_left]
    exact dvd_mul_left _ _
  obtain ⟨h,e⟩ := changeAt I hv hw hu hd
  refine ⟨hw, nextCut (by simpa only [sub_add_cancel] using dvd_add h he) ?_⟩
  have eq : W.coeff n - U.coeff n = -(err I V U).coeff n / I := by
    unfold W update
    rw [coeff_add, coeff_C_mul_X_pow, if_pos rfl, add_sub_cancel_left]
  rw [eq, div_mul_cancel₀ _ hi] at e
  exact sub_eq_iff_eq_add.mp e |>.trans (neg_add_cancel _)

def build (I : ℕ) (V : P) : ℕ → P
  | 0 => 1
  | n+1 => update I (n+1) V (build I V n)

theorem valid (hv : V.coeff 0 = 1) (hi : (I : K) ≠ 0) (n : ℕ) :
    (build I V n).coeff 0 = 1 ∧ X^(n+1) ∣ err I V (build I V n) := by
  induction n with
  | zero =>
    have h : (1 : P).coeff 0 = 1 := by simp
    refine ⟨h, X_pow_dvd_iff.mpr ?_⟩
    intro i hlt
    rw [show i = 0 by omega, build, err, one_pow, one_mul, coeff_sub, (compHead h hv).1, h, sub_self]
  | succ n ih => exact step hv ih.1 hi (Nat.succ_pos _) ih.2

theorem construct (hv : V.coeff 0 = 1) (hi : (I : K) ≠ 0) (hw : 2 ≤ w) :
    Normal I w (build I V (w-1)) V := by
  obtain ⟨h,e⟩ := valid hv hi (w-1)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ w)] at e
  exact ⟨h,hv,hi,hw,e⟩

theorem rigidity (hv : V.coeff 0 = 1) (hi : (I : K) ≠ 0)
    (hw : W.coeff 0 = 1) (hu : U.coeff 0 = 1)
    (he : X^n ∣ err I V W - err I V U) : X^n ∣ W-U := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := ih (dvd_trans (pow_dvd_pow _ (Nat.le_succ n)) he)
    refine nextCut h ?_
    have e := X_pow_dvd_iff.mp he n (Nat.lt_succ_self n)
    rw [coeff_sub, (changeAt I hv hw hu h).2] at e
    rw [coeff_sub]
    exact (mul_eq_zero.mp e).resolve_right hi

theorem unique (h : Normal I w W V) (g : Normal I w U V) :
    X^w ∣ W-U :=
  rigidity h.unitV h.invertible h.unitU g.unitU (dvd_sub h.exactJet g.exactJet)

theorem support (I : ℕ) (V : P) (n k : ℕ) (hk : n < k) :
    (build I V n).coeff k = 0 := by
  induction n with
  | zero => rw [build, coeff_one, if_neg hk.ne']
  | succ n ih =>
    rw [build, update, coeff_add, coeff_C_mul_X_pow, if_neg hk.ne', add_zero]
    exact ih (by omega)

theorem uniqueShort (h : Normal I w W V) (short : ∀ k, w ≤ k → W.coeff k = 0) :
    W = build I V (w-1) := by
  have hd := unique h (construct h.unitV h.invertible h.length)
  ext k
  rcases lt_or_ge k w with hk|hk
  · have e := X_pow_dvd_iff.mp hd k hk
    rwa [coeff_sub, sub_eq_zero] at e
  · have hl := h.length
    rw [short k hk, support _ _ _ _ (by omega)]

theorem compatible {T : P} (h : Normal I w W V) (g : Normal I n U T)
    (hn : n ≤ w) (same : X^n ∣ V-T) : X^n ∣ W-U := by
  have e : X^n ∣ err I V U - err I T U := by
    unfold err
    rw [sub_sub_sub_cancel_right, ← mul_sub, ← sub_comp]
    obtain ⟨q,hq⟩ := same
    rw [hq, mul_comp, X_pow_comp, mul_pow]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left (dvd_mul_right _ _) _) _
  have u : X^n ∣ err I V U := by
    simpa only [sub_add_cancel] using dvd_add e (show X^n ∣ err I T U from g.exactJet)
  exact rigidity h.unitV h.invertible h.unitU g.unitU
    (dvd_sub (dvd_trans (pow_dvd_pow _ hn) h.exactJet) u)

theorem restoreD7 (hv : V.coeff 0 = 1) (hi : (I : K) ≠ 0) (hw : 2 ≤ w)
    (a ρ : K) (R : P) (D t inv : ℕ)
    (hd : D = 10*6561+4374 ∨ D = 10*6561+2916)
    (ht : t < w) (bound : w ≤ 1458) (hinv : (I*inv)%729 = 1) :
    let f := X * build I V (w-1)
    (R.comp f).coeff (t+(I+D)) =
      ((aligned R V a ρ I D).comp f).coeff (t+(I+D)) +
        (if t = 0 then ρ*a else
          if D = 10*6561+2916 ∧ t = 729 then -(ρ*a*V.coeff 1*inv) else 0) :=
  d7 (construct hv hi hw) a ρ R D t inv hd ht bound hinv

end Normal9

#print axioms Normal9.slope
#print axioms Normal9.changeAt
#print axioms Normal9.step
#print axioms Normal9.valid
#print axioms Normal9.construct
#print axioms Normal9.rigidity
#print axioms Normal9.unique
#print axioms Normal9.support
#print axioms Normal9.uniqueShort
#print axioms Normal9.compatible
#print axioms Normal9.restoreD7
