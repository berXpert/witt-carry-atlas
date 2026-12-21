import WittCarryAtlas.Ratios.BlockRatios
import WittCarryAtlas.Ratios.Programs

/-! # Interpreting last-block-first arithmetic programs as Witt words -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

variable {p : List Descent.Block}

def appendBlock (w : List 𝔽) : Descent.Block → List 𝔽
  | (false,h,false) => F w (h+1)
  | (false,h,true) => G w (h+1)
  | (true,h,false) => E w h
  | (true,h,true) => D w h

def interpret : List Descent.Block → List 𝔽
  | [] => seed
  | c::p => appendBlock (interpret p) c

theorem interpret_legal (hl : Descent.Legal p x) :
    Admissible (interpret p) ∧ x = 3 * ratio (interpret p) ∧
    (p ≠ [] → Interior (interpret p)) := by
  induction p generalizing x with
  | nil =>
    change x = 6 at hl
    exact ⟨seed_admissible,by rw [hl,interpret,seed_ratio]; norm_num,fun h => (h rfl).elim⟩
  | cons c p ih =>
    obtain ⟨e,h,b⟩ := c
    obtain ⟨y,ht,_,ha,hx⟩ := hl
    obtain ⟨hw,rfl,_⟩ := ih ht
    suffices Interior (appendBlock (interpret p) (e,h,b)) ∧
        x = 3 * ratio (appendBlock (interpret p) (e,h,b)) from
      ⟨this.1.admitBlock,this.2,fun _ => this.1⟩
    cases e
    · cases b
      · exact ⟨(hw.blockF (k := h+1) (by omega)).2.2,Eq.trans hx (hw.scaled_F h).symm⟩
      · simp only [if_true] at hx
        obtain ⟨hi,hr⟩ := hw.scaled_G hx.1
        exact ⟨hi,hx.2.trans hr.symm⟩
    · have hk : 1 ≤ h := ha.resolve_left (by decide)
      cases b
      · exact ⟨(hw.blockE hk).2.2,Eq.trans hx (hw.scaled_E hk).symm⟩
      · simp only [if_true] at hx
        exact ⟨(hw.blockD hk).2.2,hx.2.trans (hw.scaled_D hk).symm⟩

theorem interpret_orders (hl : Descent.Legal p x) :
    0 < d (interpret p) ∧ d (interpret p) < ⊤ ∧
    0 < e (interpret p) ∧ e (interpret p) < ⊤ ∧ x = 3 * ratio (interpret p) := by
  obtain ⟨ha,hb,hc,hd⟩ := positive_orders (interpret p)
  exact ⟨ha,hb,hc,hd,(interpret_legal hl).2.1⟩

end WittCarryAtlas.Ratios
