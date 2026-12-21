import WittCarryAtlas.Ratios.Affine

/-! # Finite programs with the last block at the head

A block stores its branch, doubling exponent and a bit selecting the
reciprocal partner. Switching toggles this bit without increasing length.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

abbrev Block := Bool × ℕ × Bool

def Legal : List Block → ℚ → Prop
  | [], x => x = 6
  | (e,h,s)::p, x => ∃ y, Legal p y ∧ Central y ∧ allowed e h ∧
      (if s then Switch (forward e h y) ∧ x = 27 / forward e h y
       else x = forward e h y)

def Reachable (x : ℚ) := ∃ p, Legal p x

theorem Legal.toggle {p : List Block} (hl : Legal p (27/x)) (hs : Switch x) :
    ∃ q, Legal q x ∧ q.length = p.length := by
  obtain ⟨ht,he⟩ := switch_pair hs
  cases p with
  | nil => exact (ht.2.ne hl).elim
  | cons c p =>
    obtain ⟨e,h,s⟩ := c
    obtain ⟨y,hp,hy,ha,ho⟩ := hl
    refine ⟨(e,h,!s)::p,⟨y,hp,hy,ha,?_⟩,rfl⟩
    cases s
    · change 27/x = forward e h y at ho
      exact ⟨ho ▸ ht,by rw [← ho,he]⟩
    · change Switch (forward e h y) ∧ 27/x = 27/forward e h y at ho
      exact he.symm.trans (by rw [ho.2,(switch_pair ho.1).2])

theorem reachable_closed : Closed Reachable := by
  refine ⟨⟨[],rfl⟩,?_,?_⟩
  · rintro e h y ha hy ⟨p,hp⟩
    exact ⟨(e,h,false)::p,y,hp,hy,ha,rfl⟩
  · rintro x hs ⟨p,hp⟩
    obtain ⟨q,hq,_⟩ := hp.toggle hs
    exact ⟨q,hq⟩

end WittCarryAtlas.Ratios.Descent
