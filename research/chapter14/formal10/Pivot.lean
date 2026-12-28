import Scaling

namespace Chapter14.Pivot
open FixedPair Scaling

/-- Rank two certificate: the image has exactly as many elements as F₃². -/
def Plane (M : Four → Four) :=
  ∃ f : Pair → Four, (∀ p q, f p = f q → p = q) ∧
    (∀ x, ∃ p, M x = f p) ∧ (∀ p, ∃ x, M x = f p)

variable {r t : Four}

theorem transfer (hr : units r) (ht : units t) {M : Four → Four} (h : Plane M) :
    Plane (change r t M) := by
  obtain ⟨f, inj, bound, onto⟩ := h
  refine ⟨fun p => diag r (f p), ?_, ?_, ?_⟩
  · intro p q eq
    apply inj
    simpa only [undo hr] using congrArg (diag r) eq
  · intro x
    obtain ⟨p, hp⟩ := bound (diag t x)
    exact ⟨p, congrArg (diag r) hp⟩
  · intro p
    obtain ⟨x, hx⟩ := onto p
    exact ⟨diag t x, by simp only [change, undo ht, hx]⟩

/-- After ordering coordinates i,j,h,4, normalize the chosen pivot to 1.
    Zero Schur entry makes outputs 3,4 functions of outputs 1,2. -/
theorem cancelled (a b c d e : F) (zero : schur a b c d e = 0) :
    Plane (block a b c d e) := by
  refine ⟨fun p => (p, (a*p.2-c*p.1, b*p.2-d*p.1)), fun _ _ h => congrArg Prod.fst h, ?_, ?_⟩
  · intro x
    let w := block a b c d e x
    refine ⟨w.1, Prod.ext rfl ?_⟩
    have eq := elimination a b c d e x
    rw [zero] at eq
    change (w.2.1-a*w.1.2+c*w.1.1, w.2.2-b*w.1.2+d*w.1.1) = _ at eq
    simp only [Prod.mk.injEq] at eq
    change w.2 = _
    apply Prod.ext <;> dsimp <;> grind -lia -linarith only
  · intro p
    refine ⟨((0-p.2,p.1),(0,0)), ?_⟩
    apply Prod.ext <;> apply Prod.ext <;> simp only [block] <;> grind -lia -linarith only

theorem pivot (hr : units r) (ht : units t) (a b c d e : F) :
    let M := change r t (block a b c d e)
    (corrected M ≠ 0 → Injective M) ∧ (corrected M = 0 → Plane M) := by
  dsimp only
  refine ⟨(bridge hr ht a b c d e).mpr, fun z => transfer hr ht (cancelled a b c d e ?_)⟩
  apply Classical.byContradiction
  intro h
  exact (bridge hr ht a b c d e).mp ((injectivity hr ht _).mpr
    ((criterion a b c d e).mpr h)) z

/-- No edge among the first three. -/
def star (a b c : F) (x : Four) : Four :=
  ((a*x.2.2,b*x.2.2),(c*x.2.2,0-a*x.1.1-b*x.1.2-c*x.2.1))

def lastZero (M : Four → Four) :=
  (M e1).2.2 = 0 ∧ (M e2).2.2 = 0 ∧ (M e3).2.2 = 0

private theorem witnesses : ∀ a b c : F, ¬ (a = 0 ∧ b = 0 ∧ c = 0) →
    ∃ u v w : F, a*u+b*v+c*w = 1 := by decide

theorem star_plane (a b c : F) (nz : ¬ (a = 0 ∧ b = 0 ∧ c = 0)) :
    Plane (star a b c) := by
  obtain ⟨u,v,w,h⟩ := witnesses a b c nz
  refine ⟨fun p => ((a*p.1,b*p.1),(c*p.1,p.2)), ?_, ?_, ?_⟩
  · intro p q eq
    simp only [Prod.mk.injEq] at eq
    apply Prod.ext <;> grind -lia -linarith only
  · exact fun x => ⟨(x.2.2,(star a b c x).2.2), rfl⟩
  · intro p
    refine ⟨((0-u*p.2,0-v*p.2),(0-w*p.2,p.1)), ?_⟩
    apply Prod.ext <;> apply Prod.ext <;> simp only [star] <;> grind -lia -linarith only

theorem no_pivot (hr : units r) (ht : units t) (a b c : F) :
    let M := change r t (star a b c)
    (lastZero M → ∀ x, M x = ((0,0),(0,0))) ∧ (¬lastZero M → Plane M) := by
  dsimp only
  have h4 : r.2.2 ≠ 0 := hr.2.2
  have h1 : t.1.1 ≠ 0 := ht.1.1
  have h2 : t.1.2 ≠ 0 := ht.1.2
  have h3 : t.2.1 ≠ 0 := ht.2.1
  have sq : ∀ u : F, u ≠ 0 → u*u = 1 := by decide
  have s1 := sq _ h1
  have s2 := sq _ h2
  have s3 := sq _ h3
  have s4 := sq _ h4
  constructor
  · intro hz x
    simp only [lastZero, change, star, diag, scale, e1, e2, e3] at hz
    apply Prod.ext <;> apply Prod.ext <;> simp only [change, star, diag, scale] <;>
      grind -lia -linarith only
  · intro nz
    apply transfer hr ht
    apply star_plane
    rintro ⟨rfl,rfl,rfl⟩
    apply nz
    simp only [lastZero, change, star, diag, scale]
    grind -lia -linarith only

-- Post-elimination GP rows from the supplied controls.
def win (x : Four) : Four :=
  ((x.1.2,2*x.1.1+x.2.1),(x.1.2+2*x.2.2,2*x.2.1))
def loss (x : Four) : Four :=
  ((2*x.1.2+x.2.1+2*x.2.2,2*x.1.1+2*x.2.2),
   (2*x.1.1+2*x.2.2,x.1.1+2*x.1.2+x.2.1))

theorem success : corrected win = 2 ∧ Injective win := by
  have eq : win = change ((1,1),(2,1)) ones (block 0 0 1 0 1) := by
    funext x
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [win, change, diag, scale, ones, block] <;> grind -lia -linarith only
  refine ⟨by decide, ?_⟩
  rw [eq]
  exact (pivot (r := ((1,1),(2,1))) (t := ones) (by unfold units Units; decide)
    (by unfold units Units; decide) 0 0 1 0 1).1 (by decide)

theorem cancellation : (loss e3).2.2 = 1 ∧ corrected loss = 0 ∧ Plane loss := by
  have eq : loss = change ((2,1),(2,2)) ones (block 2 1 0 2 1) := by
    funext x
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [loss, change, diag, scale, ones, block] <;> grind -lia -linarith only
  refine ⟨by decide, by decide, ?_⟩
  rw [eq]
  exact (pivot (r := ((2,1),(2,2))) (t := ones) (by unfold units Units; decide)
    (by unfold units Units; decide) 2 1 0 2 1).2 (by decide)

example : Plane (change ones ones (star 0 2 1)) :=
  (no_pivot (r := ones) (t := ones) (by unfold units Units; decide)
    (by unfold units Units; decide) 0 2 1).2 (by unfold lastZero; decide)

example : ∀ x, change ones ones (star 0 0 0) x = ((0,0),(0,0)) :=
  (no_pivot (r := ones) (t := ones) (by unfold units Units; decide)
    (by unfold units Units; decide) 0 0 0).1 (by unfold lastZero; decide)

#print axioms pivot
#print axioms no_pivot
#print axioms success
#print axioms cancellation

end Chapter14.Pivot
