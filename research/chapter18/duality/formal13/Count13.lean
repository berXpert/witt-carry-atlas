import Window12

noncomputable section
namespace Count13
open Polynomial Stabilizer10 Window12 Group11
open scoped Classical
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {I n e J w d : ℕ} {U : P}

/-- A column and destination both survive projection. -/
def Seen (J w d : ℕ) :=
  ∃ i, J ≤ i ∧ i+d < J+w ∧ ¬3 ∣ i ∧ ¬3 ∣ (i+d)

theorem early (J : ℕ) (h : d+2 < w) : Seen J w d := by
  by_cases h0 : ¬3 ∣ J ∧ ¬3 ∣ (J+d)
  · exact ⟨J, by omega⟩
  by_cases h1 : ¬3 ∣ (J+1) ∧ ¬3 ∣ (J+1+d)
  · exact ⟨J+1, by omega⟩
  exact ⟨J+2, by omega⟩

theorem residue : ¬Seen J w d ↔
    w ≤ d ∨
    (d+1 = w ∧ (3 ∣ J ∨ 3 ∣ (J+d))) ∨
    (d+2 = w ∧ (3 ∣ J ∨ 3 ∣ (J+d)) ∧ (3 ∣ (J+1) ∨ 3 ∣ (J+1+d))) := by
  constructor
  · intro h
    have a : ¬(J+d < J+w ∧ ¬3 ∣ J ∧ ¬3 ∣ J+d) := fun e => h ⟨J,le_rfl,e⟩
    have b : ¬(J+1+d < J+w ∧ ¬3 ∣ (J+1) ∧ ¬3 ∣ (J+1+d)) :=
      fun e => h ⟨J+1,Nat.le_succ _,e⟩
    have c : ¬d+2 < w := fun e => h (early J e)
    omega
  · rintro h ⟨i,hi,hj,ha,hb⟩
    have : i = J ∨ i = J+1 := by omega
    rcases this with rfl | rfl <;> omega

theorem expand (i : ℕ) (z : P) :
    ∃ Q : P, (1+z)^i = 1 + C (i : K)*z + z^2*Q := by
  induction i with
  | zero => exact ⟨0,by simp⟩
  | succ i ih =>
    obtain ⟨Q,h⟩ := ih
    refine ⟨C (i : K) + Q*(1+z), ?_⟩
    rw [pow_succ,h,Nat.cast_succ,map_add,map_one]
    ring

theorem linear (hw : 4 ≤ w) (h : X^(w-2) ∣ U-1)
    (i : ℕ) (hd : 0 < d) (ht : d < w) :
    (U^i).coeff d = (i : K) * U.coeff d := by
  obtain ⟨Q,hq⟩ := expand i (U-1)
  rw [show 1 + (U-1) = U by ring] at hq
  have hs : X^w ∣ (U-1)^2*Q := by
    apply dvd_mul_of_dvd_left
    rw [sq]
    exact dvd_trans (pow_dvd_pow _ (by omega : w ≤ w-2+(w-2)))
      (by rw [pow_add]; exact mul_dvd_mul h h)
  rw [hq,coeff_add,X_pow_dvd_iff.mp hs _ ht,add_zero,coeff_add,coeff_C_mul,
    coeff_sub,coeff_one,if_neg hd.ne',zero_add,sub_zero]

variable (a : Stab I e n)

theorem columnTest (hw : 4 ≤ w) (h : X^(w-2) ∣ unit a.val-1) :
    Invisible a J (J+w) ↔
      ∀ d, 0 < d → Seen J w d → (unit a.val).coeff d = 0 := by
  constructor
  · rintro ha d hd ⟨i,hi,ht,hc,hk⟩
    have z := (columns a).mp ha i hi (by omega) (i+d) ht hk
    rw [f,mul_pow,coeff_X_pow_mul',if_pos (by omega), Nat.add_sub_cancel_left,
      coeff_X_pow, if_neg (by omega),linear hw h i hd (by omega)] at z
    exact (mul_eq_zero.mp z).resolve_left (fun he => hc ((ZMod.natCast_eq_zero_iff _ _).mp he))
  · intro ht
    apply (compressed a).mpr
    intro i hi _ _ hc j hj hk
    rw [f,mul_pow,coeff_X_pow_mul',coeff_X_pow]
    rcases lt_trichotomy j i with hl|rfl|hg
    · rw [if_neg hl.not_ge,if_neg hl.ne]
    · rw [if_pos le_rfl, Nat.sub_self, if_pos rfl,(Shift8.coeffPow (constant a.val) _).1]
    · have e : Seen J w (j-i) := ⟨i,hi,by omega,hc,by omega⟩
      rw [if_pos hg.le, if_neg hg.ne', linear hw h i (by omega) (by omega),
          ht _ (by omega) e,mul_zero]

theorem trits (hi : (I:K) ≠ 0) (hw : 4≤w) :
    Invisible a J (J+w) ↔ ∀ d, 0<d → Seen J w d → ((unit a.val)^I).coeff d = 0 := by
  constructor
  · intro ha d hd hs
    have h := (bounds (J:=J) (w:=w) a).2 ha
    have ht : d < w := by obtain ⟨i,hi,hj,_⟩ := hs; omega
    rw [linear hw h I hd ht, (columnTest a hw h).mp ha d hd hs,mul_zero]
  · intro hv
    have h : X^(w-2) ∣ unit a.val-1 := by
      apply Stabilizer10.reflect hi (constant _) (show (1:P).coeff 0 = 1 by simp)
      rw [one_pow]
      apply X_pow_dvd_iff.mpr
      intro d hd
      rw [coeff_sub,sub_eq_zero]
      by_cases h : d=0
      · rw [h,(Shift8.coeffPow (constant _) _).1]; simp
      · rw [hv d (by omega) (early J (by omega)), coeff_one, if_neg h]
    apply (columnTest a hw h).mpr
    intro d hd hs
    have ht : d<w := by obtain ⟨i,hi,hj,_⟩ := hs; omega
    have e := hv d hd hs
    rw [linear hw h I hd ht] at e
    exact (mul_eq_zero.mp e).resolve_left hi

theorem coordinateTest (hi : (I:K) ≠ 0) (he : e ≤ n+1) (hw : 4≤w) (hn : w ≤ n+1) :
    Invisible a J (J+w) ↔ ∀ i : Slots I e n, Seen J w (i.val.val+1) → coordinates hi he a i = 0 := by
  rw [trits a hi hw]
  constructor
  · exact fun h i hs => h _ (Nat.succ_pos _) hs
  · intro h d hd hs
    have ht : d<w := by obtain ⟨i,hi,hj,_⟩ := hs; omega
    let i : Fin n := ⟨d-1,by omega⟩
    have eq : i.val+1 = d := Nat.sub_add_cancel hd
    suffices power I a.val i = 0 by unfold power at this; rwa [eq] at this
    by_cases hf : Free I e i
    · exact h ⟨i,hf⟩ (by change Seen J w (i.val+1); rwa [eq])
    · exact (criterion he _).mp a.property i hf

abbrev Hidden (I e n J w : ℕ) := {i : Slots I e n // ¬Seen J w (i.val.val+1)}
abbrev Kernel (I e n J w : ℕ) := {a : Stab I e n // Invisible a J (J+w)}

def padHidden (z : Hidden I e n J w → K) (i : Slots I e n) :=
  if h : ¬Seen J w (i.val.val+1) then z ⟨i,h⟩ else 0

def encoding (hi : (I:K) ≠ 0) (he : e ≤ n+1) (hw : 4≤w) (hn : w ≤ n+1) (J : ℕ) :
    Kernel I e n J w ≃ (Hidden I e n J w → K) where
  toFun b i := coordinates hi he b.val i.val
  invFun z := ⟨(coordinates hi he).symm (padHidden z), (coordinateTest _ hi he hw hn).mpr (by
    intro i hs
    rw [Equiv.apply_symm_apply,padHidden,dif_neg (not_not.mpr hs)])⟩
  left_inv b := by
    apply Subtype.ext
    apply (coordinates hi he).injective
    change coordinates hi he ((coordinates hi he).symm
      (padHidden (fun i : Hidden I e n J w => coordinates hi he b.val i.val))) = _
    rw [Equiv.apply_symm_apply]
    funext i
    unfold padHidden
    split
    · rfl
    next h => exact ((coordinateTest _ hi he hw hn).mp b.property i (not_not.mp h)).symm
  right_inv z := by
    funext i
    change coordinates hi he ((coordinates hi he).symm (padHidden z)) i.val = z i
    rw [Equiv.apply_symm_apply,padHidden,dif_pos i.property]

theorem count (hi : (I:K) ≠ 0) (he : e ≤ n+1) (hw : 4≤w) (hn : w ≤ n+1) (J : ℕ) :
    Fintype.card (Kernel I e n J w) = 3 ^ Fintype.card (Hidden I e n J w) := by
  rw [Fintype.card_congr (encoding hi he hw hn J), Fintype.card_fun, ZMod.card]

end Count13

#print axioms Count13.early
#print axioms Count13.residue
#print axioms Count13.expand
#print axioms Count13.linear
#print axioms Count13.columnTest
#print axioms Count13.trits
#print axioms Count13.coordinateTest
#print axioms Count13.encoding
#print axioms Count13.count
