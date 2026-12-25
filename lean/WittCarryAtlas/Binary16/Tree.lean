import WittCarryAtlas.Binary16.Step
import WittCarryAtlas.First16.Horizon

/-! Injective encoding of branch choices, reversal and signed delay gap. -/
namespace WittCarryAtlas.Binary16
open Witt Ternary
open First16 (Word opposite mirror Reverses)

variable {w : Word} {a : ZMod 3} {d m n : ℕ}

def pick (a : ZMod 3) (b : Bool) := if b then a else -a

def code (a : ZMod 3) : List Bool → Word
  | [] => []
  | b::bs => a :: pick a b :: code (-a) bs

def finalSign (a : ZMod 3) : List Bool → ZMod 3
  | [] => a
  | _::bs => finalSign (-a) bs

def path (w : Word) (a : ZMod 3) (l : List Bool) := w ++ code a l

theorem code_length (a : ZMod 3) (l : List Bool) : (code a l).length = 2*l.length := by
  induction l generalizing a with
  | nil => rfl
  | cons b l ih => simp [code, ih]; omega

theorem path_injective (w : Word) (ha : IsSign a) :
    Function.Injective (path w a) := by
  suffices hh : Function.Injective (code a) from
    fun _ _ h => hh (List.append_cancel_left h)
  intro l
  induction l generalizing a with
  | nil => intro t h; cases t <;> simp_all [code]
  | cons b l ih =>
    intro t h
    cases t with
    | nil => simp [code] at h
    | cons b' t =>
      simp only [code, List.cons.injEq, true_and] at h
      have hp : b = b' := by
        have e := h.1
        rcases ha with rfl | rfl <;> cases b <;> cases b' <;>
          first | rfl | exact False.elim (by revert e; decide)
      rw [hp, ih (opposite ha) h.2]

theorem code_mirror (a : ZMod 3) (l : List Bool) :
    mirror (code a l) = code (-a) l := by
  induction l generalizing a with
  | nil => rfl
  | cons b l ih =>
    unfold mirror at *
    cases b <;> simp [code, pick, ih]

theorem sign_mirror (a : ZMod 3) (l : List Bool) :
    finalSign (-a) l = -finalSign a l := by
  induction l generalizing a with
  | nil => rfl
  | cons b l ih => exact ih (-a)

theorem Seed.path_seed (h : Seed w a d m) (l : List Bool) :
    Seed (path w a l) (finalSign a l) (3^l.length*d) (3^l.length*m) := by
  induction l generalizing w a d m with
  | nil => simpa [path,code,finalSign]
  | cons b l ih =>
    have hs : IsSign (pick a b) := by
      cases b
      · exact opposite h.unit
      · exact h.unit
    have ht := ih (h.step hs)
    simp only [path, List.append_assoc, List.cons_append, List.nil_append] at ht
    simp only [path,code,finalSign,List.length_cons,pow_succ,mul_assoc]
    exact ht

theorem paired (h : Seed w a d m) (g : Seed (mirror w) (-a) d n)
    (hne : m ≠ n) (l : List Bool) :
    let v := path w a l
    let b := finalSign a l
    ¬Reverses v ∧
      ((A (mirror v ++ [b])).natTrailingDegree : ℤ) -
      (A (v ++ [-b])).natTrailingDegree =
      (3:ℤ)^l.length * ((n:ℤ) - m) := by
  have hp := h.path_seed l
  have hg := g.path_seed l
  have he : path (mirror w) (-a) l = mirror (path w a l) := by
    unfold path
    rw [← code_mirror, mirror, mirror, mirror, List.map_append]
  rw [he, sign_mirror] at hg
  have hy := hg.delay
  rw [neg_neg] at hy
  constructor
  · intro rev
    have e := rev _ (opposite hp.unit)
    rw [neg_neg] at e
    have heq := hp.delay.symm.trans (e.trans hy)
    have hk : 3 ^ l.length * m = 3 ^ l.length * n := by exact_mod_cast heq
    exact hne (Nat.eq_of_mul_eq_mul_left (by positivity) hk)
  · rw [Polynomial.natTrailingDegree_eq_of_trailingDegree_eq_some hy,
        Polynomial.natTrailingDegree_eq_of_trailingDegree_eq_some hp.delay]
    push_cast
    ring

end WittCarryAtlas.Binary16
