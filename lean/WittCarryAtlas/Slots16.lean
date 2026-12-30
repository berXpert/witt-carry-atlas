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

/-!
# Opposite-prefix defects propagate across cuts (C16.55)

An old prefix pair gives one new pair for every appended tail. On the later
stack, summing the coordinates for t and -t recovers the earlier stack on
the two corresponding suffix blocks. The zero tail occurs just once.
-/
namespace WittCarryAtlas.Tails16
open LinearMap Module Survival16 Slots16
open scoped Classical

section Relations

variable {K X Y Z W ι : Type*} [Field K] [Fintype ι]
  [AddCommGroup X] [Module K X] [AddCommGroup Y] [Module K Y]
  [AddCommGroup Z] [Module K Z] [AddCommGroup W] [Module K W]
  (F : X →ₗ[K] Y) (G : Z →ₗ[K] W) (C : W →ₗ[K] (ι → Y))
  (blocks : ∀ z i, C (G z) i ∈ F.range)

/-- Pull back one old relation per block and add them into one new relation. -/
def liftRelations (blocks : ∀ z i, C (G z) i ∈ F.range) :
    (ι → F.range.dualAnnihilator) →ₗ[K] G.range.dualAnnihilator where
  toFun r :=
    ⟨{ toFun := fun w => ∑ i, (r i).val (C w i)
       map_add' u v := by simp [Finset.sum_add_distrib]
       map_smul' a u := by simp [Finset.mul_sum] }, by
      rw [Submodule.mem_dualAnnihilator]
      rintro _ ⟨z, rfl⟩
      exact Finset.sum_eq_zero (fun i _ =>
        (Submodule.mem_dualAnnihilator _).mp (r i).property _ (blocks z i))⟩
  map_add' r s := by
    apply Subtype.ext
    apply LinearMap.ext
    intro w
    simp [Finset.sum_add_distrib]
  map_smul' a r := by
    apply Subtype.ext
    apply LinearMap.ext
    intro w
    simp [Finset.mul_sum]

theorem liftRelations_injective (onto : Function.Surjective C) :
    Function.Injective (liftRelations F G C blocks) := by
  intro r s h
  funext i
  apply Subtype.ext
  apply LinearMap.ext
  intro y
  obtain ⟨w, hw⟩ := onto (fun j => if j = i then y else 0)
  have he := DFunLike.congr_fun (congrArg Subtype.val h) w
  change ∑ j, (r j).val (C w j) = ∑ j, (s j).val (C w j) at he
  simpa [hw, apply_ite] using he

private theorem copies_dim [FiniteDimensional K Y] :
    finrank K (ι → Y) = Fintype.card ι * finrank K Y := by
  rw [finrank_pi_fintype, Finset.sum_const, Finset.card_univ, smul_eq_mul]

/-- Every old row defect survives independently on every block. -/
theorem block_defect [FiniteDimensional K Y] [FiniteDimensional K W]
    (onto : Function.Surjective C) (images : ∀ z i, C (G z) i ∈ F.range) :
    Fintype.card ι * (finrank K Y - finrank K F.range) ≤
      finrank K W - finrank K G.range := by
  have hd := finrank_le_finrank_of_injective (liftRelations_injective F G C images onto)
  rw [copies_dim (K := K) (Y := ↥F.range.dualAnnihilator) (ι := ι)] at hd
  have hf : finrank K Y - finrank K F.range = finrank K F.range.dualAnnihilator :=
    Nat.sub_eq_of_eq_add ((Subspace.finrank_add_finrank_dualAnnihilator_eq F.range).symm.trans
      (Nat.add_comm _ _))
  have hg : finrank K W - finrank K G.range = finrank K G.range.dualAnnihilator :=
    Nat.sub_eq_of_eq_add ((Subspace.finrank_add_finrank_dualAnnihilator_eq G.range).symm.trans
      (Nat.add_comm _ _))
  rw [hf, hg]
  exact hd

end Relations

variable {k l : ℕ}

/-- The old nonzero prefix decides the lexicographic comparison for every tail. -/
def extendPair (x : Representative k) (t : Word l) : Representative (k + l) := by
  have hn : Fin.append x.val.val t ≠ 0 := by
    intro h
    apply x.val.property
    funext i
    simpa using congrFun h (Fin.castAdd l i)
  refine ⟨⟨Fin.append x.val.val t, hn⟩, ?_⟩
  obtain ⟨i, hi, hlt⟩ := x.property
  refine ⟨Fin.castAdd l i, ?_, ?_⟩
  · intro a ha
    let b : Fin k := ⟨a.val, lt_trans (show a.val < i.val from ha) i.isLt⟩
    have he : a = b.castAdd l := rfl
    rw [he]
    simpa [key, opposite] using hi b (show b.val < i.val from ha)
  · simpa [key, opposite] using hlt

theorem extendPair_injective :
    Function.Injective (fun p : Representative k × Word l => extendPair p.1 p.2) := by
  rintro ⟨x,t⟩ ⟨y,u⟩ h
  have he : (x.val.val, t) = (y.val.val, u) :=
    (Fin.appendEquiv k l).injective (congrArg (fun a => a.val.val) h)
  have hs := congrArg Prod.snd he
  exact Prod.ext (Subtype.ext (Subtype.ext (congrArg Prod.fst he))) hs

/-- The zero orbit and one representative for every opposite pair of tails. -/
abbrev Orbit (l : ℕ) := Option (Representative l)

def tail : Orbit l → Word l
  | none => 0
  | some t => t.val.val

theorem tail_injective : Function.Injective (tail (l := l)) := by
  rintro (_|a) (_|b) h
  · rfl
  · exact (b.val.property h.symm).elim
  · exact (a.val.property h).elim
  · exact congrArg some (Subtype.ext (Subtype.ext h))

theorem tail_not_opposite (t : Representative l) (a : Orbit l) :
    tail a ≠ -t.val.val := by
  intro h
  cases a with
  | none => exact (neg_ne_zero.mpr t.val.property) h.symm
  | some u =>
    have he : u.val = opposite t.val := Subtype.ext h
    have hu := u.property
    rw [he, opposite_twice] at hu
    exact (not_lt_of_gt t.property) hu

theorem orbit_count (l : ℕ) : Fintype.card (Orbit l) = (3 ^ l + 1) / 2 := by
  unfold Orbit
  rw [Fintype.card_option]
  have h := representative_count l
  have hp : 0 < 3 ^ l := Nat.pow_pos (by decide)
  omega

section Fold
variable {K : Type*} [Field K]

/-- The zero tail is read once. Other tails are read by opposite-pair sums. -/
def foldRows (k l : ℕ) :
    (Representative (k + l) → K) →ₗ[K] (Orbit l → Representative k → K) where
  toFun f a x := match a with
    | none => f (extendPair x (0 : Word l))
    | some t => f (extendPair x t.val.val) + f (extendPair x (-t.val.val))
  map_add' f g := by
    funext a x
    cases a <;> simp [add_add_add_comm]
  map_smul' c f := by
    funext a x
    cases a <;> simp [mul_add]

theorem foldRows_surjective : Function.Surjective (foldRows (K := K) k l) := by
  let e := fun p : Representative k × Orbit l => extendPair p.1 (tail p.2)
  have he : Function.Injective e := by
    intro a b h
    have hp : (a.1, tail a.2) = (b.1, tail b.2) := extendPair_injective h
    have hf := congrArg Prod.fst hp
    exact Prod.ext hf (tail_injective (congrArg Prod.snd hp))
  intro g
  let y := fun p : Representative k × Orbit l => g p.2 p.1
  let f := Function.extend e y (fun _ => 0)
  refine ⟨f, ?_⟩
  funext a x
  have hv : f (e (x, a)) = g a x := he.extend_apply y _ (x,a)
  cases a with
  | none => exact hv
  | some t =>
    have hn : ¬ ∃ p, e p = extendPair x (-t.val.val) := by
      rintro ⟨p,hp⟩
      have eq : (p.1, tail p.2) = (x, -t.val.val) := extendPair_injective hp
      exact tail_not_opposite t p.2 (congrArg Prod.snd eq)
    have hz : f (extendPair x (-t.val.val)) = 0 :=
      Function.extend_apply' y _ _ hn
    change f (e (x, some t)) + f (extendPair x (-t.val.val)) = g (some t) x
    rw [hv, hz, add_zero]

/-- The output of a stack consists of two blocks with one row per pair. -/
abbrev Blocks (K : Type*) (j : ℕ) := (Representative j → K) × (Representative j → K)

def foldBlocks (k l : ℕ) : Blocks K (k + l) →ₗ[K] (Orbit l → Blocks K k) where
  toFun f a := (foldRows k l f.1 a, foldRows k l f.2 a)
  map_add' f g := by
    funext a
    simp
  map_smul' c f := by
    funext a
    simp

theorem foldBlocks_surjective : Function.Surjective (foldBlocks (K := K) k l) := by
  intro y
  obtain ⟨u, hu⟩ := foldRows_surjective (fun i => (y i).1)
  obtain ⟨v, hv⟩ := foldRows_surjective (fun i => (y i).2)
  exact ⟨(u, v), funext fun i => Prod.ext (congrFun hu i) (congrFun hv i)⟩

theorem blocks_rank (K : Type*) [Field K] (j : ℕ) :
    finrank K (Blocks K j) = 3 ^ j - 1 := by
  unfold Blocks
  rw [finrank_prod, finrank_pi, ← two_mul, representative_count]

end Fold

theorem neg_append (x : Word k) (t : Word l) :
    -Fin.append x t = Fin.append (-x) (-t) := by
  refine funext (Fin.addCases (fun i => ?_) (fun i => ?_)) <;> simp

section Cut
variable {K X Z : Type*} [Field K] [AddCommGroup X] [Module K X]
  [AddCommGroup Z] [Module K Z]
  {U V : X →ₗ[K] (Word k → K)} {U' V' : Z →ₗ[K] (Word (k + l) → K)}

/-- The same old suffix input must represent each new slice in both slots.
The two shifts are allowed to depend on the chosen input and tail. -/
def CommonSlices (U V : X →ₗ[K] (Word k → K))
    (U' V' : Z →ₗ[K] (Word (k + l) → K)) : Prop :=
  ∀ z t, ∃ w c d, ∀ x,
    U' z (Fin.append x t) = U w x + c ∧ V' z (Fin.append x t) = V w x + d

/-- One even tail orbit combines one or two earlier suffix inputs. -/
def orbitSum (w : Word l → X) : Orbit l → X
  | none => w 0
  | some t => w t.val.val + w (-t.val.val)

theorem fold_slice (F : X →ₗ[K] (Word k → K)) (G : Z →ₗ[K] (Word (k + l) → K))
    (z : Z) (w : Word l → X) (c : Word l → K)
    (h : ∀ t x, G z (Fin.append x t) = F (w t) x + c t) (a : Orbit l) :
    foldRows k l (projected G z) a = projected F (orbitSum w a) := by
  funext x
  cases a with
  | none =>
    change G z (Fin.append x.val.val (0 : Word l)) - G z (-Fin.append x.val.val (0 : Word l)) =
      F (w 0) x.val.val - F (w 0) (-x.val.val)
    rw [neg_append, neg_zero, h, h, add_sub_add_right_eq_sub]
  | some t =>
    let u := t.val.val
    let y := x.val.val
    change (G z (Fin.append y u) - G z (-Fin.append y u)) +
      (G z (Fin.append y (-u)) - G z (-Fin.append y (-u))) =
      F (w u + w (-u)) y - F (w u + w (-u)) (-y)
    simp only [neg_append, neg_neg, h, map_add, Pi.add_apply]
    abel

theorem folded_in_range (h : CommonSlices U V U' V') (z : Z) (a : Orbit l) :
    foldBlocks k l (((projected U').prod (projected V')) z) a ∈
      ((projected U).prod (projected V)).range := by
  choose w c d hw using h z
  refine ⟨orbitSum w a, Prod.ext ?_ ?_⟩
  · exact (fold_slice U U' z w c (fun t x => (hw t x).1) a).symm
  · exact (fold_slice V V' z w d (fun t x => (hw t x).2) a).symm

/-- The defect counts independent relations among the two projected row blocks. -/
def defect (U V : X →ₗ[K] (Word k → K)) : ℕ :=
  3 ^ k - 1 - finrank K ((projected U).prod (projected V)).range

theorem tail_defect (h : CommonSlices U V U' V') :
    ((3 ^ l + 1) / 2) * defect U V ≤ defect U' V' := by
  have hb := block_defect ((projected U).prod (projected V))
    ((projected U').prod (projected V')) (foldBlocks k l)
    foldBlocks_surjective (folded_in_range h)
  rw [orbit_count, blocks_rank, blocks_rank] at hb
  exact hb

/-- A small enough defect at the later cut forces full rank at the earlier cut. -/
theorem earlier_full (h : CommonSlices U V U' V')
    (small : defect U' V' < (3 ^ l + 1) / 2) :
    finrank K ((projected U).prod (projected V)).range = 3 ^ k - 1 := by
  have hz : defect U V = 0 := by
    by_contra hn
    have hh := Nat.mul_le_mul_left ((3 ^ l + 1) / 2) (Nat.one_le_iff_ne_zero.mpr hn)
    rw [Nat.mul_one] at hh
    exact small.not_ge (hh.trans (tail_defect h))
  have hle : finrank K ((projected U).prod (projected V)).range ≤ finrank K (Blocks K k) :=
    ((projected U).prod (projected V)).range.finrank_le
  rw [blocks_rank] at hle
  exact le_antisymm hle (Nat.sub_eq_zero_iff_le.mp hz)

/-- Even different prefix-constant corrections at the two cuts do not
change the transfer when both signed pairs come from common slots. -/
theorem corrected_defect {A B : X →ₗ[K] (Word k → K)}
    {A' B' : Z →ₗ[K] (Word (k + l) → K)}
    (h : CommonSlices U V U' V') (small : Corrected U V A B)
    (large : Corrected U' V' A' B') :
    ((3 ^ l + 1) / 2) * defect A B ≤ defect A' B' := by
  unfold defect
  rw [slot_rank small, slot_rank large]
  exact tail_defect h

end Cut

section Tables
variable {K R : Type*} [Field K] [Fintype R]

/-- A table at the later cut, acting on coefficients indexed by the remaining suffix. -/
def later (F : Word (k + l) → R → K) : (R → K) →ₗ[K] (Word (k + l) → K) where
  toFun z y := ∑ r, z r * F y r
  map_add' z w := by
    funext y
    simp [add_mul, Finset.sum_add_distrib]
  map_smul' a z := by
    funext y
    simp [Finset.mul_sum, mul_assoc]

/-- Move the last l digits of the prefix to the suffix on the same table. -/
def earlier (F : Word (k + l) → R → K) : (Word l → R → K) →ₗ[K] (Word k → K) where
  toFun w x := ∑ t, later F (w t) (Fin.append x t)
  map_add' z w := by
    funext x
    simp [Finset.sum_add_distrib]
  map_smul' a z := by
    funext x
    simp [Finset.mul_sum]

theorem table_slices (F G : Word (k + l) → R → K) :
    CommonSlices (earlier F) (earlier G) (later F) (later G) := by
  intro z t
  refine ⟨fun a => if a = t then z else 0, 0, 0, ?_⟩
  intro x
  simp [earlier, apply_ite, ite_apply]

/-- No rank hypothesis is needed for two tables recut on all tail words. -/
theorem table_defect (F G : Word (k + l) → R → K) :
    ((3 ^ l + 1) / 2) * defect (earlier F) (earlier G) ≤ defect (later F) (later G) :=
  tail_defect (table_slices F G)

end Tables
end WittCarryAtlas.Tails16
