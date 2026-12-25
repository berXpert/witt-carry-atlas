import WittCarryAtlas.First16.Skip
import Mathlib.Data.List.Induction

/-! Every prescribed odd horizon, conditional on the amplification inputs. -/
namespace WittCarryAtlas.First16
open Witt Ternary

def mirror (z : Word) : Word := z.map (fun x => -x)

def Reverses (z : Word) : Prop :=
  ∀ s : ZMod 3, IsSign s →
    (A (z ++ [s])).trailingDegree = (A (mirror z ++ [-s])).trailingDegree

def Clean (z : Word) : Prop := ∀ u t : Word, u ++ t = z → Reverses u

def FirstFailure (z : Word) : Prop :=
  ¬Reverses z ∧ ∀ u t : Word, u ++ t = z → t ≠ [] → Reverses u

variable {z : Word} {c : ZMod 3} {r m n : ℕ}

theorem Clean.proper (h : Clean z) (s : ZMod 3) (u t : Word)
    (e : u ++ t = z ++ [s]) (ht : t ≠ []) : Reverses u := by
  induction t using List.reverseRecOn with
  | nil => exact False.elim (ht rfl)
  | append_singleton t b _ =>
    have he := congrArg List.dropLast e
    rw [← List.append_assoc] at he
    apply h u t
    simpa using he

theorem Clean.extend (h : Clean z) (s : ZMod 3) (he : Reverses (z ++ [s])) :
    Clean (z ++ [s]) := by
  intro u t e
  by_cases ht : t = []
  · rw [ht, List.append_nil] at e
    exact e.symm ▸ he
  exact h.proper s u t e ht

theorem mirrored (z : Word) (s : ZMod 3) :
    mirror (z ++ [s]) = mirror z ++ [-s] := by simp [mirror]

theorem regular (h : Local z c r m) (g : Local (mirror z) (-c) r n) :
    Reverses z := by
  intro s hs
  exact (h.children hs).trans (g.children (opposite hs)).symm

theorem safe_skip (h : Local z c r m) (g : Local (mirror z) (-c) r n) :
    Reverses (z ++ [-c]) := by
  intro s hs
  rw [mirrored]
  have hd : s = c ∨ s = -c := by
    rcases h.unit with hc|hc <;> rcases hs with he|he <;> rw [hc, he] <;> decide
  rcases hd with rfl|rfl
  · exact h.keep.2.trans g.keep.2.symm
  · exact h.skipped.trans g.skipped.symm

theorem fail_exit (h : Local z c r m) (g : Local (mirror z) (-c) r n)
    (hne : m ≠ n) (hz : Clean z) : FirstFailure (z ++ [c]) := by
  refine ⟨?_, hz.proper c⟩
  intro e
  have he := e (-c) (opposite h.unit)
  rw [mirrored] at he
  apply hne
  exact_mod_cast (h.delay.symm.trans (he.trans g.delay))

def current (c : ZMod 3) : ℕ → ZMod 3
  | 0 => c
  | i+1 => -current c i

def stage (z : Word) (c : ZMod 3) : ℕ → Word
  | 0 => z
  | i+1 => (stage z c i ++ [-current c i]) ++ [current c i]

def target (z : Word) (c : ZMod 3) (k : ℕ) : Word := stage z c k ++ [current c k]

theorem horizon_length (z : Word) (c : ZMod 3) (k : ℕ) :
    (target z c k).length = z.length + (2*k+1) := by
  have hs (j : ℕ) : (stage z c j).length = z.length + 2*j := by
    induction j with
    | zero => simp [stage]
    | succ j ih => simp [stage, ih]; omega
  simp [target, hs, Nat.add_assoc]

theorem first_at (hz : Clean z) (k : ℕ)
    (H : ∀ i ≤ k, ∃ r m n, Local (stage z c i) (current c i) r m ∧
      Local (mirror (stage z c i)) (-current c i) r n)
    (D : ∃ r m n, Local (stage z c k) (current c k) r m ∧
      Local (mirror (stage z c k)) (-current c k) r n ∧ m ≠ n) :
    FirstFailure (target z c k) := by
  have hc (i : ℕ) (hi : i ≤ k) : Clean (stage z c i) := by
    induction i with
    | zero => exact hz
    | succ i ih =>
      obtain ⟨_,_,_,h,g⟩ := H i (by omega)
      obtain ⟨_,_,_,h',g'⟩ := H (i+1) hi
      exact ((ih (by omega)).extend _ (safe_skip h g)).extend _ (regular h' g')
  obtain ⟨_,_,_,h,g,he⟩ := D
  exact fail_exit h g he (hc k le_rfl)

/-- The amplification map is strictly increasing even across the kink. -/
theorem delay_strict (d : ℕ) :
    StrictMono (fun u : ℕ => min (3*u) (16*d+u)) := by
  intro a b hab
  dsimp
  omega

def amp (r m : ℕ) : ℕ → ℕ
  | 0 => m
  | i+1 => min (3*amp r m i) (16*(r*3^i)+amp r m i)

theorem amp_ne (r : ℕ) (hne : m ≠ n) (i : ℕ) : amp r m i ≠ amp r n i := by
  induction i with
  | zero => exact hne
  | succ i ih => exact fun e => ih ((delay_strict (r*3^i)).injective e)

theorem first_from_recurrence (hz : Clean z) (hne : m ≠ n) (k : ℕ)
    (H : ∀ i ≤ k, Local (stage z c i) (current c i) (r*3^i) (amp r m i) ∧
      Local (mirror (stage z c i)) (-current c i) (r*3^i) (amp r n i)) :
    FirstFailure (target z c k) ∧
    (target z c k).length = z.length + (2*k+1) ∧
    HasOrder (B (target z c k)) (6*(r*3^k)) ∧
    HasOrder (A (target z c k ++ [current c k])) (6*(r*3^k)) ∧
    HasOrder (A (target z c k ++ [-current c k])) (amp r m k) ∧
    HasOrder (A (mirror (target z c k) ++ [-(-current c k)])) (amp r n k) := by
  obtain ⟨h,g⟩ := H k le_rfl
  have hfirst := first_at (c := c) hz k (fun i hi => ⟨_,_,_,H i hi⟩)
    ⟨_,_,_,h,g,amp_ne r hne k⟩
  refine ⟨hfirst,horizon_length _ _ _,h.exit.1,h.exit.2,h.delay,?_⟩
  rw [target,mirrored]
  exact g.delay

end WittCarryAtlas.First16
