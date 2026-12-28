import Tail

namespace Chapter14.Deletion
open Chapter14.Tail

abbrev Vec (F : Type) (r : Nat) := F ⊕ Fin r → K
variable {F : Type} {r : Nat}
abbrev Form (F : Type) (r : Nat) := Vec F r → Vec F r → K

def Small (x : Vec F r) := ∀ i, x (.inr i) = 0
def Radical (B : Form F r) (x : Vec F r) := ∀ y, B x y = 0
def FixedInvertible (B : Form F r) :=
  ∀ x, Small x → (∀ y, Small y → B x y = 0) → ∀ j, x (.inl j) = 0

theorem outside {B : Form F r} {u : Vec F r} (h : FixedInvertible B)
    (hr : Radical B u) (hm : ∃ j, u (.inl j) ≠ 0) :
    ∃ i, u (.inr i) ≠ 0 := by
  obtain ⟨j, hj⟩ := hm
  exact Classical.byContradiction fun hn =>
    hj (h u (fun i => Classical.byContradiction fun hi => hn ⟨i,hi⟩)
      (fun y _ => hr y) j)

def cut (x u : Vec F r) (i : Fin r) : Vec F r :=
  fun j => x j - x (.inr i) * u (.inr i) * u j

def Kept (i j : Fin r) (x : Vec F r) := x (.inr i) = 0 ∧ x (.inr j) = 0

-- Subtracting any multiple of a radical vector preserves either pairing.
def Compatible (B : Form F r) :=
  ∀ u, Radical B u → ∀ x y i, B (cut x u i) y = B x y ∧ B x (cut y u i) = B x y

theorem compatible_of_skew {B : Form F r}
    (skew : ∀ x y, B x y = -B y x)
    (lin : ∀ (x y u : Vec F r) (a : K),
      B (fun j => x j - a * u j) y = B x y - a * B u y) :
    Compatible B := by
  intro u hu x y i
  have first : ∀ x y, B (cut x u i) y = B x y := by
    intro s t
    unfold cut
    rw [lin, hu, show ∀ a : K, a * 0 = 0 by decide,
      show ∀ a : K, a - 0 = a by decide]
  exact ⟨first x y, by rw [skew x (cut y u i), first y x, ← skew x y]⟩

theorem cut_fixed (x u : Vec F r) (i : Fin r) (hi : x (.inr i) = 0) :
    cut x u i = x := by
  funext j
  unfold cut
  rw [hi, show ∀ a : K, 0 * a = 0 by decide, show ∀ a : K, 0 * a = 0 by decide,
    show ∀ a : K, a - 0 = a by decide]

theorem cancel : ∀ x t : K, t ≠ 0 → x - x*t*t = 0 := by decide

theorem deletion {B : Form F r} {u v : Vec F r} (h : FixedInvertible B)
    (hc : Compatible B) (hu : Radical B u) (hv : Radical B v)
    (mu : ∃ j, u (.inl j) ≠ 0) (mv : ∃ j, v (.inl j) ≠ 0)
    (disjoint : ∀ i, u (.inr i) ≠ 0 → v (.inr i) = 0)
    (bound : r ≤ 12) :
    ∃ i j : Fin r, u (.inr i) ≠ 0 ∧ v (.inr j) ≠ 0 ∧ i ≠ j ∧
      r = (r - 2) + 2 ∧ r - 2 ≤ 10 ∧
      ∃ P : Vec F r → Vec F r, (∀ x, Kept i j (P x)) ∧
        (∀ x, Kept i j x → P x = x) ∧
        (∀ x y, B (P x) (P y) = B x y) ∧
        (∀ x, (∀ y, Kept i j y → B x y = 0) ↔ Radical B x) := by
  obtain ⟨i, hi⟩ := outside h hu mu
  obtain ⟨j, hj⟩ := outside h hv mv
  have vi := disjoint i hi
  have ne : i ≠ j := by intro he; subst j; contradiction
  let P := fun x => cut (cut x u i) v j
  have kept : ∀ x, Kept i j (P x) := by
    intro x
    constructor
    · change cut x u i (.inr i) - _ * _ * v (.inr i) = 0
      rw [vi, show ∀ t : K, t * 0 = 0 by decide, show ∀ t : K, t - 0 = t by decide]
      exact cancel _ _ hi
    · exact cancel _ _ hj
  have right : ∀ x y, B x (P y) = B x y := by
    intro x y
    exact (hc v hv x _ j).2.trans (hc u hu x y i).2
  refine ⟨i,j,hi,hj,ne,by omega,by omega,P,kept,?_,?_,?_⟩
  · intro x hx
    unfold P
    rw [cut_fixed x u i hx.1, cut_fixed x v j hx.2]
  · intro x y
    rw [right]
    exact (hc v hv _ y j).1.trans (hc u hu x y i).1
  · intro x
    exact ⟨fun H y => (right x y).symm.trans (H _ (kept y)), fun H y _ => H y⟩

#print axioms compatible_of_skew
#print axioms deletion
end Chapter14.Deletion
