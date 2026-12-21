import WittCarryAtlas.Ratios.Interpret
import WittCarryAtlas.Ratios.Reachability

/-! # From the arithmetic descent to genuine central witnesses -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem central_realization (hl : 4/3 < r) (hu : r ≤ 2) :
    ∃ w : List 𝔽, Admissible w ∧ ratio w = r ∧ (r < 2 → Interior w) := by
  have hc : Descent.Central (3*r) := ⟨by linarith,by linarith⟩
  obtain ⟨p,hp⟩ := Descent.program_exists hc
  obtain ⟨hw,he,hi⟩ := interpret_legal hp
  refine ⟨interpret p,hw,by linarith,fun h => hi ?_⟩
  rintro rfl
  change 3*r = 6 at hp
  linarith

theorem interior_realization (hl : 4/3 < r) (hu : r < 2) :
    ∃ w : List 𝔽, Interior w ∧ ratio w = r := by
  obtain ⟨w,_,he,hi⟩ := central_realization hl hu.le
  exact ⟨w,hi hu,he⟩

end WittCarryAtlas.Ratios
