import WittCarryAtlas.Ratios.Blocks
import Mathlib.Analysis.SpecificLimits.Basic

/-! # Single blocks and the infinite F₁ family -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

open Filter Topology

theorem seed_blocks (hk : 1 ≤ k) :
    depth (F seed k) = 324*2^k ∧ secondDepth (F seed k) = 576*2^k-144 ∧
    depth (E seed k) = 324*2^k ∧ secondDepth (E seed k) = 648*2^k-72 := by
  obtain ⟨ha,hb,_⟩ := seed_admissible.blockF hk
  obtain ⟨hc,hd,_⟩ := seed_admissible.blockE hk
  have hp : 0 < 2^k := by positivity
  simp only [lam,tau,M,seed_orders.1,seed_orders.2.1] at ha hb hc hd
  exact ⟨by omega,by omega,by omega,by omega⟩

def family : ℕ → List 𝔽
  | 0 => seed
  | i+1 => F (family i) 1

theorem family_orders (n : ℕ) :
    Admissible (family n) ∧ depth (family n) = 6*108^n ∧
    secondDepth (family n) = 8*108^n+4*36^n := by
  induction n with
  | zero => exact ⟨seed_admissible,seed_orders.1,seed_orders.2.1⟩
  | succ i ih =>
    obtain ⟨hw,hd,he⟩ := ih
    obtain ⟨hx,hy,hz⟩ := hw.blockF (k := 1) le_rfl
    simp only [tau,M,pow_one] at hx hy
    rw [family,pow_succ,pow_succ]
    exact ⟨hz.admitBlock,by omega,by omega⟩

def ratio (w : List 𝔽) : ℚ := (secondDepth w : ℚ) / depth w

theorem family_ratio (n : ℕ) : ratio (family n) = 4/3 + 2/3^(n+1) := by
  obtain ⟨_,hd,he⟩ := family_orders n
  rw [ratio,hd,he]
  push_cast
  rw [show (108 : ℚ) = 36*3 by norm_num,mul_pow,pow_succ]
  field_simp
  ring

theorem family_limit : Tendsto (fun n => ratio (family n)) atTop (𝓝 (4/3)) := by
  have h := tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℚ) ≤ 1/3)
    (by norm_num)
  have ht := (h.const_mul (2/3)).const_add (4/3)
  rw [mul_zero,add_zero] at ht
  refine ht.congr (fun i => ?_)
  rw [family_ratio,div_pow,one_pow,pow_succ]
  ring

end WittCarryAtlas.Ratios
