import Std

/-!
A finite lower bound on memory for continuation of a digit prefix.
Decimal literals display the original ternary strings. The context (e.g.
seed, beta and h) and continuation table are hypotheses of the theorem.
-/

namespace WittCarryAtlas.Memory17

def signature (v : Nat → Nat → Bool) (p : Nat) : Bool × Bool × Bool :=
  (v p 2212, v p 2121, v p 2122)

def Table (v : Nat → Nat → Bool) : Prop :=
  signature v 1202122112 = (false,false,false) ∧
  signature v 1202112211 = (true,false,false) ∧
  signature v 1202221212 = (false,true,true) ∧
  signature v 1202221111 = (false,false,true)

def Same {C : Type} (ctx : Nat → C) : Prop :=
  ctx 1202122112 = ctx 1202112211 ∧
  ctx 1202122112 = ctx 1202221212 ∧
  ctx 1202122112 = ctx 1202221111

theorem pigeonhole : ∀ a b c d : Fin 3,
    a = b ∨ a = c ∨ a = d ∨ b = c ∨ b = d ∨ c = d := by decide

/-- A suffix decoder can use the whole suffix, as well as the context
and one further trit of prefix memory. It still cannot realize this table. -/
theorem no_extra_trit {C : Type} {v : Nat → Nat → Bool} {ctx : Nat → C}
    (ht : Table v) (hc : Same ctx) (state : Nat → Fin 3)
    (decode : C → Fin 3 → Nat → Bool) :
    ¬ (∀ p, p ∈ [1202122112,1202112211,1202221212,1202221111] →
      signature v p =
      signature (fun i s => decode (ctx i) (state i) s) p) := by
  intro predicted
  obtain ⟨va,vb,vc,vd⟩ := ht
  obtain ⟨ab,ac,ad⟩ := hc
  rw [predicted 1202122112 (by decide)] at va
  rw [predicted 1202112211 (by decide)] at vb
  rw [predicted 1202221212 (by decide)] at vc
  rw [predicted 1202221111 (by decide)] at vd
  simp only [signature, ← ab, ← ac, ← ad] at va vb vc vd
  rcases pigeonhole (state 1202122112) (state 1202112211)
    (state 1202221212) (state 1202221111) with e | e | e | e | e | e
  all_goals
    simp only [e, Prod.mk.injEq] at va vb vc vd
    grind

/-- Compute (four-digit seed, beta, h) on ten-digit prefixes. -/
def seedState (p : Nat) : Nat × Fin 3 × Fin 3 :=
  let seed := p / 1000000
  let b : Fin 3 := Fin.ofNat 3 (seed % 10)
  let digit := fun (m : Nat) => Fin.ofNat 3 (p / m % 10)
  let acc := [10000,100,1].foldl (fun (a : Fin 3 × Fin 3) m =>
    let x := digit (10*m)
    let y := digit m
    let r := a.1 - x
    (r, a.2 - b*r*(x-y*r*r))) (b, 0)
  (seed, acc)

theorem common_context : Same seedState := by unfold Same; decide

theorem common_value : seedState 1202122112 = (1202,1,0) := by decide

theorem no_third_trit {v : Nat → Nat → Bool} (ht : Table v)
    (state : Nat → Fin 3) (decode : (Nat × Fin 3 × Fin 3) → Fin 3 → Nat → Bool) :
    ¬ (∀ p, p ∈ [1202122112,1202112211,1202221212,1202221111] →
      signature v p = signature (fun i s => decode (seedState i) (state i) s) p) :=
  no_extra_trit ht common_context state decode

end WittCarryAtlas.Memory17
