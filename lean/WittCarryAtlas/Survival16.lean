import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Field.ZMod
import Mathlib.Order.PiLex

/-!
# Rank surviving a signed sum (C16.55)

The linear maps take suffix coefficients to columns of prefix values. The first
part works over any field. The second fixes ternary prefix labels and the
lexicographically first member of each nonzero pair {x, -x}. The vertical
stack rank is a hypothesis throughout the application to opposite prefixes.
-/
namespace WittCarryAtlas.Survival16
open LinearMap Module
variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [FiniteDimensional K V]
  (A B : V →ₗ[K] W)

/-- Restriction to the kernel removes the second summand. -/
theorem kernel_bound :
    finrank K (A.domRestrict B.ker).range ≤ finrank K (A + B).range := by
  apply Submodule.finrank_mono
  rintro _ ⟨x, rfl⟩
  exact ⟨x.val, by simp [LinearMap.mem_ker.mp x.property]⟩

/-- The dual test takes outputs modulo the image of the second summand. -/
theorem quotient_bound :
    finrank K (B.range.mkQ.comp A).range ≤ finrank K (A + B).range := by
  have e : B.range.mkQ.comp A = B.range.mkQ.comp (A + B) := by
    ext x
    simp
  rw [e, LinearMap.range_comp]
  exact Submodule.finrank_map_le _ _

private theorem restricted_nullity (f : V →ₗ[K] W) (p : Submodule K V) :
    finrank K (p.map f) + finrank K ↥(p ⊓ f.ker) = finrank K p := by
  have h := (f.domRestrict p).finrank_range_add_finrank_ker
  rw [range_domRestrict, ker_domRestrict, ← Submodule.finrank_map_subtype_eq,
    Submodule.map_comap_subtype] at h
  exact h

theorem vertical_stack :
    finrank K (A.prod B).range =
      finrank K B.range + finrank K (A.domRestrict B.ker).range := by
  have h := (A.prod B).finrank_range_add_finrank_ker
  rw [ker_prod, inf_comm] at h
  have hb := B.finrank_range_add_finrank_ker
  have ha := restricted_nullity A B.ker
  rw [range_domRestrict]
  omega

theorem horizontal_stack [FiniteDimensional K W] :
    finrank K (A.coprod B).range =
      finrank K B.range + finrank K (B.range.mkQ.comp A).range := by
  have ha := restricted_nullity B.range.mkQ A.range
  rw [Submodule.ker_mkQ] at ha
  have h := Submodule.finrank_sup_add_finrank_inf_eq A.range B.range
  rw [range_coprod, range_comp]
  omega

/-- The same output projection must act on both summands. -/
theorem projected_stack {U : Type*} [AddCommGroup U] [Module K U]
    (P : W →ₗ[K] U) :
    finrank K ((P.comp A).prod (P.comp B)).range ≤
      finrank K (P.comp B).range + finrank K (A + B).range := by
  rw [vertical_stack]
  apply Nat.add_le_add_left
  apply (kernel_bound (P.comp A) (P.comp B)).trans
  rw [← LinearMap.comp_add, range_comp]
  exact Submodule.finrank_map_le _ _

/-- A defect in the stacked rank costs at most that much in the projected sum. -/
theorem stack_defect {U : Type*} [AddCommGroup U] [Module K U] [FiniteDimensional K U]
    (P : W →ₗ[K] U) (d : ℕ)
    (h : 2 * finrank K U ≤ finrank K ((P.comp A).prod (P.comp B)).range + d) :
    finrank K U ≤ finrank K (P.comp (A + B)).range + d := by
  have h₁ := vertical_stack (P.comp A) (P.comp B)
  have h₂ := kernel_bound (P.comp A) (P.comp B)
  have h₃ := (P.comp B).range.finrank_le
  rw [LinearMap.comp_add]
  omega

theorem full_stack {U : Type*} [AddCommGroup U] [Module K U] [FiniteDimensional K U]
    (P : W →ₗ[K] U)
    (h : finrank K ((P.comp A).prod (P.comp B)).range = 2 * finrank K U) :
    finrank K U ≤ finrank K (A + B).range := by
  have h₁ := projected_stack A B P
  have h₂ := (P.comp B).range.finrank_le
  omega

noncomputable section
open scoped Classical

abbrev Word (j : ℕ) := Fin j → ZMod 3
abbrev Nonzero (j : ℕ) := {x : Word j // x ≠ 0}

variable {j : ℕ}

def opposite (x : Nonzero j) : Nonzero j :=
  ⟨-x.val, neg_ne_zero.mpr x.property⟩

theorem opposite_twice (x : Nonzero j) : opposite (opposite x) = x := by
  exact Subtype.ext (neg_neg x.val)

/-- Compare trits by their representatives 0,1,2 from the first site to the last. -/
def key (x : Nonzero j) : Lex (Fin j → ℕ) := toLex (fun i => (x.val i).val)

theorem opposite_key_ne (x : Nonzero j) : key x ≠ key (opposite x) := by
  intro h
  have he := toLex.injective h
  apply x.property
  funext i
  have hi : x.val i = -x.val i := ZMod.val_injective 3 (congrFun he i)
  exact (show ∀ a : ZMod 3, a = -a → a = 0 by decide) _ hi

abbrev Representative (j : ℕ) := {x : Nonzero j // key x < key (opposite x)}

theorem representative_count (j : ℕ) :
    2 * Fintype.card (Representative j) = 3 ^ j - 1 := by
  let p := fun x : Nonzero j => key x < key (opposite x)
  let e : {x // p x} ≃ {x // ¬p x} :=
    { toFun := fun x => ⟨opposite x.val, by
        simp only [p, opposite_twice]
        exact not_lt_of_ge (le_of_lt x.property)⟩
      invFun := fun x => ⟨opposite x.val, by
        simp only [p, opposite_twice]
        exact lt_of_le_of_ne (le_of_not_gt x.property) (Ne.symm (opposite_key_ne x.val))⟩
      left_inv := fun x => Subtype.ext (opposite_twice x.val)
      right_inv := fun x => Subtype.ext (opposite_twice x.val) }
  have h := Fintype.card_congr (Equiv.sumCompl p)
  rw [Fintype.card_sum, ← Fintype.card_congr e, ← two_mul] at h
  change 2 * Fintype.card {x // p x} = _
  rw [h]
  change Fintype.card {x : Word j // ¬x = 0} = _
  rw [Fintype.card_subtype_compl, Fintype.card_subtype_eq]
  simp only [Word, Fintype.card_fun, ZMod.card, Fintype.card_fin]

/-- Opposite-prefix differences on columns indexed by all prefixes. -/
def differences (j : ℕ) : (Word j → K) →ₗ[K] (Representative j → K) where
  toFun f x := f x.val.val - f (-x.val.val)
  map_add' f g := by
    ext
    simp [add_sub_add_comm]
  map_smul' a f := by
    ext
    simp [mul_sub]

theorem differences_const (f : Word j → K) (c : K) :
    differences j (fun x => f x + c) = differences j f := by
  ext
  simp [differences]

theorem differences_rank (C : V →ₗ[K] (Word j → K)) :
    finrank K ((differences j).comp C).range ≤ finrank K C.range := by
  rw [range_comp]
  exact Submodule.finrank_map_le _ _

/-- A prefix constant may depend on the input column. -/
theorem opposite_certificate (D E C : V →ₗ[K] (Word j → K))
    (hc : ∀ v, ∃ c : K, ∀ x, C v x = D v x + E v x + c) :
    finrank K (((differences j).comp D).prod ((differences j).comp E)).range ≤
      finrank K ((differences j).comp E).range + finrank K ((differences j).comp C).range := by
  have he : (differences j).comp C = (differences j).comp (D + E) := by
    apply LinearMap.ext
    intro v
    obtain ⟨c, h⟩ := hc v
    rw [LinearMap.comp_apply, funext h]
    exact differences_const (fun x => D v x + E v x) c
  rw [vertical_stack, he, LinearMap.comp_add]
  exact Nat.add_le_add_left (kernel_bound _ _) _

/-- A full stack gives half the nonconstant prefix dimension. A defect d costs
at most d dimensions, even if a column-dependent constant must be removed. -/
theorem opposite_stack (D E C : V →ₗ[K] (Word j → K)) (d : ℕ)
    (hc : ∀ v, ∃ c : K, ∀ x, C v x = D v x + E v x + c)
    (hs : 3 ^ j - 1 ≤
      finrank K (((differences j).comp D).prod ((differences j).comp E)).range + d) :
    (3 ^ j - 1) / 2 ≤ finrank K C.range + d := by
  have h := opposite_certificate D E C hc
  have hb := ((differences j).comp E).range.finrank_le
  rw [finrank_pi] at hb
  have hr := differences_rank C
  have hp := representative_count j
  omega

end
end WittCarryAtlas.Survival16
