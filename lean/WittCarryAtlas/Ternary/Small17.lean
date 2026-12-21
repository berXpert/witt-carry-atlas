import WittCarryAtlas.Ternary.Reduction17
import WittCarryAtlas.Examples.ScalePairs
import WittCarryAtlas.Certificates.Ghost

/-! # A degree-45 certificate for the short 3/2 input -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
variable {N : ℕ} {g : 𝒫}

open Certificates
def short17 : List 𝔽 := [1,0,2,0,2,1]

def seedP (i : ℕ) : ℤ :=
  ([1,1,2,1,0,0,2,0,0,1,0,0,2,1,0,0,2,0,1,2,1,2][i]?).getD 0
def seedH (i : ℕ) : ℤ :=
  ([1,0,0,2,0,0,2,0,1,0,2,0,2,1,2,1,1,2,1,1,0,2][i]?).getD 0

private def rows17 : ℕ :=
  let f := Rows.step 45 7
  f (f (f (f (f (f (Rows.initial 45 7) 1) 0) 2) 0) 2) 1

private theorem sim17 : Rows.Sim 45 7 short17 rows17 := by
  have hl : 0 < 7 := by decide
  have hk : 45 < H 7 := by decide
  have h := Rows.initial_sim 45 7
  exact (((((h.step hl hk 1).step hl hk 0).step hl hk 2).step hl hk 0).step hl hk 2).step hl hk 1

private def reads17 (s z : ℕ) : Prop :=
  Rows.labels 45 7 s z = (16,24) ∧ ∀ i : Fin 22,
    (Rows.head 45 7 s (i.val+16) : 𝔽) = seedP i ∧
    (Rows.head 45 7 z (i.val+24) : 𝔽) - Rows.head 45 7 s (i.val+24) = seedH i

set_option maxHeartbeats 5000000 in
set_option maxRecDepth 4096 in
private theorem checked17 : reads17 rows17 (Rows.step 45 7 rows17 0) := by
  unfold reads17
  decide +kernel

private theorem read17 {s z : ℕ} (hs : Rows.Sim 45 7 w s) (hz : Rows.Sim 45 7 (w++[0]) z)
    (ht : reads17 s z) :
    depth w = 16 ∧ secondDepth w = 24 ∧ ∀ i ≤ 21, (A w).coeff (i+16) = seedP i ∧
      (B w).coeff (i+24) = seedH i := by
  obtain ⟨ho,hc⟩ := ht
  rw [hs.labels hz (by decide),cappedPair,Prod.mk.injEq] at ho
  refine ⟨by omega,by omega,fun i hi => ?_⟩
  specialize hc ⟨i,by omega⟩
  dsimp only at hc
  rw [hs.head_eq (by decide) (by omega),hz.head_eq (by decide) (by omega),
    hs.head_eq (by decide) (by omega),ZMod.natCast_zmod_val,ZMod.natCast_zmod_val,
    ZMod.natCast_zmod_val,show A (w++[0]) = A w+B w from U_append_zero w,coeff_add,
    add_sub_cancel_left] at hc
  exact hc

def shortX (i : ℕ) : ℤ :=
  conv (conv seedP seedP) seedP i - conv seedH seedH i - if 8 ≤ i then conv (conv seedP seedP) seedH (i-8) else 0

set_option maxHeartbeats 3000000 in
theorem checkX : ∀ i : Fin 22, (shortX i : 𝔽) = if 20 ≤ i.val then 1 else 0 := by
  decide +kernel

theorem short_data :
    depth short17 = 16 ∧ secondDepth short17 = 24 ∧ ∀ i ≤ 21,
    (A short17).coeff (i+16) = seedP i ∧ (B short17).coeff (i+24) = seedH i :=
  read17 sim17 (sim17.step (by decide) (by decide) 0) checked17

end WittCarryAtlas.Ternary
