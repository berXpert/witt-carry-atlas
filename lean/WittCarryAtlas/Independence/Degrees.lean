import WittCarryAtlas.Witt.Experiment
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Tactic.Linarith

/-! An injective degree schedule for the Chapter 16 digit transform. -/
noncomputable section

namespace WittCarryAtlas.Independence

abbrev Digits (p n : ℕ) := Fin n → ZMod p

variable {p n : ℕ} [hp : Fact p.Prime]

/-- The empty monomial always has loss 1. A nonempty one carries
the previous loss forward and adds the final exponent's weight. -/
def loss (p : ℕ) [Fact p.Prime] : (n : ℕ) → Digits p n → ℕ
  | 0, _ => 1
  | n+1, a =>
    if a = 0 then 1 else
      loss p n (fun i => a i.castSucc) + (p-1) +
        (a (Fin.last n)).val * (p^(n+1)-1)

theorem loss_bounds (a : Digits p n) :
    1 ≤ loss p n a ∧ loss p n a + p ≤ p^(n+1) + 1 := by
  have hp2 := hp.out.two_le
  induction n with
  | zero => simp [loss, Nat.add_comm]
  | succ n ih =>
    have hpow := Nat.one_lt_pow (show n+1 ≠ 0 by omega) hp.out.one_lt
    have hnext := Nat.one_lt_pow (show n+1+1 ≠ 0 by omega) hp.out.one_lt
    rw [loss]
    split
    · have hle : p ≤ p^(n+1+1) := by
        rw [pow_succ]
        exact Nat.le_mul_of_pos_left p (by omega)
      omega
    · obtain ⟨lo, hi⟩ := ih (fun i => a i.castSucc)
      have hb := ZMod.val_lt (a (Fin.last n))
      have hmul := Nat.mul_le_mul_right (p^(n+1)-1)
        (show (a (Fin.last n)).val ≤ p-1 by omega)
      constructor
      · omega
      · rw [pow_succ p (n+1)]
        have he : (p-1)*(p^(n+1)-1) + p + p^(n+1) = p^(n+1)*p + 1 := by
          have u : p - 1 + 1 = p := by omega
          have v : p^(n+1) - 1 + 1 = p^(n+1) := by omega
          nlinarith
        omega

private theorem block_lt {x y b c : ℕ}
    (hx : x+p ≤ p^(n+1)+1) (hy : 1 ≤ y) (h : b < c) :
    x + (p-1) + b*(p^(n+1)-1) < y + (p-1) + c*(p^(n+1)-1) := by
  have hm := Nat.mul_le_mul_right (p^(n+1)-1) (show b+1 ≤ c from h)
  rw [Nat.succ_mul] at hm
  have hp2 := hp.out.two_le
  omega

theorem loss_injective (p : ℕ) [hp : Fact p.Prime] (n : ℕ) :
    Function.Injective (loss p n) := by
  have hp2 := hp.out.two_le
  induction n with
  | zero =>
    intro a b _
    funext i
    exact Fin.elim0 i
  | succ n ih =>
    intro a b h
    obtain ⟨al, au⟩ := loss_bounds (p := p) (n := n) (fun i => a i.castSucc)
    obtain ⟨bl, bu⟩ := loss_bounds (p := p) (n := n) (fun i => b i.castSucc)
    rw [loss, loss] at h
    split at h <;> split at h
    · exact ‹a = 0›.trans ‹b = 0›.symm
    · omega
    · omega
    · have hv : (a (Fin.last n)).val = (b (Fin.last n)).val := by
        rcases lt_trichotomy (a (Fin.last n)).val (b (Fin.last n)).val with l | e | g
        · exact False.elim ((block_lt au bl l).ne h)
        · exact e
        · exact False.elim ((block_lt bu al g).ne h.symm)
      rw [hv] at h
      have hi := ih (show loss p n (fun i => a i.castSucc) =
          loss p n (fun i => b i.castSucc) by omega)
      funext i
      refine Fin.lastCases ?_ (fun j => congrFun hi j) i
      exact ZMod.val_injective p hv

def top (a : Digits p n) : ℕ := p^(n+1) - loss p n a

theorem top_injective : Function.Injective (top (p := p) (n := n)) := by
  intro a b h
  have ha := (loss_bounds a).2
  have hb := (loss_bounds b).2
  have hp2 := hp.out.two_le
  apply loss_injective p n
  unfold top at h
  omega

end WittCarryAtlas.Independence
