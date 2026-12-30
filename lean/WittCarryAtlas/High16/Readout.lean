import WittCarryAtlas.High16.Transfer
import WittCarryAtlas.Transport.Expansion

/-! Sending the Witt response polynomials to the Cauchy series of Chapter 16. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Witt Ternary Transport Descent16

def series (f : P) : Series := fun n => f.coeff n

theorem series_add (f g : P) : series (f+g) = plus (series f) (series g) :=
  _root_.funext fun i => coeff_add f g i

theorem series_sub (f g : P) : series (f-g) = sub (series f) (series g) :=
  _root_.funext fun i => coeff_sub f g i

theorem series_scale (b : ZMod 3) (f : P) : series (C b * f) = scale b (series f) :=
  _root_.funext fun i => coeff_C_mul (a:=b) (n:=i) f

theorem series_mul (f g : P) : series (f*g) = mul (series f) (series g) := by
  have aux (n k : ℕ) : ∑ i ∈ Finset.range (k+1), f.coeff i * g.coeff (n-i) =
      (partialSum (series f) (series g) n k : ZMod 3) := by
    induction k with
    | zero => simp [partialSum,series]; rfl
    | succ k ih =>
      rw [Finset.sum_range_succ, ih]
      rfl
  funext n
  change (f*g).coeff n = _
  rw [coeff_mul,Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => f.coeff i * g.coeff j]
  exact aux n n

theorem series_sq (f : P) : series (f^2) = Descent16.sq (series f) := by
  rw [pow_two,series_mul]
  rfl

theorem series_cube (f : P) : series (f^3) = cube (series f) := by
  rw [pow_succ,series_mul,series_sq]
  rfl

theorem approx_of_van {f g : P} {d : ℕ} (h : Van (d+1) (f-g)) :
    Approx (series f) (series g) d := by
  intro i hi
  have eq := le_order_iff.mp h i (by omega)
  rw [coeff_sub,sub_eq_zero] at eq
  exact eq

theorem read_stem {w : List (ZMod 3)} {r : ℕ} (hp : 0 < r)
    (ha : HasOrder (A w) r) (hf : HasOrder (B w) (2*r)) :
    Stem (series (A w)) (series (B w)) r :=
  by
    have a := hasOrder_iff.mp ha
    have f := hasOrder_iff.mp hf
    exact ⟨hp,a,f⟩

theorem read_sign (w : List (ZMod 3)) {b : ZMod 3} (hb : IsSign b) :
    series (A (w++[b])) = sub (series (B w)) (scale b (Descent16.sq (series (A w)))) := by
  rw [A,U_append_sign w hb,series_sub,series_scale,series_sq]

end WittCarryAtlas.High16
