import WittCarryAtlas.Binomial.Recovery18
import WittCarryAtlas.Ternary.FourBranches

/-! # Reading a unit edge from a genuine ternary parent -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Parent18
open Witt Ternary Recovery18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b s : 𝔽} {k i m n j : ℕ} {f : 𝒫}

/-- Sparse below n, with just one possible coefficient at m. -/
def Gap (f : 𝒫) (m n : ℕ) := ∀ i < n, i ≠ m → f.coeff i = 0

private theorem tail (h : Gap f m n) : Van (f-C (f.coeff m)*X^m) n := by
  apply Van.of_eq
  intro i hi
  rw [coeff_C_mul_X_pow]
  split
  · subst i; rfl
  · exact h i hi (by assumption)

/-- On the first interval after the square's leading monomial only the
two cross terms contribute. This includes coefficients in the gap. -/
theorem square_gap (h : Gap f m n) (hm : m < j) (hj : m+j < 2*n) :
    (f^2).coeff (m+j) = -(f.coeff m * f.coeff j) := by
  let a := C (f.coeff m)*X^m
  have hz := le_order_iff.mp ((tail h).pow 2) (m+j) hj
  change ((f-a)^2).coeff (m+j) = 0 at hz
  have ht : (a^2).coeff (m+j) = 0 := by
    unfold a
    rw [mul_pow, ← map_pow, ← pow_mul, coeff_C_mul_X_pow, if_neg (by omega)]
  have he : (a*f).coeff (m+j) = f.coeff m * f.coeff j := by
    unfold a
    rw [mul_assoc, coeff_C_mul, Nat.add_comm, coeff_X_pow_mul]
  rw [show (f-a)^2 = f^2-(a*f+a*f)+a^2 by ring, coeff_add, ht, add_zero,
    coeff_sub, coeff_add, he, sub_eq_zero] at hz
  exact hz.trans ((show ∀ t : 𝔽, t+t = -t by decide) _)

def G (w : List 𝔽) (b : 𝔽) (k : ℕ) :=
  orientG (A (w++[b])) (B (w++[b])) (108*k)
def E (w : List 𝔽) (b : 𝔽) (k : ℕ) :=
  orientE (A (w++[b])) (B (w++[b])) (108*k)

structure Parent (w : List 𝔽) (k : ℕ) : Prop where
  safe : Safe w
  ending : unitEnd w
  first : depth w = 36*k
  second : secondDepth w = 54*k

theorem Parent.cube (hp : Parent w k) (hb : b ≠ 0) :
    Van (B (w++[b]) - A w^3) (144*k) := by
  have hd := hp.first
  have he := hp.second
  have h := hp.ending.scales.1
  exact hp.safe.unit_cube hp.ending hb (by omega) (by omega) (by omega)

private theorem Parent.pos (hp : Parent w k) : 0 < k := by
  have := depth_pos w
  have := hp.first
  omega

private theorem Parent.low (hp : Parent w k) :
    First (A w) (36*k) ((A w).coeff (36*k)) := by
  simpa only [hp.first] using depth_first w

/-- The same trigger is recovered on either unit edge. -/
theorem Parent.trigger (hp : Parent w k) (hb : b ≠ 0) :
    First (B (w++[b])) (108*k) ((A w).coeff (36*k)) := by
  have ha := hp.low.pow 3
  rw [show 3*(36*k) = 108*k by omega, (show ∀ a : 𝔽, a^3=a by decide) _] at ha
  exact ha.congr (hp.cube hb) (by have := hp.pos; omega)

theorem Parent.read (hp : Parent w k) (hb : b ≠ 0) (hi : i < 108*k) :
    (G w b k).coeff i =
      (A w).coeff (36*k) * ((B w).coeff i - b * (A w^2).coeff i) := by
  have ht := hp.trigger hb
  have ha : A (w++[b]) = B w - C b*A w^2 := U_append_sign w (sq_eq_one_iff.mp (unit_sq hb))
  rw [G, orientG, coeff_C_mul, ht.2.1, coeff_add, le_order_iff.mp ht.1 i hi,
    add_zero, ha, coeff_sub, coeff_C_mul]

/-- One extra parent reading suffices even without a sparsity hypothesis. -/
theorem Parent.digit (hp : Parent w k) (hb : b ≠ 0) :
    b = (B w).coeff (72*k) - (A w).coeff (36*k)*(G w b k).coeff (72*k) := by
  have hk := hp.pos
  have hs := unit_sq hp.low.2.2
  have ht := hp.low.order.coeff_sq
  rw [show 2*(36*k) = 72*k by omega, hs] at ht
  rw [hp.read hb (by omega), ht, mul_one, ← mul_assoc, ← sq, hs, one_mul, sub_sub_cancel]

/-- The oriented discrepancy recovers the cubed parent minus the oriented square. -/
theorem Parent.discrepancy (hp : Parent w k) (hb : b ≠ 0) :
    Van (E w b k - (C ((A w).coeff (36*k)) * A w^3 - G w b k ^ 2)) (144*k) := by
  have ht := hp.trigger hb
  have hu : Van (A (w++[b])) (54*k) := by
    have hy := (second_first w).1
    rw [hp.second] at hy
    rw [show A (w++[b]) = B w - C b*A w^2 from U_append_sign w (sq_eq_one_iff.mp (unit_sq hb))]
    exact hy.sub (((hp.low.1.pow 2).left _).cut (by omega))
  let t := C ((A w).coeff (36*k))
  have hs : t^2 = 1 := by rw [show t = C ((A w).coeff (36*k)) by rfl, ← map_pow,
    unit_sq hp.low.2.2, map_one]
  have ha : Van (G w b k - t*A (w++[b])) (108*k) := by
    rw [G, orientG, ht.2.1, mul_add, add_sub_cancel_left]
    exact ht.1.left _
  have hg : Van (G w b k) (54*k) := by
    rw [G, orientG]
    exact (hu.add (ht.1.cut (by omega))).left _
  have h2 := (ha.squares hg (hu.left t)).cut (m := 144*k) (by omega)
  rw [mul_pow, hs, one_mul] at h2
  rw [E, orientE, ht.2.1]
  convert ((hp.cube hb).left t).add h2 using 1
  dsimp [t]
  ring

/-- The two tests at j=42k and j=44k read signed parent coefficients.
The formula applies at all intermediate indices as well. -/
theorem Parent.extract (hp : Parent w k) (hb : b ≠ 0)
    (hg : Gap (G w b k) (54*k) (72*k)) (hl : 36*k < j) (hr : j < 48*k) :
    (A w).coeff (36*k) * (A w).coeff j =
      (E w b k).coeff (3*j) - (G w b k).coeff (54*k) * (G w b k).coeff (3*j-54*k) := by
  have hh := (hp.discrepancy hb).eq (3*j) (by omega)
  have hq := square_gap hg (j := 3*j-54*k) (by omega) (by omega)
  rw [show 54*k+(3*j-54*k)=3*j by omega] at hq
  rw [hh, coeff_sub, coeff_C_mul, ← expand_cube, coeff_expand_mul' (by decide : 0 < 3),
    hq, sub_neg_eq_add, add_sub_cancel_right]

theorem Parent.parent_gap (hp : Parent w k) (hb : b ≠ 0)
    (hg : Gap (G w b k) (54*k) (72*k)) (he : Van (E w b k) (126*k)) :
    Gap (A w) (36*k) (42*k) := by
  intro i hi hn
  rcases lt_or_gt_of_ne hn with h | h
  · exact le_order_iff.mp hp.low.1 i h
  have ht := hp.extract hb hg h (by omega)
  rw [le_order_iff.mp he _ (by omega), hg (3*i-54*k) (by omega) (by omega),
    mul_zero, sub_zero, mul_eq_zero, or_iff_right hp.low.2.2] at ht
  exact ht

/-- These combinations of child coordinates are free of the last digit.
Specialize to j=42k or 44k to obtain the two sibling tests. -/
theorem Parent.sibling (hp : Parent w k) (hb : b ≠ 0)
    (hg : Gap (G w b k) (54*k) (72*k)) (he : Van (E w b k) (126*k))
    (hl : 36*k < j) (hr : j < 48*k) :
    (G w b k).coeff (36*k+j) + (G w b k).coeff (72*k) *
      ((E w b k).coeff (3*j) - (G w b k).coeff (54*k) * (G w b k).coeff (3*j-54*k)) =
    (A w).coeff (36*k) * (B w).coeff (36*k+j) + (B w).coeff (72*k)*(A w).coeff j := by
  have hk := hp.pos
  have hs := unit_sq hp.low.2.2
  have ht := hp.low.order.coeff_sq
  rw [show 2*(36*k)=72*k by omega, hs] at ht
  rw [← hp.extract hb hg hl hr, hp.read hb (by omega), hp.read hb (by omega),
    square_gap (hp.parent_gap hb hg he) hl (by omega), ht, mul_one,
    ← mul_assoc, mul_right_comm _ _ ((A w).coeff (36*k)), ← sq, hs]
  linear_combination (b * (A w).coeff j) * hs

/-- Read the incoming digit from the parent and child after the same
invertible change of parameter. Even if the two readings move, their
difference is the first term of the signed parent square. -/
theorem intrinsic (hb : b ≠ 0) (hf : HasOrder f 1) :
    b = ((B w).comp f).coeff (2*depth w) - ((A (w++[b])).comp f).coeff (2*depth w) := by
  have ha : A (w++[b]) = B w - C b*A w^2 := U_append_sign w (sq_eq_one_iff.mp (unit_sq hb))
  have hs := ((depth_first w).pow 2).scale hb
  rw [unit_sq (depth_first w).2.2, mul_one] at hs
  rw [← coeff_sub, ← sub_comp, ha, sub_sub_cancel,
    leading (hasOrder_iff.mp hs.order).1 hf (by omega), hs.2.1]

end WittCarryAtlas.Binomial.Parent18
