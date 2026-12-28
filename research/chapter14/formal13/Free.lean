import Two

namespace Chapter14.Free
open FixedPair Scaling Pivot Two

/-- Upper entries 12,13,14,23,24,34. -/
structure Upper where
  p : F
  a : F
  b : F
  c : F
  d : F
  e : F

def act (m : Upper) (v : Four) : Four :=
  let ((x,y),(z,t)) := v
  ((m.p*y+m.a*z+m.b*t,0-m.p*x+m.c*z+m.d*t),
   (0-m.a*x-m.c*y+m.e*t,0-m.b*x-m.d*y-m.e*z))

def Zero (M : Four → Four) := ∀ x, M x = ((0,0),(0,0))

private theorem leading_zero (a b c d e : F) :
    act ⟨0,a,b,c,d,e⟩ = cross a b c d e := by
  funext v
  apply Prod.ext <;> apply Prod.ext <;> simp only [act, cross] <;> grind -lia -linarith only

/-- Every free alternating four-by-four block has rank 0, 2 or 4. -/
theorem classify (m : Upper) :
    Zero (act m) ∨ Plane (act m) ∨ Injective (act m) := by
  rcases m with ⟨p,a,b,c,d,e⟩
  by_cases hp : p = 0
  · subst p
    rw [leading_zero]
    by_cases det : a*d-b*c = 0
    · by_cases empty : a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0
      · obtain ⟨rfl,rfl,rfl,rfl⟩ := empty
        by_cases he : e = 0
        · subst e
          exact .inl unseen.1
        · exact .inr (.inl (unseen.2 e he))
      · obtain ⟨r,s,u,v,rs,uv,rfl,rfl,rfl,rfl⟩ := factor a b c d det empty
        exact .inr (.inl ((dependent r s u v rs uv).2 e))
    · exact .inr (.inr (independent a b c d e det))
  · have sq : p*p = 1 := (show ∀ z : F, z ≠ 0 → z*z = 1 by decide) p hp
    let r : Four := ((p,p),(p,p))
    have hr : units r := ⟨⟨hp,hp⟩,⟨hp,hp⟩⟩
    have ht : units ones := by unfold units Units; decide
    have norm : act ⟨p,a,b,c,d,e⟩ =
        change r ones (block (p*a) (p*b) (p*c) (p*d) (p*e)) := by
      funext x
      apply Prod.ext <;> apply Prod.ext <;>
        simp only [act, change, r, diag, scale, ones, block] <;> grind -lia -linarith only
    rw [norm]
    have h := pivot hr ht (p*a) (p*b) (p*c) (p*d) (p*e)
    by_cases hz : corrected (change r ones (block (p*a) (p*b) (p*c) (p*d) (p*e))) = 0
    · exact .inr (.inl (h.2 hz))
    · exact .inr (.inr (h.1 hz))

def hard : Upper := ⟨1,1,1,1,1,1⟩

private theorem normalized (a b c d e : F) : act ⟨1,a,b,c,d,e⟩ = block a b c d e := by
  funext x
  apply Prod.ext <;> apply Prod.ext <;> simp only [act, block] <;> grind -lia -linarith only

theorem hard_full : Injective (act hard) := by
  rw [hard, normalized, criterion]
  decide

theorem attain :
    Zero (act ⟨0,0,0,0,0,0⟩) ∧ Plane (act ⟨0,0,0,0,0,1⟩) ∧ Injective (act hard) := by
  rw [leading_zero, leading_zero]
  exact ⟨unseen.1, unseen.2 1 (by decide), hard_full⟩

def basis : Fin 4 → Four
  | 0 => e1
  | 1 => e2
  | 2 => e3
  | 3 => ((0,0),(0,1))

def col (m : Upper) (i : Fin 4) := act m (basis i)

/-- The first three columns expose all six parameters. -/
theorem three (m n : Upper) (h0 : col m 0 = col n 0) (h1 : col m 1 = col n 1)
    (h2 : col m 2 = col n 2) : m = n := by
  cases m
  cases n
  simp only [col, basis, act, e1, e2, e3, Prod.mk.injEq] at h0 h1 h2
  grind -lia -linarith only

/-- Change one edge of the all-ones upper triangle to kill the Pfaffian. -/
def rival : Fin 6 → Upper
  | 0 => ⟨0,1,1,1,1,1⟩
  | 1 => ⟨1,2,1,1,1,1⟩
  | 2 => ⟨1,1,0,1,1,1⟩
  | 3 => ⟨1,1,1,0,1,1⟩
  | 4 => ⟨1,1,1,1,2,1⟩
  | 5 => ⟨1,1,1,1,1,0⟩

theorem rival_plane (k : Fin 6) : Plane (act (rival k)) := by
  match k with
  | 0 =>
    rw [rival, leading_zero]
    exact (dependent 1 1 1 1 (by decide) (by decide)).2 1
  | 1 | 2 | 3 | 4 | 5 =>
    rw [rival, normalized]
    exact cancelled _ _ _ _ _ (by decide)

set_option maxHeartbeats 1000000 in
theorem collision : ∀ i j : Fin 4, ∃ k : Fin 6,
    col hard i = col (rival k) i ∧ col hard j = col (rival k) j := by decide

def transcript (i : Fin 4) (next : Four → Fin 4) (m : Upper) :=
  (col m i, col m (next (col m i)))

theorem adaptive (i : Fin 4) (next : Four → Fin 4) :
    ∃ n, Plane (act n) ∧ transcript i next hard = transcript i next n := by
  obtain ⟨k,h1,h2⟩ := collision i (next (col hard i))
  refine ⟨rival k, rival_plane k, ?_⟩
  unfold transcript
  rw [← h1, h2]

private def kernel (k : Fin 6) : Four :=
  if k = 0 then ((1,2),(0,0)) else (((rival k).c,0-(rival k).a),(1,0))

theorem rival_singular (k : Fin 6) : ¬ Injective (act (rival k)) := by
  let z : Four := ((0,0),(0,0))
  have witnesses : ∀ j, kernel j ≠ z ∧ act (rival j) (kernel j) = act (rival j) z := by
    decide +revert
  intro inj
  exact (witnesses k).1 (inj _ _ (witnesses k).2)

/-- Even a decision procedure that can change its second query after
    the first answer cannot always decide whether the block has full rank. -/
theorem no_decider (i : Fin 4) (next : Four → Fin 4) (answer : Four × Four → Bool) :
    ¬ ∀ m, answer (transcript i next m) = true ↔ Injective (act m) := by
  intro correct
  obtain ⟨k,h1,h2⟩ := collision i (next (col hard i))
  have eq : transcript i next hard = transcript i next (rival k) := by
    unfold transcript
    rw [← h1, h2]
  have yes := (correct hard).mpr hard_full
  rw [eq] at yes
  exact rival_singular k ((correct _).mp yes)

#print axioms classify
#print axioms attain
#print axioms three
#print axioms collision
#print axioms adaptive
#print axioms no_decider

end Chapter14.Free
