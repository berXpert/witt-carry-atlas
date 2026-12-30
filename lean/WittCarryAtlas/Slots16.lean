import WittCarryAtlas.Survival16
import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
# Two-slot certificates for opposite prefixes (C16.55)

We work with maps from suffix coefficients to functions of prefixes.
The arithmetic identification of the slots is an explicit hypothesis.
The two kernel gains are expressed by row intersections and by the
maximum sizes of triangular families of odd linear tests.
-/
noncomputable section
namespace WittCarryAtlas.Slots16
open LinearMap Module Survival16

section Rows
variable {K X Y : Type*} [Field K] [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y] (F G : X →ₗ[K] Y)

/-- Rows as functionals on the input, in the same ambient dual for both slots. -/
def rows : Submodule K (Dual K X) := F.dualMap.range

theorem rows_rank : finrank K (rows F) = finrank K F.range :=
  F.finrank_range_dualMap_eq_finrank_range

theorem rows_stack : rows (F.prod G) = rows F ⊔ rows G := by
  simp only [rows, range_dualMap_eq_dualAnnihilator_ker, ker_prod,
    Subspace.dualAnnihilator_inf_eq]

/-- Changing the blocks from (F,G) to (-G,F+G) preserves the actual row sum. -/
theorem shear_rows : rows ((-G).prod (F + G)) = rows (F.prod G) := by
  have hk : ((-G).prod (F + G)).ker = (F.prod G).ker := by
    ext x
    simp only [ker_prod, Submodule.mem_inf, mem_ker, neg_apply, neg_eq_zero, add_apply]
    constructor
    · rintro ⟨hg, hs⟩
      exact ⟨by simpa [hg] using hs, hg⟩
    · rintro ⟨hf, hg⟩
      exact ⟨hg, by simp [hf, hg]⟩
  rw [rows, rows, range_dualMap_eq_dualAnnihilator_ker,
    range_dualMap_eq_dualAnnihilator_ker, hk]

variable [FiniteDimensional K X]

theorem stack_intersection :
    finrank K (F.prod G).range + finrank K ↥(rows F ⊓ rows G) =
      finrank K F.range + finrank K G.range := by
  rw [← rows_rank, rows_stack, Submodule.finrank_sup_add_finrank_inf_eq,
    rows_rank, rows_rank]

theorem gain_intersection :
    finrank K (F.domRestrict G.ker).range + finrank K ↥(rows F ⊓ rows G) =
      finrank K F.range := by
  have hs := stack_intersection F G
  rw [vertical_stack] at hs
  omega

theorem full_stack_iff [FiniteDimensional K Y] :
    finrank K (F.prod G).range = 2 * finrank K Y ↔
      finrank K F.range = finrank K Y ∧ finrank K G.range = finrank K Y ∧
      Disjoint (rows F) (rows G) := by
  rw [disjoint_iff, ← Submodule.finrank_eq_zero]
  have hs := stack_intersection F G
  have hf := F.range.finrank_le
  have hg := G.range.finrank_le
  omega

end Rows

section Slots
variable {K X : Type*} [Field K] [AddCommGroup X] [Module K X] {j : ℕ}

/-- Apply the frozen opposite-prefix projection to each column. -/
def projected (F : X →ₗ[K] (Word j → K)) := (differences j).comp F

/-- Each correction can depend on the input, but is constant across prefixes. -/
structure Corrected (U V A B : X →ₗ[K] (Word j → K)) : Prop where
  first : ∀ z, ∃ c : K, ∀ x, A z x = -(V z x) + c
  second : ∀ z, ∃ c : K, ∀ x, B z x = (U z x + V z x) + c

variable {U V A B : X →ₗ[K] (Word j → K)}

theorem projected_correction {F G : X →ₗ[K] (Word j → K)}
    (h : ∀ z, ∃ c : K, ∀ x, F z x = G z x + c) :
    projected F = projected G := by
  apply LinearMap.ext
  intro z
  obtain ⟨c, hc⟩ := h z
  change differences j (F z) = differences j (G z)
  rw [funext hc]
  exact differences_const (G z) c

theorem projected_slots (h : Corrected U V A B) :
    projected A = -projected V ∧ projected B = projected U + projected V := by
  have ha : projected A = projected (-V) := projected_correction h.first
  have hb : projected B = projected (U + V) := projected_correction h.second
  simp only [projected, comp_neg, comp_add] at ha hb ⊢
  exact ⟨ha, hb⟩

theorem projected_reading (h : Corrected U V A B) :
    projected (A + B) = projected U := by
  change (differences j).comp (A + B) = _
  rw [comp_add]
  change projected A + projected B = projected U
  rw [(projected_slots h).1, (projected_slots h).2, add_comm (projected U),
    neg_add_cancel_left]

theorem slot_rows (h : Corrected U V A B) :
    rows ((projected A).prod (projected B)) = rows (projected U) ⊔ rows (projected V) := by
  rw [(projected_slots h).1, (projected_slots h).2, shear_rows, rows_stack]

theorem slot_rank (h : Corrected U V A B) :
    finrank K ((projected A).prod (projected B)).range =
      finrank K ((projected U).prod (projected V)).range := by
  rw [← rows_rank, slot_rows h, ← rows_stack, rows_rank]

variable [FiniteDimensional K X]

theorem slot_full_iff (h : Corrected U V A B) :
    finrank K ((projected A).prod (projected B)).range = 3 ^ j - 1 ↔
      finrank K (projected U).range = (3 ^ j - 1) / 2 ∧
      finrank K (projected V).range = (3 ^ j - 1) / 2 ∧
      Disjoint (rows (projected U)) (rows (projected V)) := by
  classical
  rw [slot_rank h, ← representative_count j, Nat.mul_div_cancel_left _ (by decide : 0 < 2),
    ← finrank_pi K, full_stack_iff]

/-- Both orientations of the kernel certificate measured against the slot intersection. -/
theorem slot_gains (h : Corrected U V A B) :
    let D := finrank K ↥(rows (projected U) ⊓ rows (projected V))
    finrank K ((projected A).domRestrict (projected B).ker).range +
      finrank K (projected U + projected V).range + D =
      finrank K (projected U).range + finrank K (projected V).range ∧
    finrank K ((projected B).domRestrict (projected A).ker).range + D =
      finrank K (projected U).range := by
  have hs := stack_intersection (projected U) (projected V)
  have h₁ := vertical_stack (projected A) (projected B)
  have h₂ := vertical_stack (projected B) (projected A)
  have hre : finrank K ((projected B).prod (projected A)).range =
      finrank K ((projected A).prod (projected B)).range := by
    rw [← rows_rank, rows_stack, sup_comm, ← rows_stack, rows_rank]
  rw [hre] at h₂
  have hr := slot_rank h
  have ha : finrank K (projected A).range = finrank K (projected V).range := by
    rw [(projected_slots h).1, range_neg]
  have hb : finrank K (projected B).range = finrank K (projected U + projected V).range :=
    congrArg (fun f => finrank K (LinearMap.range f)) (projected_slots h).2
  dsimp only
  omega

end Slots

section Witnesses
variable {K X Y ι : Type*} [Field K] [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y] [FiniteDimensional K X] [Fintype ι] [LinearOrder ι]

/-- One triangular family of evaluations forces independent output columns. -/
theorem triangular_bound (F : X →ₗ[K] Y) (z : ι → X) (L : ι → Dual K Y)
    (diag : ∀ i, L i (F (z i)) ≠ 0)
    (above : ∀ i k, i < k → L i (F (z k)) = 0) :
    Fintype.card ι ≤ finrank K F.range := by
  classical
  suffices h : LinearIndependent K (fun i => F.rangeRestrict (z i)) from
    h.fintype_card_le_finrank
  rw [Fintype.linearIndependent_iff]
  intro c h i
  by_contra hi
  let s := Finset.univ.filter (fun k => c k ≠ 0)
  have hs : s.Nonempty := ⟨i, by simp [s, hi]⟩
  let m := s.min' hs
  have hm : c m ≠ 0 := by simpa [s, m] using s.min'_mem hs
  have hz := congrArg ((L m).comp F.range.subtype) h
  simp only [map_sum, map_smul, map_zero, smul_eq_mul, comp_apply,
    Submodule.subtype_apply] at hz
  change ∑ i, c i * L m (F (z i)) = 0 at hz
  rw [Finset.sum_eq_single_of_mem m (Finset.mem_univ m)] at hz
  · exact mul_ne_zero hm (diag m) hz
  · intro k hk hkm
    by_cases hc : c k = 0
    · simp [hc]
    have hmk : m ≤ k := s.min'_le k (Finset.mem_filter.mpr ⟨hk, hc⟩)
    rw [above m k (lt_of_le_of_ne hmk (Ne.symm hkm)), mul_zero]

end Witnesses

section Odd
variable {j : ℕ}

theorem differences_zero_iff (f : Word j → ZMod 3) :
    differences j f = 0 ↔ ∀ x, f x = f (-x) := by
  constructor
  · intro h x
    by_cases hx : x = 0
    · simp [hx]
    let y : Nonzero j := ⟨x, hx⟩
    rcases lt_or_gt_of_ne (opposite_key_ne y) with hlt | hgt
    · exact sub_eq_zero.mp (congrFun h ⟨y, hlt⟩)
    · have hrep : key (opposite y) < key (opposite (opposite y)) := by
        rw [opposite_twice]
        exact hgt
      have hv : f (-x) - f (- -x) = 0 := congrFun h ⟨opposite y, hrep⟩
      rw [neg_neg] at hv
      exact (sub_eq_zero.mp hv).symm
  · intro h
    funext x
    exact sub_eq_zero.mpr (h _)

/-- Opposite differences retain every linear test odd under trit negation. -/
theorem factor_odd (L : Dual (ZMod 3) (Word j → ZMod 3))
    (odd : ∀ f, L (fun x => f (-x)) = -L f) :
    ∃ T : Dual (ZMod 3) (Representative j → ZMod 3), ∀ f, T (differences j f) = L f := by
  have h : L ∈ (differences (K := ZMod 3) j).dualMap.range := by
    rw [range_dualMap_eq_dualAnnihilator_ker, Submodule.mem_dualAnnihilator]
    intro f hf
    have he := funext ((differences_zero_iff f).mp (mem_ker.mp hf))
    have hn := odd f
    rw [← he] at hn
    exact (show ∀ a : ZMod 3, a = -a → a = 0 by decide) _ hn
  obtain ⟨T, ht⟩ := h
  exact ⟨T, fun f => DFunLike.congr_fun ht f⟩

variable {X ι : Type*} [AddCommGroup X] [Module (ZMod 3) X] [Fintype ι] [LinearOrder ι]
  {U V A B : X →ₗ[ZMod 3] (Word j → ZMod 3)}
  {z : ι → X} {L : ι → Dual (ZMod 3) (Word j → ZMod 3)}

/-- Distinct suffix witnesses must pass the cross tests too. -/
structure OddFamily (U : X →ₗ[ZMod 3] (Word j → ZMod 3)) (z : ι → X)
    (L : ι → Dual (ZMod 3) (Word j → ZMod 3)) : Prop where
  odd : ∀ i f, L i (fun x => f (-x)) = -L i f
  diag : ∀ i, L i (U (z i)) ≠ 0
  above : ∀ i k, i < k → L i (U (z k)) = 0

theorem witness_transfer (w : OddFamily U z L)
    {Y : Type*} [AddCommGroup Y] [Module (ZMod 3) Y] [FiniteDimensional (ZMod 3) Y]
    (F : Y →ₗ[ZMod 3] (Representative j → ZMod 3)) (y : ι → Y)
    (agree : ∀ i, F (y i) = projected U (z i)) :
    Fintype.card ι ≤ finrank (ZMod 3) F.range := by
  choose T ht using fun i => factor_odd (L i) (w.odd i)
  apply triangular_bound F y T
  · intro i
    rw [agree]
    change T i (differences j (U (z i))) ≠ 0
    rw [ht]
    exact w.diag i
  · intro i k hik
    rw [agree]
    change T i (differences j (U (z k))) = 0
    rw [ht]
    exact w.above i k hik

variable [FiniteDimensional (ZMod 3) X]

theorem reading_witnesses (h : Corrected U V A B) (w : OddFamily U z L) :
    Fintype.card ι ≤ finrank (ZMod 3) (projected (A + B)).range := by
  rw [projected_reading h]
  exact witness_transfer w (projected U) z (fun _ => rfl)

/-- Extra evenness of V on the witnesses certifies the reversed kernel gain. -/
theorem reverse_witnesses (h : Corrected U V A B) (w : OddFamily U z L)
    (even : ∀ i x, V (z i) x = V (z i) (-x)) :
    Fintype.card ι ≤
      finrank (ZMod 3) ((projected B).domRestrict (projected A).ker).range := by
  have hv (i : ι) : projected V (z i) = 0 := (differences_zero_iff _).mpr (even i)
  have ha (i : ι) : z i ∈ (projected A).ker := by
    rw [mem_ker, (projected_slots h).1, neg_apply, hv i, neg_zero]
  apply witness_transfer w _ (fun i => ⟨z i, ha i⟩)
  intro i
  change projected B (z i) = _
  rw [(projected_slots h).2, add_apply, hv, add_zero]

/-- Evenness of U+V instead certifies the forward kernel gain. -/
theorem forward_witnesses (h : Corrected U V A B) (w : OddFamily U z L)
    (even : ∀ i x, (U + V) (z i) x = (U + V) (z i) (-x)) :
    Fintype.card ι ≤
      finrank (ZMod 3) ((projected A).domRestrict (projected B).ker).range := by
  have hb (i : ι) : z i ∈ (projected B).ker := by
    rw [mem_ker, (projected_slots h).2]
    change ((differences j).comp U + (differences j).comp V) (z i) = 0
    rw [← comp_add]
    exact (differences_zero_iff _).mpr (even i)
  apply witness_transfer w _ (fun i => ⟨z i, hb i⟩)
  intro i
  change projected A (z i) = _
  rw [← projected_reading h]
  change projected A (z i) = (differences j).comp (A + B) (z i)
  rw [comp_add, add_apply]
  change projected A (z i) = projected A (z i) + projected B (z i)
  rw [mem_ker.mp (hb i), add_zero]

end Odd

section Converse
variable {j m : ℕ} {X : Type*} [AddCommGroup X] [Module (ZMod 3) X]
  [FiniteDimensional (ZMod 3) X] (U V : X →ₗ[ZMod 3] (Word j → ZMod 3))

/-- With arbitrary suffix combinations and linear tests, odd families exactly
characterize projected rank. No selection of specific monomials is asserted. -/
theorem odd_family_iff :
    m ≤ finrank (ZMod 3) (projected U).range ↔
      ∃ (z : Fin m → X) (L : Fin m → Dual (ZMod 3) (Word j → ZMod 3)),
        OddFamily U z L := by
  constructor
  · intro h
    let F := projected U
    let b := finBasis (ZMod 3) F.range
    let k := Fin.castLE h
    obtain ⟨p, hp⟩ := F.range.subtype.exists_leftInverse_of_injective F.range.ker_subtype
    choose z hz using fun i : Fin m => (b (k i)).property
    let L := fun i => ((b.coord (k i)).comp p).comp (differences j)
    have eval (i l : Fin m) : L i (U (z l)) = if l = i then 1 else 0 := by
      change b.coord (k i) (p (F (z l))) = _
      have eq : p (F (z l)) = b (k l) := by
        rw [show F (z l) = (b (k l)).val from hz l]
        exact DFunLike.congr_fun hp (b (k l))
      rw [eq, Basis.coord_apply, Basis.repr_self_apply]
      simp only [k, (Fin.castLE_injective h).eq_iff]
    refine ⟨z, L, ?_, ?_, ?_⟩
    · intro i f
      have e : differences j (fun x => f (-x)) = -differences j f := by
        ext x
        simp [differences]
      simp only [L, comp_apply, e, map_neg]
    · intro i
      simp [eval]
    · intro i l hil
      simp [eval, ne_of_gt hil]
  · rintro ⟨z, L, w⟩
    simpa using witness_transfer w (projected U) z (fun _ => rfl)

/-- An odd family whose V columns are even exists exactly up to the rank
of the U rows modulo their intersection with the V rows. -/
theorem independent_slots_iff :
    m + finrank (ZMod 3) ↥(rows (projected U) ⊓ rows (projected V)) ≤
        finrank (ZMod 3) (projected U).range ↔
      ∃ (z : Fin m → X) (L : Fin m → Dual (ZMod 3) (Word j → ZMod 3)),
        OddFamily U z L ∧ ∀ i x, V (z i) x = V (z i) (-x) := by
  let N := (projected V).ker
  rw [← gain_intersection (projected U) (projected V), Nat.add_le_add_iff_right]
  change m ≤ finrank (ZMod 3) (projected (U.domRestrict N)).range ↔ _
  rw [odd_family_iff]
  constructor
  · rintro ⟨y, L, w⟩
    refine ⟨fun i => (y i).val, L, ⟨w.odd, w.diag, w.above⟩, ?_⟩
    intro i
    exact (differences_zero_iff _).mp (mem_ker.mp (y i).property)
  · rintro ⟨z, L, w, even⟩
    have hz (i) : z i ∈ N := mem_ker.mpr ((differences_zero_iff _).mpr (even i))
    exact ⟨fun i => ⟨z i, hz i⟩, L, w.odd, w.diag, w.above⟩

variable {U V} {A B : X →ₗ[ZMod 3] (Word j → ZMod 3)}

/-- Each kernel gain is at least m exactly when there exists a family
of m odd tests whose chosen inputs satisfy the indicated evenness condition. -/
theorem kernel_families_iff (h : Corrected U V A B) :
    (m ≤ finrank (ZMod 3) ((projected A).domRestrict (projected B).ker).range ↔
      ∃ (z : Fin m → X) (L : Fin m → Dual (ZMod 3) (Word j → ZMod 3)),
        OddFamily U z L ∧ ∀ i x, (U + V) (z i) x = (U + V) (z i) (-x)) ∧
    (m ≤ finrank (ZMod 3) ((projected B).domRestrict (projected A).ker).range ↔
      ∃ (z : Fin m → X) (L : Fin m → Dual (ZMod 3) (Word j → ZMod 3)),
        OddFamily U z L ∧ ∀ i x, V (z i) x = V (z i) (-x)) := by
  constructor
  · have he : (projected A).domRestrict (projected B).ker =
        (projected U).domRestrict (projected B).ker := by
      apply LinearMap.ext
      intro x
      change projected A x.val = projected U x.val
      rw [← projected_reading h]
      change projected A x.val = (differences j).comp (A + B) x.val
      rw [comp_add, add_apply]
      change projected A x.val = projected A x.val + projected B x.val
      rw [mem_ker.mp x.property, add_zero]
    have hb : projected B = projected (U + V) := projected_correction h.second
    rw [he, hb, ← independent_slots_iff,
      ← gain_intersection (projected U) (projected (U + V)), Nat.add_le_add_iff_right]
  · have hg := (slot_gains h).2
    rw [← independent_slots_iff]
    omega

end Converse
end WittCarryAtlas.Slots16
