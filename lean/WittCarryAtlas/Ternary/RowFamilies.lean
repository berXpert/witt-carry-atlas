import WittCarryAtlas.Ternary.RowWindows

/-! # Signed normalized first terms and strict bounds in thirds -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

local notation "Rows" => ℕ → ℚ[X]
variable {f g : Rows}

/-- A signed test at h, with zero allowed to record cancellation. -/
def marks (f : Rows) (s h : ℕ) (a : 𝔽) :=
  ∀ k ≥ s, AtWeight (f k) (h*3^k) a

def aligned (f : Rows) (s h : ℕ) :=
  ∃ a : 𝔽, a ≠ 0 ∧ marks f s h a

/-- Strictly above t/3. A zero row satisfies every such bound. -/
def above (f : Rows) (s t : ℕ) :=
  ∀ k ≥ s, ∀ i, 3*i ≤ t*3^k → AtWeight (f k) i 0

abbrev nextRow (f : Rows) (k : ℕ) := f (k+1)

theorem marks.low (hf : marks f s h a) (ht : t < 3*h) : above f s t := by
  intro k hk i hi
  have hh := Nat.mul_lt_mul_of_pos_right ht (show 0 < 3^k by positivity)
  rw [mul_assoc] at hh
  exact (hf k hk).lower (by omega)

theorem aligned.low (hf : aligned f s h) (ht : t < 3*h) : above f s t := by
  obtain ⟨_,_,hm⟩ := hf
  exact hm.low ht

theorem marks.cancel (hf : marks f s h 0) : above f s (3*h) := by
  intro k hk i hi
  rw [mul_assoc] at hi
  rcases (show i ≤ h*3^k by omega).eq_or_lt with rfl|hl
  · exact hf k hk
  · exact (hf k hk).lower hl

theorem marks.dichotomy (hf : marks f s h a) : aligned f s h ∨ above f s (3*h) := by
  by_cases ha : a = 0
  · subst a; exact .inr hf.cancel
  exact .inl ⟨a,ha,hf⟩

theorem above.atMark (hf : above f s t) (hh : 3*h ≤ t) : marks f s h 0 := by
  intro k hk
  apply hf k hk
  rw [← mul_assoc]; exact Nat.mul_le_mul_right _ hh

theorem above.cut (hf : above f s t) (hn : n ≤ t) : above f s n :=
  fun k hk i hi => hf k hk i (hi.trans (Nat.mul_le_mul_right _ hn))

theorem above.tail (hf : above f 0 t) : above f 1 t := fun k _ => hf k (by omega)
theorem aligned.tail (hf : aligned f 0 h) : aligned f 1 h := by
  obtain ⟨a,ha,hm⟩ := hf
  exact ⟨a,ha,fun k _ => hm k (by omega)⟩

theorem aligned.next (hf : aligned f 1 h) : aligned (nextRow f) 0 (3*h) := by
  obtain ⟨a,ha,hm⟩ := hf
  refine ⟨a,ha,fun k _ => ?_⟩
  simpa only [nextRow,pow_succ,mul_comm 3,mul_assoc] using hm (k+1) (by omega)

theorem above.next (hf : above f 1 t) : above (nextRow f) 0 (3*t) := by
  intro k _ i hi
  apply hf (k+1) (by omega)
  rw [pow_succ]; ring_nf at hi ⊢; exact hi

theorem aligned.depth_eq (hf : aligned (evenRows w) 0 h) : depth w = h := by
  obtain ⟨a,ha,hm⟩ := hf
  have hh := hm 0 le_rfl
  rw [pow_zero,mul_one] at hh
  obtain ⟨hv,he⟩ := row_zero_iff.mp hh
  exact ENat.coe_inj.mp ((d_eq_natTrailingDegree w).symm.trans (First.order ⟨hv,he,ha⟩))

theorem above.depth_lt (hf : above (evenRows w) 0 t) : t < 3*depth w := by
  by_contra! he
  have hh := hf 0 le_rfl (depth w) (by simpa)
  exact (depth_first w).2.2 (row_zero_iff.mp hh).2

theorem aligned.B_first (hf : aligned (oddRows w) 0 h) (ht : h < 3*depth w) :
    ∃ a, First (B w) h a := by
  obtain ⟨a,ha,hm⟩ := hf
  have hh := hm 0 le_rfl
  rw [pow_zero,mul_one] at hh
  obtain ⟨hv,he⟩ := (row_one_iff ht).mp hh
  exact ⟨a,hv,he,ha⟩

theorem above.B_zero (hf : above (oddRows w) 0 t) (hi : 3*i ≤ t) (ht : i < 3*depth w) :
    (B w).coeff i = 0 :=
  ((row_one_iff ht).mp (hf 0 le_rfl i (by simpa))).2

/-- A new row is represented additively as f minus g. -/
def update (u f g : Rows) :=
  ∀ k N, AgreeThrough 3 N (u k) (f k-g k)

variable {u : Rows}
theorem update.test (he : update u f g) (hf : marks f s h a) (hg : marks g s h b) :
    marks u s h (a-b) := fun k hk => ((hf k hk).sub (hg k hk)).congr (he k _)

theorem update.left (he : update u f g) (hf : aligned f s h) (hg : above g s (3*h)) :
    aligned u s h := by
  obtain ⟨a,ha,hm⟩ := hf
  exact ⟨a,ha,by simpa using he.test hm (hg.atMark le_rfl)⟩

theorem update.right (he : update u f g) (hf : above f s (3*h)) (hg : aligned g s h) :
    aligned u s h := by
  obtain ⟨b,hb,hm⟩ := hg
  exact ⟨-b,neg_ne_zero.mpr hb,by simpa using he.test (hf.atMark le_rfl) hm⟩

theorem update.tie (he : update u f g) (hf : aligned f s h) (hg : aligned g s h) :
    aligned u s h ∨ above u s (3*h) := by
  obtain ⟨_,_,ha⟩ := hf
  obtain ⟨_,_,hb⟩ := hg
  exact (he.test ha hb).dichotomy

theorem update.high (he : update u f g) (hf : above f s t) (hg : above g s t) :
    above u s t := by
  intro k hk i hi
  simpa using ((hf k hk i hi).sub (hg k hk i hi)).congr (he k _)

theorem update.lower (he : update u f g) (hf : aligned f s h) (hg : aligned g s n)
    (ht : t < 3*h) (ht' : t < 3*n) : above u s t := he.high (hf.low ht) (hg.low ht')

end WittCarryAtlas.Ternary
