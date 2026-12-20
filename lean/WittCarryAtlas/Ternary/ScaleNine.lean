import WittCarryAtlas.Ternary.ScaleSource

/-! # A safe-word divisibility law independent of any graph certificate -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {k x y : ℕ}

/-- Once three divides the first order, one of the two orders in
the strict band is a multiple of eighteen. -/
theorem Safe.band_eighteen (hs : Safe w) (hl : 2*secondDepth w < 3*depth w)
    (hu : depth w < secondDepth w) (hd : 3 ∣ depth w) :
    18 ∣ depth w ∨ 18 ∣ secondDepth w := by
  obtain ⟨m,hm⟩ := hs.six (by omega)
  by_cases hn : 3 ∣ m
  · right; omega
  rcases hs.band_residue hm (by omega) (by omega) hn with hx|hx
  · exact .inl hx
  · omega

theorem nine_of_factor (hx : ¬3 ∣ x) (h : 9 ∣ k*x) : 9 ∣ k :=
  ((Nat.prime_three.coprime_iff_not_dvd.mpr hx).pow_left 2).dvd_of_dvd_mul_right h

/-- Coprimality of x and y with each other is unnecessary. -/
theorem Safe.band_nine (hs : Safe w) (hl : 2*secondDepth w < 3*depth w)
    (hu : depth w < secondDepth w) (hd : depth w = k*x) (he : secondDepth w = k*y)
    (hx : ¬3 ∣ x) (hy : ¬3 ∣ y) : 9 ∣ k := by
  have h6 := hs.six (by omega)
  have hk := (Nat.prime_three.dvd_mul.mp (show 3 ∣ k*y by omega)).resolve_right hy
  have ht : 3 ∣ depth w := hd.symm ▸ dvd_mul_of_dvd_left hk x
  rcases hs.band_eighteen hl hu ht with hh|hh
  · exact nine_of_factor hx (by omega)
  · exact nine_of_factor hy (by omega)

end WittCarryAtlas.Ternary
