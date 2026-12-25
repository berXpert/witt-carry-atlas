import WittCarryAtlas.Transport.Word
import WittCarryAtlas.Transfer.Gap

/-! From local auxiliary precision to finite paths of actual Witt words. -/
namespace WittCarryAtlas.Transport
open Witt Ternary Transfer

def depth (d : ℕ) : ℕ → ℕ
  | 0 => d
  | k+1 => 2 * depth d k

def delay (d m : ℕ) : ℕ → ℕ
  | 0 => m
  | k+1 => delay d m k + 4 * depth d k

def model (d m : ℕ) : Transfer.Path :=
  ⟨depth d, delay d m, fun _ => rfl, fun _ => rfl⟩

def sign (b : ZMod 3) : ℕ → ZMod 3
  | 0 => b
  | k+1 => -sign b k

def word (w : List (ZMod 3)) (b : ZMod 3) : ℕ → List (ZMod 3)
  | 0 => w
  | k+1 => word w b k ++ [0, sign b k]

def child (w : List (ZMod 3)) (b : ZMod 3) (k : ℕ) :=
  word w b k ++ [-(sign b k)]

structure Trace (w : List (ZMod 3)) (b : ZMod 3) (d m N : ℕ) : Prop where
  unit : IsSign b
  low : 2*d < m
  high : m < 4*d
  seedA : HasOrder (A w) d
  seedB : HasOrder (B w) (2*d)
  seedE : HasOrder (A (w ++ [-b])) m
  prec : ∀ i < N, Van (2*depth d i + delay d m i + 1)
    (auxC (word w b i) - A (word w b i)^3 + A (word w b i)^5)
  shift : ∀ i < N, Van (8*depth d i)
    (auxC (word w b i ++ [0]) - B (word w b i)^3)

variable {w v : List (ZMod 3)} {b c : ZMod 3} {d m n N : ℕ}

theorem Trace.orders (h : Trace w b d m N) (i : ℕ) (hi : i ≤ N) :
    HasOrder (A (word w b i)) (depth d i) ∧
    HasOrder (B (word w b i)) (2*depth d i) ∧
    HasOrder (A (child w b i)) (delay d m i) := by
  induction i with
  | zero => exact ⟨h.seedA,h.seedB,h.seedE⟩
  | succ i ih =>
    obtain ⟨ha,ht,he⟩ := ih (by omega)
    have hs (j : ℕ) : IsSign (sign b j) := by
      induction j with
      | zero => exact h.unit
      | succ j hj => rcases hj with hh | hh <;> simp [sign, hh, IsSign]
    have hl : 2*depth d i < delay d m i ∧ delay d m i < 4*depth d i :=
      (model d m).band h.low h.high i
    obtain ⟨hA,hB,hE,_⟩ := block _ (hs i) ha ht he hl.1.le hl.2 (h.prec i hi) (h.shift i hi)
    rw [child, word, sign, neg_neg, delay, depth, add_comm (delay d m i),
      show 2*(2*depth d i) = 4*depth d i by omega]
    exact ⟨hA,hB,hE⟩

/-- The signed delay difference concerns readouts, not a free model.
The two traces need only supply auxiliary precision before each step. -/
theorem actual_gap (h : Trace w b d m N) (g : Trace v c d n N) :
    ((A (child v c N)).natTrailingDegree : ℤ) - (A (child w b N)).natTrailingDegree =
      (n : ℤ) - m := by
  rw [Polynomial.natTrailingDegree_eq_of_trailingDegree_eq_some (g.orders N le_rfl).2.2,
      Polynomial.natTrailingDegree_eq_of_trailingDegree_eq_some (h.orders N le_rfl).2.2]
  exact conserved (model d m) (model d n) rfl N

end WittCarryAtlas.Transport
