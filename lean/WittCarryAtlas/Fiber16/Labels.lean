import WittCarryAtlas.Fiber16.Decode

/-! Ordered child orders, the delayed sign, and the tie indicator. -/
namespace WittCarryAtlas.Fiber16

abbrev Pair := Nat × Nat

inductive Sign where
  | neither
  | plus
  | minus
deriving DecidableEq, Inhabited

/-- First coordinate is the order for the positive child. -/
def sign (q : Pair) : Sign :=
  if q.2 < q.1 then .plus else if q.1 < q.2 then .minus else .neither

def tie (q : Pair) : Bool := decide (q.1 ≠ q.2)

theorem tie_sign (q : Pair) : tie q = decide (sign q ≠ .neither) := by
  unfold sign tie
  split
  · simp [show q.1 ≠ q.2 by omega]
  · split
    · simp [show q.1 ≠ q.2 by omega]
    · simp [show q.1 = q.2 by omega]

variable {W O : Type} {obs : W → O} {pair : W → Pair}

theorem pair_sign (h : Recovers obs pair) : Recovers obs (sign ∘ pair) :=
  h.map sign

theorem sign_tie (h : Recovers obs (sign ∘ pair)) : Recovers obs (tie ∘ pair) := by
  have e : tie = (fun s : Sign => decide (s ≠ .neither)) ∘ sign := funext tie_sign
  rw [e]
  exact h.map (fun s => decide (s ≠ .neither))

theorem word_pair (h : Recovers obs id) : Recovers obs pair := h.map pair

/-- The labels form a strict hierarchy even with just two possible inputs. -/
theorem tie_without_sign :
    ∃ q : Bool → Pair, Recovers (fun _ : Bool => ()) (tie ∘ q) ∧
      ¬Recovers (fun _ : Bool => ()) (sign ∘ q) := by
  let q : Bool → Pair := fun b => if b then (2,1) else (1,2)
  refine ⟨q,⟨fun _ => true,by intro b; cases b <;> decide⟩,?_⟩
  exact collision (x:=true) (y:=false) rfl (by decide)

theorem sign_without_pair :
    ∃ q : Bool → Pair, Recovers (fun _ : Bool => ()) (sign ∘ q) ∧
      ¬Recovers (fun _ : Bool => ()) q := by
  let q : Bool → Pair := fun b => if b then (2,1) else (3,1)
  refine ⟨q,⟨fun _ => .plus,by intro b; cases b <;> decide⟩,?_⟩
  exact collision (x:=true) (y:=false) rfl (by decide)

theorem pair_without_word :
    Recovers (fun _ : Bool => ()) (fun _ => ((2,1) : Pair)) ∧
      ¬Recovers (fun _ : Bool => ()) id := by
  exact ⟨⟨fun _ => (2,1),fun _ => rfl⟩,collision (x:=true) (y:=false) rfl (by decide)⟩

/-- This model records each child's order capped at N. -/
def cap (N : Nat) (q : Pair) : Pair := (min q.1 N,min q.2 N)

theorem visible {N : Nat} {q : Pair} (h : min q.1 q.2 < N) :
    sign (cap N q) = sign q := by
  simp only [sign,cap]
  by_cases h₁ : q.2 < q.1
  · rw [if_pos (by omega),if_pos h₁]
  · rw [if_neg (by omega),if_neg h₁]
    by_cases h₂ : q.1 < q.2
    · rw [if_pos (by omega),if_pos h₂]
    · rw [if_neg (by omega),if_neg h₂]

theorem cap_recovers {N : Nat} (h : ∀ w, min (pair w).1 (pair w).2 < N) :
    Recovers (cap N ∘ pair) (sign ∘ pair) :=
  ⟨sign,fun w => visible (h w)⟩

theorem hidden (N : Nat) :
    ¬Recovers (cap N) tie ∧ ¬Recovers (cap N) sign ∧ ¬Recovers (cap N) id := by
  have ht : ¬Recovers (cap N) tie := by
    apply collision (x:=(N,N)) (y:=(N+1,N))
    · simp [cap]
    · simp [tie]
  have hs : ¬Recovers (cap N) sign := fun h => ht (sign_tie (pair:=id) h)
  exact ⟨ht,hs,fun h => hs (h.map sign)⟩

/-- The only potentially ambiguous sign fiber is the doubly censored one. -/
theorem censored_iff {A : Type} [Inhabited A] (N : Nat) (pair : W → Pair) (f : Sign → A) :
    Recovers (cap N ∘ pair) (fun w => f (sign (pair w))) ↔
      ∀ x y, N ≤ min (pair x).1 (pair x).2 → N ≤ min (pair y).1 (pair y).2 →
        f (sign (pair x)) = f (sign (pair y)) := by
  rw [fibers]
  constructor
  · intro h x y hx hy
    apply h x y
    simp only [Function.comp_apply,cap,Prod.mk.injEq]
    omega
  · intro h x y e
    simp only [Function.comp_apply,cap,Prod.mk.injEq] at e
    by_cases hx : N ≤ min (pair x).1 (pair x).2
    · exact h x y hx (by omega)
    have cx : cap N (pair x) = cap N (pair y) := Prod.ext e.1 e.2
    change f (sign (pair x)) = f (sign (pair y))
    rw [← visible (N:=N) (q:=pair x) (by omega),cx,visible (by omega)]

end WittCarryAtlas.Fiber16
