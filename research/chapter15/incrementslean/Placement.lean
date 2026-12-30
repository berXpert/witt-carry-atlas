import Normalize
import Residue

namespace Chapter15.Increments
open Chapter15.Ranges Chapter15.Cartier

-- The numerical recurrence alone, without any series input.
theorem numerical {k h g : Nat} (hh : 1 ≤ h) (hk₁ : h < k) (hg : 1 ≤ g) (hk₂ : g < k)
    (he : p h (k-h) / 3 = p g (k-g) / 3) : h = g := by
  have hr := p_mod (v := k-h) hh (by omega)
  have gr := p_mod (v := k-g) hg (by omega)
  have eq : p h (k-h) = p g (k-g) := by omega
  apply injective hh hk₁ hg hk₂
  rw [← normalized hk₁, ← normalized hk₂, eq]

-- The only input here from the ghost calculation is its first Euler exponent.
theorem exactOrder {k h : Nat} {s : Series} (hh : 1 ≤ h) (hk : h < k)
    (hs : First (euler s) (p h (k-h))) : ExactOrder k h s :=
  ⟨_, hs, p_mod hh (by omega), normalized hk⟩

theorem predicted {k h : Nat} {s : Series} {b : K} (hh : 1 ≤ h) (hk : h < k)
    (hs : First (euler s) (p h (k-h))) (hb : b ≠ 0) :
    First (Q s 0 b) (p h (k-h)/3) ∧
    Q s 0 b (p h (k-h)/3) = b * s (p h (k-h)) := by
  have hr := p_mod (v := k-h) hh (by omega)
  have eq : p h (k-h) = 3 * (p h (k-h)/3) + 1 := by omega
  have hp : First (euler s) (3 * (p h (k-h)/3) + 1) := eq ▸ hs
  obtain ⟨hc, hq⟩ := residue_one hb hp
  rw [← eq] at hq
  exact ⟨hc, hq⟩

theorem common_order_iff {k h g : Nat} {s t : Series} {b d : K}
    (hh : 1 ≤ h) (hk₁ : h < k) (hg : 1 ≤ g) (hk₂ : g < k)
    (hs : First (euler s) (p h (k-h))) (ht : First (euler t) (p g (k-g)))
    (hb : b ≠ 0) (hd : d ≠ 0) :
    (∃ c, First (Q s 0 b) c ∧ First (Q t 0 d) c) ↔ h = g := by
  constructor
  · rintro ⟨c, hc, hc'⟩
    exact one_point hh hk₁ hg hk₂ (exactOrder hh hk₁ hs) (exactOrder hg hk₂ ht) hb hd hc hc'
  · rintro rfl
    exact ⟨_, (predicted hh hk₁ hs hb).1, (predicted hh hk₁ ht hd).1⟩

end Chapter15.Increments
