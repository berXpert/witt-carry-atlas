import WittCarryAtlas.Companion16.Signed

/-! Consequences of a signed first difference, independent of its origin. -/
namespace WittCarryAtlas.Companion16
open Descent16

variable {D G : Series} {d g n : Nat} {c : F}

structure Separation (D G : Series) (d g n : Nat) (c : F) : Prop where
  first : Order D d
  second : Order G g
  gap : Head (sub G D) n c
  unit : c ≠ 0

theorem from_stem {a f x j u P : Series} {m : Nat}
    (hs : Stem a f m) (w : Window a f x j u m)
    (br : Branches j x D P G m (f (2*m))) (hd : Order D d) (hg : Order G g) :
    Separation D G d g (7*m) (a m) := ⟨hd,hg,signed hs w br,hs.first.2⟩

theorem Separation.depth (h : Separation D G d g n c) :
    (d < n ∨ g < n → d = g) ∧ (n < d → g = n) ∧ (n < g → d = n) := by
  have eq (i : Nat) (lt : i < n) : G i = D i :=
    (show ∀ x y : F, x-y = 0 → x=y by decide) _ _ (h.gap.1 i lt)
  have e : G n - D n = c := h.gap.2
  have h₁ : ¬(d < g ∧ d < n) :=
    fun k => h.first.2 ((eq d k.2).symm.trans (h.second.1 d k.1))
  have h₂ : ¬(g < d ∧ g < n) :=
    fun k => h.second.2 ((eq g k.2).trans (h.first.1 g k.1))
  have h₃ : ¬(n < d ∧ n < g) := by
    intro k
    rw [h.second.1 n k.2,h.first.1 n k.1] at e
    exact h.unit e.symm
  omega

theorem exceptional {m : Nat} (hm : 0 < m) (h : Separation D G d g (7*m) c)
    (he : 9*m ≤ g) : d = 7*m := h.depth.2.2 (by omega)

/-- Multiplication by c divides by c in the ternary field for a unit c. -/
def residue (D : Series) (n : Nat) (c : F) := D n * c

theorem Separation.test (h : Separation D G d g n c) (lo : n ≤ d) :
    (n < d ↔ residue D n c = 0) ∧ (n < g ↔ residue D n c = -1) ∧
    (d = n ∧ g = n ↔ residue D n c = 1) := by
  have lg : n ≤ g := by have := h.depth; omega
  have hd : n < d ↔ D n = 0 :=
    (Head.compare (a:=D n) ⟨fun i hi => h.first.1 i (by omega),rfl⟩ h.first).2
  have hg : n < g ↔ G n = 0 :=
    (Head.compare (a:=G n) ⟨fun i hi => h.second.1 i (by omega),rfl⟩ h.second).2
  have field : ∀ x y a : F, a ≠ 0 → y-x = a →
      (x = 0 ↔ x*a = 0) ∧ (y = 0 ↔ x*a = -1) ∧
        (x ≠ 0 ∧ y ≠ 0 ↔ x*a = 1) := by decide
  have e := field (D n) (G n) c h.unit h.gap.2
  exact ⟨hd.trans e.1,hg.trans e.2.1,(show d = n ∧ g = n ↔ D n ≠ 0 ∧ G n ≠ 0 by
    simp only [ne_eq,← hd,← hg]; omega).trans e.2.2⟩

theorem exchange {D' G' : Series} {d' g' n' : Nat} {c' : F}
    (h : Separation D G d g n c) (h' : Separation D' G' d' g' n' c')
    (lo : n ≤ d) (lo' : n' ≤ d') :
    ((n < d ↔ n' < g') ∧ (n < g ↔ n' < d')) ↔
      residue D n c + residue D' n' c' = -1 := by
  rw [(h.test lo).1,(h.test lo).2.1,(h'.test lo').1,(h'.test lo').2.1]
  exact (show ∀ x y : F, ((x=0 ↔ y = -1) ∧ (x = -1 ↔ y=0)) ↔ x+y = -1 by decide) _ _

end WittCarryAtlas.Companion16
