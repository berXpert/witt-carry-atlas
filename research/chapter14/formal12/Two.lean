import Pivot

namespace Chapter14.Two
open FixedPair Pivot

def observed (M : Four → Four) (p : Pair) := M (p,(0,0))
def line (T : Pair → Four) :=
  ∃ f : F → Four, (∀ p q, f p = f q → p = q) ∧
    (∀ x, ∃ p, T x = f p) ∧ (∀ p, ∃ x, T x = f p)

private theorem unit : ∀ x : F, x ≠ 0 → x*x = 1 := by decide
private theorem dual : ∀ a b : F, a ≠ 0 ∨ b ≠ 0 → ∃ x y : F, a*x+b*y = 1 := by decide

/-- Nondegenerate observed pair in normalized coordinates: a=t=2. -/
theorem leading (a b c d : F) :
    let M := block a b c d
    let e := a*d-b*c
    (∀ i j, observed (M i) = observed (M j)) ∧
    (∀ i x y, observed (M i) x = observed (M i) y → x = y) ∧
    Plane (M e) ∧ Injective (M (e+1)) := by
  dsimp only
  refine ⟨?_, ?_, cancelled _ _ _ _ _ ?_, (criterion _ _ _ _ _).mpr ?_⟩
  · intro i j
    funext x
    apply Prod.ext <;> apply Prod.ext <;> simp only [observed, block] <;> grind -lia -linarith only
  · intro i x y eq
    simp only [observed, block, Prod.mk.injEq] at eq
    apply Prod.ext <;> grind -lia -linarith only
  · unfold schur
    grind -lia -linarith only
  · unfold schur
    grind -lia -linarith only

/-- Zero observed square. The cross block has rows (a,b),(c,d). -/
def cross (a b c d e : F) (v : Four) : Four :=
  let ((x,y),(z,t)) := v
  ((a*z+b*t,c*z+d*t),(0-a*x-c*y+e*t,0-b*x-d*y-e*z))

theorem same (a b c d i j : F) :
    observed (cross a b c d i) = observed (cross a b c d j) := by
  funext x
  apply Prod.ext <;> apply Prod.ext <;> simp only [cross, observed] <;> grind -lia -linarith only

/-- Cross rank two forces full rank, whatever the missing mutual entry. -/
theorem independent (a b c d e : F) (nz : a*d-b*c ≠ 0) :
    Injective (cross a b c d e) := by
  have h := unit _ nz
  intro x y eq
  simp only [cross, Prod.mk.injEq] at eq
  apply Prod.ext <;> apply Prod.ext <;> grind -lia -linarith only

/-- A rank-one cross block is a nonzero outer product. -/
theorem dependent (r s a b : F) (rs : r ≠ 0 ∨ s ≠ 0) (ab : a ≠ 0 ∨ b ≠ 0) :
    let M := cross (r*a) (r*b) (s*a) (s*b)
    (∀ e, line (observed (M e))) ∧ (∀ e, Plane (M e)) := by
  obtain ⟨i,j,hij⟩ := dual _ _ rs
  obtain ⟨u,v,huv⟩ := dual _ _ ab
  dsimp only
  constructor
  · intro e
    refine ⟨fun p => ((0,0),(0-a*p,0-b*p)), ?_, ?_, ?_⟩
    · intro p q eq
      simp only [Prod.mk.injEq] at eq
      grind -lia -linarith only
    · intro x
      refine ⟨r*x.1+s*x.2, ?_⟩
      apply Prod.ext <;> apply Prod.ext <;> simp only [observed, cross] <;> grind -lia -linarith only
    · intro p
      refine ⟨(i*p,j*p), ?_⟩
      apply Prod.ext <;> apply Prod.ext <;> simp only [observed, cross] <;> grind -lia -linarith only
  · intro e
    by_cases he : e = 0
    · subst e
      refine ⟨fun p => ((r*p.1,s*p.1),(0-a*p.2,0-b*p.2)), ?_, ?_, ?_⟩
      · intro p q eq
        simp only [Prod.mk.injEq] at eq
        apply Prod.ext <;> grind -lia -linarith only
      · intro x
        refine ⟨(a*x.2.1+b*x.2.2,r*x.1.1+s*x.1.2), ?_⟩
        apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only
      · intro p
        refine ⟨((i*p.2,j*p.2),(u*p.1,v*p.1)), ?_⟩
        apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only
    · have sq := unit _ he
      refine ⟨fun p => ((r*e*(b*p.1-a*p.2),s*e*(b*p.1-a*p.2)),p),
        fun _ _ h => congrArg Prod.snd h, ?_, ?_⟩
      · intro x
        refine ⟨(cross (r*a) (r*b) (s*a) (s*b) e x).2, ?_⟩
        apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only
      · intro p
        refine ⟨((0,0),(0-e*p.2,e*p.1)), ?_⟩
        apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only

theorem unseen :
    (∀ x, cross 0 0 0 0 0 x = ((0,0),(0,0))) ∧
    (∀ e, e ≠ 0 → Plane (cross 0 0 0 0 e)) := by
  constructor
  · intro x
    apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only
  · intro e he
    have sq := unit _ he
    refine ⟨fun p => ((0,0),p), fun _ _ h => congrArg Prod.snd h, ?_, ?_⟩
    · intro x
      refine ⟨(cross 0 0 0 0 e x).2, ?_⟩
      apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only
    · intro p
      refine ⟨((0,0),(0-e*p.2,e*p.1)), ?_⟩
      apply Prod.ext <;> apply Prod.ext <;> simp only [cross] <;> grind -lia -linarith only

/- The outer-product case exhausts all nonzero singular cross blocks. -/
set_option maxHeartbeats 1200000 in
theorem factor : ∀ a b c d : F, a*d-b*c = 0 →
    ¬ (a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0) →
    ∃ r s u v : F, (r ≠ 0 ∨ s ≠ 0) ∧ (u ≠ 0 ∨ v ≠ 0) ∧
      r*u = a ∧ r*v = b ∧ s*u = c ∧ s*v = d := by decide

theorem determined : ∀ e, Plane (cross 1 2 2 1 e) :=
  (dependent 1 2 1 2 (by decide) (by decide)).2

theorem full : ∀ e, Injective (cross 1 0 0 1 e) :=
  fun e => independent 1 0 0 1 e (by decide)

theorem ambiguous :
    observed (block 1 0 0 1 1) = observed (block 1 0 0 1 2) ∧
    Plane (block 1 0 0 1 1) ∧ Injective (block 1 0 0 1 2) :=
  ⟨(leading 1 0 0 1).1 1 2, (leading 1 0 0 1).2.2⟩

#print axioms leading
#print axioms independent
#print axioms dependent
#print axioms unseen
#print axioms factor
#print axioms determined
#print axioms full
#print axioms ambiguous

end Chapter14.Two
