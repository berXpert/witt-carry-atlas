import Formula
import Cartier

namespace Chapter15.Ranges

set_option maxHeartbeats 2000000 in
theorem small : ∀ k h g : Fin 9,
    1 ≤ g.val → g.val < h.val → h.val < k.val →
    z k.val g.val ≠ z k.val h.val := by decide +kernel

theorem injective {k h g : Nat} (hh : 1 ≤ h) (hk₁ : h < k)
    (hg : 1 ≤ g) (hk₂ : g < k) (he : z k h = z k g) : h = g := by
  by_cases hk : 9 ≤ k
  · exact large hk hh hk₁ hg hk₂ he
  by_cases lt : g < h
  · exact False.elim (small ⟨k, by omega⟩ ⟨h, by omega⟩ ⟨g, by omega⟩ hg lt hk₁ he.symm)
  by_cases gt : h < g
  · exact False.elim (small ⟨k, by omega⟩ ⟨g, by omega⟩ ⟨h, by omega⟩ hh gt hk₂ he)
  omega

open Chapter15.Cartier

def ExactOrder (k h : Nat) (u : Series) : Prop :=
  ∃ p : Nat, First (euler u) p ∧ p % 3 = 1 ∧ (p : Rat) / 3^k - 6 = z k h

theorem one_point {k h g c : Nat} {u w : Series} {b d : K}
    (hh : 1 ≤ h) (hk₁ : h < k) (hg : 1 ≤ g) (hk₂ : g < k)
    (hu : ExactOrder k h u) (hw : ExactOrder k g w)
    (hb : b ≠ 0) (hd : d ≠ 0)
    (hc : First (Q u 0 b) c) (hc' : First (Q w 0 d) c) : h = g := by
  obtain ⟨p, hp, rp, zp⟩ := hu
  obtain ⟨q, hq, rq, zq⟩ := hw
  rw [(derivative_law hb hp hc).mp rp] at zp
  rw [(derivative_law hd hq hc').mp rq] at zq
  exact injective hh hk₁ hg hk₂ (zp.symm.trans zq)

end Chapter15.Ranges
