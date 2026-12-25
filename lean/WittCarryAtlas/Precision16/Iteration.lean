import WittCarryAtlas.Precision16.Windows

/-! Reduction of conservation to two local scalar-to-ghost comparisons. -/
namespace WittCarryAtlas.Transport
open Witt Ternary

/-- Two outstanding comparisons. Neither field assumes preservation of the
corrected term or iteration of the order recurrence. -/
structure GhostBridge : Prop where
  shift : ∀ (w : List (ZMod 3)) (d : ℕ), Windows w d →
    HasOrder (A w) d → HasOrder (B w) (2*d) →
    Van (8*d) (auxC (w ++ [0]) - B w^3)
  residue : ∀ (w : List (ZMod 3)) (b : ZMod 3) (d : ℕ),
    IsSign b → Windows w d → HasOrder (A w) d → HasOrder (B w) (2*d) →
    HasOrder (A (w ++ [0,b])) (2*d) → HasOrder (B (w ++ [0,b])) (4*d) →
    Residue w b d

structure Seed (w : List (ZMod 3)) (b : ZMod 3) (d m : ℕ) : Prop where
  unit : IsSign b
  low : 2*d < m
  high : m < 4*d
  seedA : HasOrder (A w) d
  seedB : HasOrder (B w) (2*d)
  seedE : HasOrder (A (w ++ [-b])) m
  windows : Windows w d
  correct : Correct w d m

variable {w v : List (ZMod 3)} {b c : ZMod 3} {d m n : ℕ}

theorem Seed.step (h : Seed w b d m) (g : GhostBridge) :
    Seed (w++[0,b]) (-b) (2*d) (m+4*d) := by
  have lo := h.low
  have hi := h.high
  have hz := g.shift w d h.windows h.seedA h.seedB
  obtain ⟨ha,ht,he,_⟩ := block w h.unit h.seedA h.seedB h.seedE lo.le hi h.correct hz
  have hr := g.residue w b d h.unit h.windows h.seedA h.seedB ha ht
  have hc := corrected_return w h.unit h.seedA h.seedB lo.le h.correct hr
  refine ⟨?_, by omega, by omega, ha, ?_, ?_, ?_, ?_⟩
  · rcases h.unit with hh | hh <;> simp [hh, IsSign]
  · rwa [show 2*(2*d) = 4*d by omega]
  · rwa [neg_neg, add_comm m]
  · exact h.windows.step h.unit h.seedA h.seedB (by omega)
  · exact hc.lower (by omega)

theorem Seed.iterate (h : Seed w b d m) (g : GhostBridge) (i : ℕ) :
    Seed (word w b i) (sign b i) (depth d i) (delay d m i) := by
  induction i with
  | zero => exact h
  | succ i ih => exact ih.step g

theorem Seed.trace (h : Seed w b d m) (g : GhostBridge) (N : ℕ) :
    Trace w b d m N := by
  refine ⟨h.unit,h.low,h.high,h.seedA,h.seedB,h.seedE,?_,?_⟩
  · exact fun i _ => (h.iterate g i).correct
  · intro i _
    have hi := h.iterate g i
    exact g.shift _ _ hi.windows hi.seedA hi.seedB

theorem seed_gap (g : GhostBridge) (h : Seed w b d m) (k : Seed v c d n) (N : ℕ) :
    ((A (child v c N)).natTrailingDegree : ℤ) - (A (child w b N)).natTrailingDegree =
      (n : ℤ) - m :=
  actual_gap (h.trace g N) (k.trace g N)

end WittCarryAtlas.Transport
