import WittCarryAtlas.Ternary.OpposedTransfer

/-! # Lower bounds and signed first terms for field polynomials -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)


def Van (x : 𝒫) (n : ℕ) := (n : ℕ∞) ≤ x.trailingDegree
def First (x : 𝒫) (n : ℕ) (a : 𝔽) := Van x n ∧ x.coeff n = a ∧ a ≠ 0

variable {x y z : 𝒫} {n m k : ℕ} {a b : 𝔽}

theorem Van.cut (h : Van x n) (he : m ≤ n) : Van x m :=
  (ENat.coe_le_coe.mpr he).trans h
theorem Van.zero (n : ℕ) : Van 0 n := by simp [Van]
theorem Van.add (h : Van x n) (g : Van y n) : Van (x+y) n := order_add_ge h g
theorem Van.sub (h : Van x n) (g : Van y n) : Van (x-y) n := order_sub_ge h g
theorem Van.mul (h : Van x n) (g : Van y m) : Van (x*y) (n+m) := order_mul_ge h g
theorem Van.pow (h : Van x n) (k : ℕ) : Van (x^k) (k*n) := order_pow_ge h k
theorem Van.left (h : Van x n) (y : 𝒫) : Van (y*x) n := by
  simpa using (show Van y 0 from by simp [Van]).mul h
theorem Van.right (h : Van x n) (y : 𝒫) : Van (x*y) n := by
  rw [mul_comm]; exact h.left _
theorem Van.eq (h : Van (x-y) n) (i : ℕ) (hi : i < n) : x.coeff i = y.coeff i :=
  sub_eq_zero.mp (by rw [← coeff_sub]; exact le_order_iff.mp h i hi)
theorem Van.of_eq (h : ∀ i < n, x.coeff i = y.coeff i) : Van (x-y) n :=
  le_order_iff.mpr fun i hi => by rw [coeff_sub, h i hi, sub_self]
theorem Van.trans (h : Van (x-y) n) (g : Van (y-z) n) : Van (x-z) n := by
  simpa using h.add g
theorem Van.cube (h : Van (x-y) n) : Van (x^3-y^3) (3*n) := by
  rw [← sub_pow_char]; exact h.pow _
theorem Van.frob (h : Van (x-y) n) (k : ℕ) : Van (x^(3^k)-y^(3^k)) (3^k*n) := by
  rw [← sub_pow_char_pow]; exact h.pow _
theorem Van.squares (h : Van (x-y) n) (hx : Van x m) (hy : Van y m) :
    Van (x^2-y^2) (n+m) := by
  rw [show x^2-y^2 = (x-y)*(x+y) by ring]; exact h.mul (hx.add hy)

theorem First.order (h : First x n a) : HasOrder x n :=
  hasOrder_iff.mpr ⟨le_order_iff.mp h.1, h.2.1.trans_ne h.2.2⟩
theorem First.mul (h : First x n a) (g : First y m b) : First (x*y) (n+m) (a*b) :=
  ⟨h.1.mul g.1, by rw [coeff_mul_of_order_ge h.1 g.1,h.2.1,g.2.1], mul_ne_zero h.2.2 g.2.2⟩
theorem First.pow (h : First x n a) (k : ℕ) : First (x^k) (k*n) (a^k) := by
  induction k with
  | zero => simp [First, Van]
  | succ k ih => rw [pow_succ, pow_succ a, Nat.succ_mul]; exact ih.mul h
theorem First.scale (h : First x n a) (hb : b ≠ 0) : First (C b*x) n (b*a) :=
  ⟨h.1.left _, by rw [coeff_C_mul, h.2.1],mul_ne_zero hb h.2.2⟩
theorem First.congr (h : First x n a) (he : Van (y-x) m) (hm : n < m) :
    First y n a := by
  refine ⟨?_, (he.eq n hm).trans h.2.1, h.2.2⟩
  simpa using (he.cut hm.le).add h.1

theorem van_A (w : List 𝔽) : Van (A w) (W w) := (run_law w).1

theorem van_zero_append (w : List 𝔽) (hk : 2*k ≤ 3*W w) :
    Van (A (w ++ [0]) - A w) k :=
  Van.of_eq fun i hi => A_trailing_zero w (N := i) (by omega) i le_rfl

theorem cube_const (a : 𝔽) : (C a : 𝒫)^3 = C a := by
  rw [← map_pow, (show ∀ x : 𝔽, x^3 = x by decide) a]

theorem pow_const (a : 𝔽) (n : ℕ) : (C a : 𝒫)^(3^n) = C a := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, pow_mul, ih, cube_const]

theorem unit_sq (h : a ≠ 0) : a^2 = 1 :=
  (show ∀ x : 𝔽, x ≠ 0 → x^2 = 1 by decide) a h

theorem Through.weaken {f : ℚ[X]} (h : Through n f x) (hm : m ≤ n) : Through m f x :=
  fun i hi => h i (hi.trans hm)

theorem Through.start (w : List 𝔽) (n : ℕ) : Through n (wordGhost w 0) (A w) := by
  have h := (through_int (zeroLift (A w)) n).transfer (wordGhost_zero w n)
  rwa [reduce_zeroLift] at h

theorem Through.unique {f : ℚ[X]} (h : Through n f x) (g : Through n f y) :
    Van (x-y) (n+1) := by
  apply Van.of_eq
  intro i hi
  obtain ⟨z,hz,hx⟩ := h i (by omega)
  obtain ⟨t,ht,hy⟩ := g i (by omega)
  have he := (negligible 3).sub_mem ht hz
  rw [sub_sub_sub_cancel_left, ← Int.cast_sub, negligible_int, Int.cast_sub, sub_eq_zero] at he
  exact hx.symm.trans (he.trans hy)

end WittCarryAtlas.Ternary
