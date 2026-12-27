import WittCarryAtlas.Algebra.OrderBounds
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Field.ZMod

/-! # Coefficients protected by sparse support under a local change of parameter -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Recovery18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {f g e A B : 𝒫} {j i : ℕ}

private theorem off_grid (f : 𝒫) {r : ℕ} (hi : 3^r ∣ i) (hj : ¬3^r ∣ j) :
    (f^i).coeff j = 0 := by
  obtain ⟨m, rfl⟩ := hi
  rw [Nat.mul_comm, pow_mul, ← map_iterateFrobenius_expand 3, coeff_map,
    coeff_expand (by exact Nat.pow_pos (by decide : 0 < 3)), if_neg hj, map_zero]

private theorem diagonal (hf : HasOrder f 1) (i : ℕ) :
    (f^i).coeff i = (f.coeff 1)^i := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hp : (i : ℕ∞) ≤ (f^i).trailingDegree := by
      simpa using order_pow_ge (le_of_eq (Eq.symm hf)) i
    rw [pow_succ, coeff_mul_of_order_ge hp (le_of_eq (Eq.symm hf)), ih, pow_succ]

/-- Every nonzero earlier term lies on a Frobenius grid missing the target. -/
def Protected (g : 𝒫) (j : ℕ) : Prop :=
  ∀ i < j, g.coeff i ≠ 0 → ∃ r : ℕ, 3^r ∣ i ∧ ¬3^r ∣ j

theorem Protected.weight (hg : Protected g j) (hf : HasOrder f 1) :
    (g.comp f).coeff j = g.coeff j * (f.coeff 1)^j := by
  rw [comp_eq_sum_left, sum_def, finsetSum_coeff, Finset.sum_eq_single j]
  · rw [coeff_C_mul, diagonal hf]
  · intro i hi hn
    rw [coeff_C_mul]
    rcases lt_or_gt_of_ne hn with h | h
    · obtain ⟨r,hd,hj⟩ := hg i h (mem_support_iff.mp hi)
      rw [off_grid f hd hj, mul_zero]
    · have hp : (i : ℕ∞) ≤ (f^i).trailingDegree := by
        simpa using order_pow_ge (le_of_eq (Eq.symm hf)) i
      rw [le_order_iff.mp hp j h, mul_zero]
  · intro h
    rw [coeff_C_mul, notMem_support_iff.mp h, zero_mul]

theorem Protected.read (hg : Protected g j) (hf : HasOrder f 1) (hj : 2 ∣ j) :
    (g.comp f).coeff j = g.coeff j := by
  obtain ⟨m, rfl⟩ := hj
  rw [hg.weight hf, pow_mul, (show ∀ u : 𝔽, u ≠ 0 → u^2=1 by decide) _ hf.coeff_ne_zero,
    one_pow, mul_one]

theorem leading (hg : ∀ i < j, g.coeff i = 0) (hf : HasOrder f 1) (hj : 2 ∣ j) :
    (g.comp f).coeff j = g.coeff j :=
  Protected.read (fun i hi hn => (hn (hg i hi)).elim) hf hj

/-- On the chosen finite input support, each queried coefficient is protected. -/
def Supported (g : 𝒫) (N : ℕ) (S : Finset ℕ) :=
  ∀ i ≤ N, g.coeff i ≠ 0 → i ∈ S

private theorem read_on {N : ℕ} {S : Finset ℕ} (hg : Supported g N S)
    (hf : HasOrder f 1) (hj : j ≤ N) (he : 2 ∣ j)
    (hs : ∀ i ∈ S, i < j → ∃ r ≤ 4, 3^r ∣ i ∧ ¬3^r ∣ j) :
    (g.comp f).coeff j = g.coeff j := by
  apply Protected.read _ hf he
  intro i hi hn
  obtain ⟨r,_,h⟩ := hs i (hg i (hi.le.trans hj) hn) hi
  exact ⟨r,h⟩

theorem original (hf : HasOrder f 1)
    (hg : Supported g 78 {54,72,78}) (he : Supported e 126 {126}) :
    (g.comp f).coeff 54 = g.coeff 54 ∧ (g.comp f).coeff 72 = g.coeff 72 ∧
    (g.comp f).coeff 78 = g.coeff 78 ∧ (e.comp f).coeff 126 = e.coeff 126 :=
  ⟨read_on hg hf (by decide) (by decide) (by decide),
   read_on hg hf (by decide) (by decide) (by decide),
   read_on hg hf (by decide) (by decide) (by decide),
   read_on he hf (by decide) (by decide) (by decide)⟩

theorem scaled (hf : HasOrder f 1)
    (hg : Supported g 234 {162,216,234}) (he : Supported e 378 {378}) :
    (g.comp f).coeff 162 = g.coeff 162 ∧ (g.comp f).coeff 216 = g.coeff 216 ∧
    (g.comp f).coeff 234 = g.coeff 234 ∧ (e.comp f).coeff 378 = e.coeff 378 :=
  ⟨read_on hg hf (by decide) (by decide) (by decide),
   read_on hg hf (by decide) (by decide) (by decide),
   read_on hg hf (by decide) (by decide) (by decide),
   read_on he hf (by decide) (by decide) (by decide)⟩

/-- Even support and a gap beyond N preserve the entire input window,
including its zero coefficients. -/
theorem Supported.window {N : ℕ} {S : Finset ℕ} (hg : Supported g N S)
    (hf : HasOrder f 1)
    (hs : ∀ i ∈ S, 2 ∣ i ∧ ∃ r ≤ 4, 3^r ∣ i ∧ N < i + 3^r) :
    ∀ j ≤ N, (g.comp f).coeff j = g.coeff j := by
  intro j hj
  have hp : Protected g j := by
    intro i hi hn
    obtain ⟨r,_,hr,ht⟩ := (hs i (hg i (hi.le.trans hj) hn)).2
    refine ⟨r,hr,fun hd => ?_⟩
    have hle := Nat.le_of_dvd (Nat.sub_pos_of_lt hi) (Nat.dvd_sub hd hr)
    omega
  by_cases h : g.coeff j = 0
  · rw [hp.weight hf, h, zero_mul]
  exact hp.read hf (hs j (hg j hj h)).1

/-- The longer support of the scaled population also protects every
intervening zero through the two inclusive cutoffs. -/
theorem extended (hf : HasOrder f 1)
    (hg : Supported g 242 {162,216,234,240,242})
    (he : Supported e 404 {378,396,402,404}) :
    (∀ j ≤ 242, (g.comp f).coeff j = g.coeff j) ∧
    (∀ j ≤ 404, (e.comp f).coeff j = e.coeff j) :=
  ⟨hg.window hf (by decide), he.window hf (by decide)⟩

def orientG (A B : 𝒫) (m : ℕ) := C (B.coeff m)*(A+B)
def orientE (A B : 𝒫) (m : ℕ) := C (B.coeff m)*B-A^2

/-- A trigger at even depth survives composition and the orientation
can be recomputed from the changed coordinates. -/
theorem orient (hf : HasOrder f 1) (hb : HasOrder B i) (hi : 2 ∣ i) (A : 𝒫) :
    (B.comp f).coeff i = B.coeff i ∧
    orientG (A.comp f) (B.comp f) i = (orientG A B i).comp f ∧
    orientE (A.comp f) (B.comp f) i = (orientE A B i).comp f := by
  have ht := leading (hasOrder_iff.mp hb).1 hf hi
  refine ⟨ht, ?_, ?_⟩
  · rw [orientG, orientG, ht, mul_comp, C_comp, add_comp]
  · rw [orientE, orientE, ht, sub_comp, mul_comp, C_comp, pow_comp]

/-- The original four readings and trigger can be extracted directly
from the reparametrized pair. -/
theorem recover_original (hf : HasOrder f 1) (hb : HasOrder B 108)
    (hg : Supported (orientG A B 108) 78 {54,72,78})
    (he : Supported (orientE A B 108) 126 {126}) :
    (B.comp f).coeff 108 = B.coeff 108 ∧
    (orientG (A.comp f) (B.comp f) 108).coeff 54 = (orientG A B 108).coeff 54 ∧
    (orientG (A.comp f) (B.comp f) 108).coeff 72 = (orientG A B 108).coeff 72 ∧
    (orientG (A.comp f) (B.comp f) 108).coeff 78 = (orientG A B 108).coeff 78 ∧
    (orientE (A.comp f) (B.comp f) 108).coeff 126 = (orientE A B 108).coeff 126 := by
  obtain ⟨hs,hg',he'⟩ := orient hf hb (by decide) A
  rw [hg',he']
  exact ⟨hs,original hf hg he⟩

/-- Both the trigger and both oriented windows can be read in the new parameter. -/
theorem recover (hf : HasOrder f 1) (hb : HasOrder B 324)
    (hg : Supported (orientG A B 324) 242 {162,216,234,240,242})
    (he : Supported (orientE A B 324) 404 {378,396,402,404}) :
    (B.comp f).coeff 324 = B.coeff 324 ∧
    (∀ j ≤ 242, (orientG (A.comp f) (B.comp f) 324).coeff j = (orientG A B 324).coeff j) ∧
    (∀ j ≤ 404, (orientE (A.comp f) (B.comp f) 324).coeff j = (orientE A B 324).coeff j) := by
  obtain ⟨hs,hg',he'⟩ := orient hf hb (by decide) A
  rw [hg',he']
  exact ⟨hs,extended hf hg he⟩

/-- A lower term outside the allowed support can enter an even reading
despite a change with linear coefficient one. -/
theorem intrusion :
    let f : 𝒫 := X+X^3
    let g : 𝒫 := X^54+X^70
    HasOrder f 1 ∧ g.coeff 72 = 0 ∧ (g.comp f).coeff 72 = 1 := by
  intro f g
  have hf : HasOrder f 1 := by
    refine hasOrder_iff.mpr ⟨?_, ?_⟩
    · intro i hi
      have : i = 0 := by omega
      simp [f, this, coeff_X_pow]
    · simp [f, coeff_X_pow]
  refine ⟨hf, by simp [g, coeff_X_pow], ?_⟩
  have he : (f^70).coeff 72 = 1 := by
    rw [show 70 = 69+1 by decide, pow_succ, show f^69*f = f^69*X^1+f^69*X^3 by
      conv_lhs => rhs; unfold f
      rw [mul_add, pow_one], coeff_add, coeff_mul_X_pow', coeff_mul_X_pow']
    simp only [show 1 ≤ 72 by decide, show 3 ≤ 72 by decide, if_true]
    rw [off_grid f (r := 1) (by decide : 3^1 ∣ 69) (by decide : ¬3^1 ∣ 72-1),
      show 72-3 = 69 by decide, diagonal hf]
    simp [f, coeff_X_pow]
  unfold g
  rw [add_comp, X_pow_comp, X_pow_comp, coeff_add,
    off_grid f (r := 3) (by decide : 3^3 ∣ 54) (by decide : ¬3^3 ∣ 72), he, zero_add]

/-- Tripling the index does not preserve a sparse reading under a
noninvertible change of parameter of order three. -/
theorem ramified :
    let f : 𝒫 := X^3+X^5
    let g : 𝒫 := X^54
    HasOrder f 3 ∧ g.coeff 72 = 0 ∧ (g.comp f).coeff 216 = 2 := by
  intro f g
  have hf : HasOrder f 3 := by
    refine hasOrder_iff.mpr ⟨?_, by simp [f, coeff_X_pow]⟩
    intro i hi
    rw [show f = X^3+X^5 by rfl, coeff_add, coeff_X_pow, coeff_X_pow,
      if_neg (by omega), if_neg (by omega), zero_add]
  refine ⟨hf, by simp [g, coeff_X_pow], ?_⟩
  have he : (f^2).coeff 8 = 2 := by
    rw [show f^2 = X^6+(X^8+X^8)+X^10 by unfold f; ring]
    simp [coeff_X_pow]
    decide
  unfold g
  rw [X_pow_comp, show 54 = 2 * 3^3 by decide, pow_mul,
    ← map_iterateFrobenius_expand 3, coeff_map, show 216 = 8*3^3 by decide,
    coeff_expand_mul (by decide : 0 < 3^3), he]
  decide

end WittCarryAtlas.Binomial.Recovery18
