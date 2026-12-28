import Mathlib.Algebra.Polynomial.Inductions
import Mathlib.Algebra.Polynomial.Div
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.Ring
import Witness

namespace Packing
noncomputable section
open Polynomial Witness
local notation "K" => ZMod 3
local notation "red" => Nat.castRingHom K
set_option maxRecDepth 8000
set_option maxHeartbeats 1600000

theorem digit (d : ℕ) (p : ℕ[X]) (h : p.eval 1 < B) :
    p.eval B / B^d % B = p.coeff d := by
  have hp : 0 < B := by decide
  induction d generalizing p with
  | zero =>
    have decomp (x : ℕ) : p.eval x = x * p.divX.eval x + p.coeff 0 := by
      simpa [mul_comm] using (congrArg (eval x) (divX_mul_X_add p)).symm
    rw [decomp 1, one_mul] at h
    rw [decomp B, pow_zero, Nat.div_one, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
  | succ d ih =>
    have decomp (x : ℕ) : p.eval x = p.coeff 0 + x * p.divX.eval x := by
      simpa [add_comm,mul_comm] using (congrArg (eval x) (divX_mul_X_add p)).symm
    rw [decomp 1, one_mul] at h
    rw [decomp B,pow_succ',← Nat.div_div_eq_div_mul,Nat.add_mul_div_left _ _ hp,
      Nat.div_eq_of_lt (show p.coeff 0 < B by omega), zero_add, ih p.divX (by omega), coeff_divX]

def unit (u : List ℕ) (step : ℕ) : ℕ[X] :=
  u.foldr (fun c p => C c + X^step * p) 0

def encoded (u : List ℕ) (i : ℕ) : ℕ[X] :=
  unit u 1 ^ (i%3) * unit u 3 ^ (i/3%3) *
    unit u 9 ^ (i/9%3) * (C (u.headD 0)) ^ (i/27)

def row (lo : ℕ) (u : List ℕ) (p : Jet) : ℕ[X] :=
  (p.map fun (i,c) => C c * X^(i-lo) * encoded u i).sum

def mass (u : List ℕ) (p : Jet) : ℕ :=
  (p.map fun (i,c) => c * (u.sum^(i%3) * u.sum^(i/3%3) *
    u.sum^(i/9%3) * (u.headD 0)^(i/27))).sum

theorem evalUnitB (u : List ℕ) (s : ℕ) : (unit u s).eval B = evalUnit u s := by
  induction u with
  | nil => simp [unit,evalUnit]
  | cons a l ih => simp [unit,evalUnit] at ih ⊢; simp [ih]

theorem evalUnitOne (u : List ℕ) (s : ℕ) : (unit u s).eval 1 = u.sum := by
  induction u with
  | nil => simp [unit]
  | cons a l ih => simp [unit] at ih ⊢; simp [ih]

theorem evalRow (lo : ℕ) (u : List ℕ) (p : Jet) :
    (row lo u p).eval B = pack lo u p ∧ (row lo u p).eval 1 = mass u p := by
  induction p with
  | nil => simp [row,pack,mass]
  | cons a l ih =>
    rcases a with ⟨i,c⟩
    simp only [row,pack,mass,List.map_cons,List.sum_cons,eval_add] at ih ⊢
    rw [ih.1,ih.2]; simp [encoded,evalUnitB,evalUnitOne,unitPow]

def U (u : List ℕ) (s : ℕ) : K[X] := (unit u s).map red

theorem Ucons (a : ℕ) (l : List ℕ) (s : ℕ) :
    U (a::l) s = C (a : K) + X^s * U l s := by simp [U,unit]

theorem cube (u : List ℕ) (s : ℕ) : U u s ^ 3 = U u (s*3) := by
  induction u with
  | nil => simp [U,unit]
  | cons a l ih =>
    rw [Ucons,add_pow_char,mul_pow,←map_pow,ZMod.pow_card,←pow_mul,ih,Ucons]

theorem correctPower (u : List ℕ) (i : ℕ) :
    X^20 ∣ (encoded u i).map red - U u 1 ^ i := by
  have h : X^20 ∣ (C (u.headD 0 : ℕ) : K[X]) - U u 27 := by
    cases u with
    | nil => simp [U,unit]
    | cons a l =>
      rw [Ucons]
      simp only [List.headD_cons,sub_add_cancel_left]
      apply dvd_neg.mpr
      exact dvd_mul_of_dvd_left (pow_dvd_pow _ (by decide : 20 ≤ 27)) _
  have hc : U u 3 = U u 1 ^ 3 := (cube u 1).symm
  have hn : U u 9 = U u 1 ^ 9 := by rw [show 9=3*3 by decide,← cube,hc,←pow_mul]
  have hz : U u 27 = U u 1 ^ 27 := by rw [show 27=9*3 by decide,← cube,hn,←pow_mul]
  rw [hz] at h
  have eq : U u 1 ^ i = U u 1 ^ (i%3) * U u 3 ^ (i/3%3) *
      U u 9 ^ (i/9%3) * (U u 1 ^ 27) ^ (i/27) := by
    rw [hc,hn,←pow_mul,←pow_mul,←pow_mul,←pow_add,←pow_add,←pow_add]
    congr 1; omega
  rw [eq]
  simp only [encoded,Polynomial.map_mul,Polynomial.map_pow,Polynomial.map_C]
  unfold U
  rw [← mul_sub]
  exact dvd_mul_of_dvd_right (dvd_trans h (sub_dvd_pow_sub_pow _ _ _)) _

-- Ordinary substitution in the retained frame, with X^lo removed.
def subst (lo : ℕ) (u : List ℕ) (p : Jet) : K[X] :=
  (p.map fun (i,c) => C (c : K) * X^(i-lo) * U u 1 ^ i).sum

theorem correctRow (lo : ℕ) (u : List ℕ) (p : Jet) :
    X^20 ∣ (row lo u p).map red - subst lo u p := by
  induction p with
  | nil => simp [row,subst]
  | cons a l ih =>
    rcases a with ⟨i,c⟩
    simp only [row,subst,List.map_cons,List.sum_cons,Polynomial.map_add] at ih ⊢
    rw [add_sub_add_comm,Polynomial.map_mul,Polynomial.map_mul,Polynomial.map_C,
      Polynomial.map_pow,Polynomial.map_X]
    apply dvd_add _ ih
    exact dvd_mul_of_dvd_right (correctPower u i) (C (c : K) * X^(i-lo)) |>.trans
      (by rw [mul_sub]; exact dvd_refl _)

theorem shift (lo : ℕ) (u : List ℕ) (p : Jet) (h : ∀ a ∈ p, lo ≤ a.1) :
    X^lo * subst lo u p =
    (p.map fun (i,c) => C (c : K) * (X * U u 1)^i).sum := by
  induction p with
  | nil => simp [subst]
  | cons a l ih =>
    rcases a with ⟨i,c⟩
    obtain ⟨hi,hl⟩ := List.forall_mem_cons.mp h
    change lo ≤ i at hi
    simp only [subst,List.map_cons,List.sum_cons,mul_add] at ih ⊢
    rw [ih hl,mul_pow,←mul_assoc,mul_left_comm (X^lo),← pow_add,Nat.add_sub_of_le hi,mul_assoc]

def read (lo len m : ℕ) (P : K[X]) : Jet :=
  (List.range len).filterMap fun d =>
    let a := (P.coeff d).val
    if a == 0 || (lo+d)%m == 0 then none else some (lo+d,a)

theorem filterCongr {f g : ℕ → Option (ℕ × ℕ)} {l : List ℕ}
    (h : ∀ d ∈ l, f d = g d) : l.filterMap f = l.filterMap g := by
  induction l with
  | nil => rfl
  | cons d l ih =>
    obtain ⟨a,b⟩ := List.forall_mem_cons.mp h
    rw [List.filterMap_cons,List.filterMap_cons,a,ih b]

theorem decode (lo len m : ℕ) (hlen : len ≤ 20) (p : ℕ[X]) (P : K[X])
    (h : p.eval 1 < B) (hp : X^20 ∣ p.map red - P) :
    terms lo len m (p.eval B) = read lo len m P := by
  unfold terms read
  apply filterCongr
  intro d hd
  have he := X_pow_dvd_iff.mp hp d (lt_of_lt_of_le (List.mem_range.mp hd) hlen)
  rw [coeff_sub,sub_eq_zero,coeff_map] at he
  have hv : (P.coeff d).val = p.coeff d % 3 := by
    rw [← he]; exact ZMod.val_natCast _ _
  simp only [digit d p h,hv]

theorem combine (lo lo' len m c : ℕ) (u : List ℕ) (p q : Jet)
    (hlen : len ≤ 20) (h : mass u p + c * mass [1] q < B) :
    terms lo len m (pack lo u p + c * pack lo' [1] q) =
      read lo len m (subst lo u p + C (c : K) * subst lo' [1] q) := by
  let A := row lo u p + C c * row lo' [1] q
  have hB : A.eval B = pack lo u p + c * pack lo' [1] q := by
    unfold A
    rw [eval_add,eval_mul,eval_C,(evalRow lo u p).1,(evalRow lo' [1] q).1]
  have h1 : A.eval 1 < B := by
    unfold A
    rw [eval_add,eval_mul,eval_C,(evalRow lo u p).2,(evalRow lo' [1] q).2]
    exact h
  rw [←hB]
  apply decode lo len m hlen A _ h1
  unfold A
  rw [Polynomial.map_add,Polynomial.map_mul,Polynomial.map_C,add_sub_add_comm]
  apply dvd_add (correctRow lo u p)
  have h2 := dvd_mul_of_dvd_right (correctRow lo' [1] q) (C (c : K))
  rw [mul_sub] at h2
  exact h2

def absolute (lo len m : ℕ) (P : K[X]) : Jet :=
  (List.range len).filterMap fun d =>
    let a := (P.coeff (d+lo)).val
    if a == 0 || (lo+d)%m == 0 then none else some (lo+d,a)

theorem absolute_shift (lo len m : ℕ) (P : K[X]) :
    absolute lo len m (X^lo * P) = read lo len m P := by
  simp only [absolute,read,coeff_X_pow_mul]

def poly (p : Jet) (t : K[X]) : K[X] :=
  (p.map fun (i,c) => C (c : K) * t^i).sum

def starts (lo : ℕ) (p : Jet) : Bool := p.all fun a => lo ≤ a.1

theorem unshift (lo : ℕ) (u : List ℕ) (p : Jet) (h : starts lo p = true) :
    X^lo * subst lo u p = poly p (X * U u 1) := by
  apply shift
  simpa [starts] using h

theorem identityShift (lo : ℕ) (p : Jet) (h : starts lo p = true) :
    X^lo * subst lo [1] p = poly p X := by
  rw [unshift _ _ _ h]
  simp [U,unit]

def diff (lo len m : ℕ) (u : List ℕ) (p q : Jet) :=
  absolute lo len m (poly (proj m p) (X * U u 1) + C (2 : K) * poly (proj m q) X)

def res (lo len k c : ℕ) (e h : Jet) :=
  absolute lo len 3 (poly (proj 3 h) X + C (c : K) * (X^k * poly (proj 3 e) X))

theorem interpretDiff (lo len m : ℕ) (u : List ℕ) (p q : Jet)
    (hl : len ≤ 20) (h : mass u (proj m p) + 2 * mass [1] (proj m q) < B ∧
      starts lo (proj m p) = true ∧ starts lo (proj m q) = true) :
    diff lo len m u p q = defect lo len m u p q := by
  unfold diff defect
  rw [← unshift _ _ _ h.2.1,← identityShift _ _ h.2.2,mul_left_comm (C _),
    ←mul_add,absolute_shift]
  simpa only [Nat.cast_ofNat] using (combine lo lo len m 2 u (proj m p) (proj m q) hl h.1).symm

theorem interpretRes (lo len k c : ℕ) (e h : Jet)
    (hl : len ≤ 20) (hb : mass [1] (proj 3 h) + c * mass [1] (proj 3 e) < B ∧
      starts lo (proj 3 h) = true ∧ starts (lo-k) (proj 3 e) = true ∧ k ≤ lo) :
    res lo len k c e h = residual lo len k c e h := by
  unfold res residual
  rw [←identityShift _ _ hb.2.1,←identityShift _ _ hb.2.2.1,
    ←mul_assoc (X^k),←pow_add,Nat.add_sub_of_le hb.2.2.2,
    mul_left_comm (C _),←mul_add,absolute_shift]
  exact (combine lo (lo-k) len 3 c [1] (proj 3 h) (proj 3 e) hl hb.1).symm

theorem fiveOrbitPolynomial :
    diff 126 18 3 f h5 v5 = [] ∧
    diff 126 18 9 f h5 v5 = [(141,2)] ∧
    diff 126 18 9 f' h5 v5 = [] ∧
    (diff 126 18 27 f' h5 v5).head? = some (126,1) := by
  repeat (rw [interpretDiff]; rotate_left; decide +kernel; decide +kernel)
  exact fiveOrbit

theorem fiveJointPolynomial :
    diff 46 8 3 f' e5 u5 = [(50,2),(52,2)] ∧
    diff 46 8 3 g e5 u5 = [] ∧
    diff 126 18 3 g h5 v5 = [(140,1),(142,1)] ∧
    res 136 8 90 2 e5 h5 = [(140,1),(142,2),(143,2)] ∧
    res 136 8 90 2 u5 v5 = [(142,2),(143,1)] := by
  repeat (rw [interpretDiff]; rotate_left; decide +kernel; decide +kernel)
  repeat (rw [interpretRes]; rotate_left; decide +kernel; decide +kernel)
  exact fiveJoint

theorem sevenOrbitPolynomial :
    neg.head? = some 2 ∧
    diff 142 20 3 neg e7 u7 = [] ∧
    diff 412 20 3 neg h7 v7 = [] := by
  repeat (rw [interpretDiff]; rotate_left; decide +kernel; decide +kernel)
  exact sevenOrbit

theorem sevenDifferencePolynomial :
    [h7.head?,v7.head?] = [some (396,1),some (378,1)] ∧
    res 412 20 270 1 e7 h7 = [(431,1)] ∧
    res 412 20 270 1 u7 v7 = [(431,2)] := by
  repeat (rw [interpretRes]; rotate_left; decide +kernel; decide +kernel)
  exact sevenDifference

#print axioms digit
#print axioms evalRow
#print axioms cube
#print axioms correctPower
#print axioms correctRow
#print axioms shift
#print axioms decode
#print axioms combine
#print axioms interpretDiff
#print axioms interpretRes
#print axioms fiveOrbitPolynomial
#print axioms fiveJointPolynomial
#print axioms sevenOrbitPolynomial
#print axioms sevenDifferencePolynomial
end
end Packing
