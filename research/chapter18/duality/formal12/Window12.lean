import Group11

noncomputable section
namespace Window12
open Polynomial Matrix7 Stabilizer10 Group11
open scoped Classical
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {I e n J m w : ℕ} {A B p : P}

/-- Higher absolute degree only consumes the relative precision of the unit. -/
theorem gain (hp : X^J ∣ p) (h : X^w ∣ A-B) :
    X^(J+w) ∣ p.comp (X*A) - p.comp (X*B) := by
  obtain ⟨q,hq⟩ := hp
  obtain ⟨r,hr,_⟩ := Normal9.powers J A B
  have hd : X^w ∣ X*A-X*B := by rw [← mul_sub]; exact dvd_mul_of_dvd_right h _
  have hq' := congruence hd q
  rw [hq, mul_comp, mul_comp, X_pow_comp, X_pow_comp, mul_pow, mul_pow,
    mul_assoc, mul_assoc (X^J) (B^J), ← mul_sub, pow_add]
  apply mul_dvd_mul (dvd_refl _)
  rw [show A^J * q.comp (X*A) - B^J * q.comp (X*B) =
    (A^J-B^J)*q.comp (X*A) + B^J*(q.comp (X*A)-q.comp (X*B)) by ring, hr]
  exact dvd_add (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h _) _) (dvd_mul_of_dvd_right hq' _)

def Tail (J m : ℕ) := {v : Step6.Jet m // X^J ∣ poly v}

theorem stays (a : Stab I e n) (v : Tail J m) :
    X^J ∣ poly (applyJet (poly a.val) v.val) := by
  have hv := v.property
  obtain ⟨q,hq⟩ := hv
  have h : X^J ∣ (poly v.val).comp (f a) := by
    rw [hq,mul_comp,X_pow_comp,f,mul_pow]
    exact dvd_mul_of_dvd_left (dvd_mul_right _ _) _
  apply X_pow_dvd_iff.mpr
  intro i hi
  by_cases hm : i < m
  · let k : Fin m := ⟨i,hm⟩
    change (poly _).coeff k.val = 0
    rw [coeffPoly,applyJet]
    split
    · rw [← coeffPoly v.val k]
      exact X_pow_dvd_iff.mp v.property _ hi
    · exact X_pow_dvd_iff.mp h _ hi
  · rw [poly,finsetSum_coeff]
    apply Finset.sum_eq_zero
    intro j _
    rw [coeff_C_mul_X_pow,if_neg (by omega)]

def act (a : Stab I e n) (v : Tail J m) : Tail J m :=
  ⟨_,stays a v⟩

theorem retained (a : Stab I e n) (v : Tail J m) (k : Fin m) (hk : ¬3 ∣ k.val) :
    (act a v).val k = ∑ i : Fin m, ((f a)^i.val).coeff k.val * v.val i := by
  change applyJet _ _ k = _
  rw [applyJet,if_neg hk,coeffAction]; rfl

variable [Fact (e ≤ n+1)]

theorem mulAct (hw : w ≤ n+1) (a b : Stab I e n) (v : Tail J (J+w)) :
    act (a*b) v = act a (act b v) := by
  have ht : X^w ∣ unit (a*b).val - body a b :=
    dvd_trans (pow_dvd_pow _ hw) (trunc a b)
  have h := gain v.property ht
  rw [bodyEq, ← comp_assoc] at h
  apply Subtype.ext
  funext k
  by_cases hd : 3 ∣ k.val
  · simp [act,applyJet,hd]
  · have eq := descend (truncate (poly b.val) v.val) (poly a.val) k.val k.isLt hd
    have r := X_pow_dvd_iff.mp h _ k.isLt
    rw [coeff_sub, sub_eq_zero] at r
    change applyJet _ _ k = applyJet _ _ k
    rw [applyJet, if_neg hd, applyJet, if_neg hd]
    exact r.trans eq.symm

theorem oneAct (v : Tail J m) : act (1 : Stab I e n) v = v := by
  apply Subtype.ext
  funext k
  change applyJet _ _ k = _
  rw [applyJet]
  split
  · rfl
  · change ((poly v.val).comp (f (1 : Stab I e n))).coeff k.val = _
    rw [fOne, comp_X, coeffPoly]

end Window12
namespace Window12
open Polynomial Matrix7 Stabilizer10 Group11
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {I e n J m w : ℕ} (a : Stab I e n)

def Invisible (J m : ℕ) := ∀ v : Tail J m, act a v = v

def Column (m i : ℕ) := Match m ((f a)^i) (X^i)

theorem columns : Invisible a J m ↔ ∀ i, J ≤ i → i < m → Column a m i := by
  constructor
  · intro h i hi hm
    let u : Step6.Jet m := fun j => if j.val = i then 1 else 0
    have hu : poly u = X^i := by
      rw [poly, Finset.sum_eq_single (⟨i,hm⟩ : Fin m)]
      · simp [u]
      · intro j _ hj
        have ne : j.val ≠ i := fun he => hj (Fin.ext he)
        simp [u,ne]
      · simp
    let v : Tail J m := ⟨u, by rw [hu]; exact pow_dvd_pow _ hi⟩
    intro k hk hd
    let r : Fin m := ⟨k,hk⟩
    have he : applyJet (poly a.val) u r = u r := congrArg (fun z : Tail J m => z.val r) (h v)
    rw [applyJet, if_neg (show ¬3 ∣ r.val from hd), hu, X_pow_comp, ← coeffPoly u r, hu] at he
    exact he
  · intro h v
    apply Subtype.ext
    funext k
    by_cases hd : 3 ∣ k.val
    · exact if_pos hd
    · rw [retained _ _ _ hd]
      have e : ((poly v.val).comp (param 0)).coeff k.val = v.val k := by
        simp [param,coeffPoly]
      rw [coeffAction] at e
      refine Eq.trans ?_ e
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : J ≤ i.val
      · rw [h i.val hi i.isLt k.val k.isLt hd]
        simp [param]
      · have z := X_pow_dvd_iff.mp v.property i.val (by omega)
        rw [coeffPoly] at z
        rw [z,mul_zero,mul_zero]

def FirstThree (J w : ℕ) :=
  ∀ i, J ≤ i → i < J+w → i < J+3 → Column a (J+w) i

theorem deep (h : FirstThree a J w) :
    X^(w-2) ∣ unit a.val-1 := by
  suffices ∀ d ≤ w-2, X^d ∣ unit a.val-1 from this _ le_rfl
  intro d hd
  induction d with
  | zero => simp
  | succ d ih =>
    have t := ih (by omega)
    apply Normal9.nextCut t
    obtain ⟨i,hi,hj,hn,hk⟩ :
        ∃ i : ℕ, J ≤ i ∧ i < J+3 ∧ ¬3 ∣ i ∧ ¬3 ∣ (i+d) := by
      by_cases h0 : ¬3 ∣ J ∧ ¬3 ∣ (J+d)
      · exact ⟨J, by omega⟩
      by_cases h1 : ¬3 ∣ (J+1) ∧ ¬3 ∣ (J+1+d)
      · exact ⟨J+1, by omega⟩
      exact ⟨J+2, by omega⟩
    have z := h i hi (by omega) hj (i+d) (by omega) hk
    rw [f,mul_pow, coeff_X_pow_mul', if_pos (by omega), Nat.add_sub_cancel_left] at z
    have e : ((unit a.val)^i - (1:P)^i).coeff d = 0 := by
      rw [coeff_sub,one_pow,z,coeff_X_pow, coeff_one]
      by_cases hh : d = 0
      · simp [hh]
      · simp [hh]
    obtain ⟨p,hp,hc⟩ := Normal9.powers i (unit a.val) 1
    obtain ⟨q,hq⟩ := t
    rw [hp,hq,mul_assoc,coeff_X_pow_mul',if_pos le_rfl,Nat.sub_self] at e
    rw [hq, coeff_X_pow_mul',if_pos le_rfl,Nat.sub_self]
    change constantCoeff (q*p) = 0 at e
    rw [map_mul, show constantCoeff p = i from hc (constant _) (by simp)] at e
    exact (mul_eq_zero.mp e).resolve_right (fun he => hn ((ZMod.natCast_eq_zero_iff _ _).mp he))

theorem quiet {i d : ℕ} (h : X^d ∣ unit a.val - 1) (hk : m ≤ i+d) :
    Column a m i := by
  obtain ⟨p,hp,_⟩ := Normal9.powers i (unit a.val) 1
  rw [one_pow] at hp
  have e : X^(i+d) ∣ (f a)^i-X^i := by
    rw [f,mul_pow,show X^i * unit a.val ^ i - (X:P)^i = X^i * (unit a.val ^ i-1) by ring,
      hp,pow_add]
    exact mul_dvd_mul (dvd_refl _) (dvd_mul_of_dvd_left h _)
  intro j hj _
  have eq := X_pow_dvd_iff.mp e j (lt_of_lt_of_le hj hk)
  rwa [coeff_sub,sub_eq_zero] at eq

theorem kernel : Invisible a J (J+w) ↔ FirstThree a J w := by
  rw [columns]
  constructor
  · exact fun h i hi hj _ => h i hi hj
  · intro h i hi hj
    by_cases hi' : i < J+3
    · exact h i hi hj hi'
    exact quiet a (deep a h) (by omega)

theorem bounds :
    (X^w ∣ unit a.val-1 → Invisible a J (J+w)) ∧
    (Invisible a J (J+w) → X^(w-2) ∣ unit a.val-1) :=
  ⟨fun h => (columns a).mpr fun i hi _ => quiet a h (by omega),
    fun h => deep a ((kernel a).mp h)⟩

theorem cube (i : ℕ) (hi : 3 ∣ i) : Column a m i := by
  intro k _ hk
  rw [coeff_X_pow, if_neg (by intro h; exact hk (h.symm ▸ hi))]
  exact cubeColumn (poly a.val) i k hi hk

theorem compressed : Invisible a J (J+w) ↔
    ∀ i, J ≤ i → i < J+w → i < J+3 → ¬3 ∣ i → Column a (J+w) i := by
  rw [kernel]
  constructor
  · exact fun h i hi hj hl _ => h i hi hj hl
  · intro h i hi hj hl
    by_cases hc : 3 ∣ i
    · exact cube a i hc
    exact h i hi hj hl hc

theorem sharp :
    ∃ g : Stab 2 6 5, Invisible g 2 (2+6) ∧ ¬X^5 ∣ unit g.val-1 := by
  let d : Slots 2 6 5 := ⟨⟨3,by decide⟩, by unfold Free; decide⟩
  have hi : ((2 : ℕ) : K) ≠ 0 := by decide
  have he : 6 ≤ 5+1 := by decide
  let g := generator hi he d
  obtain ⟨h,hc⟩ := firstChange hi he d
  change X^4 ∣ unit g.val-1 at h
  change (unit g.val).coeff 4 * (2 : ℕ) = 1 at hc
  refine ⟨g,(compressed g).mpr ?_,?_⟩
  · intro i hi' hj hl hd
    rcases (show i = 2 ∨ i = 4 by omega) with rfl|rfl
    · exact g.property
    · exact quiet g h (by decide)
  · intro hz
    have h0 := X_pow_dvd_iff.mp hz 4 (by decide)
    rw [coeff_sub,coeff_one,if_neg (by decide),sub_zero] at h0
    rw [h0,zero_mul] at hc
    exact zero_ne_one hc

end Window12

#print axioms Window12.gain
#print axioms Window12.stays
#print axioms Window12.retained
#print axioms Window12.mulAct
#print axioms Window12.oneAct
#print axioms Window12.columns
#print axioms Window12.deep
#print axioms Window12.quiet
#print axioms Window12.kernel
#print axioms Window12.bounds
#print axioms Window12.compressed
#print axioms Window12.sharp
