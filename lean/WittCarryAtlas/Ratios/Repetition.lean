import WittCarryAtlas.Ratios.Endpoint
import WittCarryAtlas.Ratios.PrefixWindow

/-! # A factored transport law for the response after 110 -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

def Stable (w : List 𝔽) :=
  Range w ∧ Drift w (12*depth w) ∧ Van (K (Z w)) (4*depth w) ∧ tied w

theorem Drift.stable (hh : Drift w r) (hw : Range w) (hr : 8*depth w ≤ r) :
    Stable (I w) :=
  ⟨hw.next,hw.next_drift,hh.K_bound hw hr,
    (hw.1.regular.short_open hw.2.1 (b := 1) one_ne_zero).2.1⟩

theorem Drift.transport (hh : Drift w r) (hw : Range w)
    (hl : 8*depth w ≤ r) (hu : r ≤ 12*depth w)
    (hk : 10*depth w < r → Van (K (Z w)) (4*depth w))
    (hs : r+4*depth w ≤ 3*depth (S w)) :
    Van (A (Y (I w)) - A (I w)^4*(1-A (I w))*A (Y w)) (r+4*depth w) := by
  obtain ⟨hz,_,hd,he,_⟩ := hw.start
  have hx := (depth_first (Z w)).1
  rw [hz] at hx
  have hv := (depth_first (I w)).1
  rw [hd] at hv
  have hb := (second_first (I w)).1
  rw [he] at hb
  have ht := factor_core hv hb (((hx.pow 10).add ((hx.pow 11).cut (by omega))))
    (zero_A (I w)) (hh.next_K hw hu) hw.next_aux hu
  rw [← pair_A] at ht
  have ha := hw.next_drift.core_window hw.next (by omega) (hh.K_bound hw hl)
  apply (ha.cut (by omega)).trans
  apply ht.trans
  have hf := factor_replace hx hv (hh.last_A hw hl) hu (fun he => by
    have hk' := hk he
    have hj : Van (B (Z w)) (3*depth w) :=
      (Van.cut hk' (by omega : 3*depth w ≤ _)).perturb (hx.pow 3) le_rfl
    exact square_remainder hx hj hk' (open_A w))
  apply ((((depth_first (S w)).1.pow 3).cut hs).add hf).rewrite_poly
  ring

theorem Drift.transport_depth (hh : Drift w (4*depth w+n+1)) (hw : Range w)
    (hd : depth (Y w) = n) (hl : 4*depth w < n) (hu : n < 8*depth w)
    (hk : 6*depth w ≤ n → Van (K (Z w)) (4*depth w)) :
    depth (Y (I w)) = 8*depth w+n := by
  have hs := hw.second.2.1
  have hlow : min (depth (S w)) (6*depth w) ≥ min n (6*depth w) := by
    by_cases he : depth (S w) = secondDepth (S w)
    · omega
    have hh := zero_unequal he
    change depth (Y w) = _ at hh
    omega
  have hp := hh.transport hw (by omega) (by omega) (fun h => hk (by omega)) (by omega)
  have hf := depth_first (I w)
  have hz := depth_first (Y w)
  have hi := hw.start.2.2.1
  have hg := ((hf.pow 4).mul hz)
  have ht : Van (A (I w)^4*(1-A (I w))*A (Y w) - A (I w)^4*A (Y w))
      (4*depth w+n+1+4*depth w) := by
    apply ((Van.zero _).sub (((hf.1.pow 5).mul hz.1).cut (by omega))).rewrite_poly
    ring
  exact ((hg.congr (hp.trans ht) (by omega)).depth_sign.1).trans (by omega)

theorem Admissible.first_step (hw : Admissible w) :
    Stable (I w) ∧ depth (Y (I w)) = 8*depth w+3*secondDepth w := by
  have hl := hw.2.1
  have hu := hw.2.2.1
  have hp := depth_pos w
  have hh := hw.range.drift (by omega) hw.fourth
  exact ⟨hh.stable hw.range (by omega),hh.transport_depth hw.range hw.initial_Y
    hl (by omega) (fun h => (hw.endpoint_K (by omega)).1)⟩

theorem Stable.advance (hw : Stable w) (hd : depth (Y w) = n)
    (hl : 6*depth w < n) (hu : n < 8*depth w) :
    Stable (I w) ∧ depth (Y (I w)) = 8*depth w+n := by
  have hh : Drift w (4*depth w+n+1) := Van.cut hw.2.1 (by omega)
  exact ⟨hh.stable hw.1 (by omega),hh.transport_depth hw.1 hd (by omega) hu
    (fun _ => hw.2.2.1)⟩

def stem (w : List 𝔽) : ℕ → List 𝔽
  | 0 => w
  | i+1 => I (stem w i)

theorem prefix_word (w : List 𝔽) (k : ℕ) :
    Z (stem w k) = w++[0]++(List.replicate k ([1,0] : List 𝔽)).flatten := by
  induction k with
  | zero => simp [stem,Z]
  | succ k ih =>
    rw [stem,show Z (I (stem w k)) = Z (stem w k)++[1,0] by simp [Z,I],ih,
      List.replicate_succ',List.flatten_append]
    simp

def M (w : List 𝔽) (k : ℕ) := 2^k*depth w
def tau (w : List 𝔽) (k : ℕ) := 8*(M w k-depth w)+3*secondDepth w
def lam (w : List 𝔽) (k : ℕ) := 10*M w k+tau w k

theorem Admissible.prefix (hw : Admissible w) (hk : 1 ≤ k) :
    Stable (stem w k) ∧ depth (stem w k) = M w k ∧ depth (Y (stem w k)) = tau w k ∧
    6*M w k < tau w k ∧ tau w k < 8*M w k := by
  have hp := depth_pos w
  have hl := hw.2.1
  have hu := hw.2.2.1
  induction k,hk using Nat.le_induction with
  | base =>
    obtain ⟨ha,hb⟩ := hw.first_step
    have hd := hw.range.start.2.2.1
    simp only [stem,M,tau,pow_one]
    exact ⟨ha,hd,by omega,by omega,by omega⟩
  | succ k hk ih =>
    obtain ⟨ha,hd,hb,ht,hv⟩ := ih
    obtain ⟨hc,he⟩ := ha.advance hb (by omega) (by omega)
    have hx := ha.1.start.2.2.1
    have hm : M w (k+1) = 2*M w k := by rw [M,M,pow_succ',mul_assoc]
    rw [stem,hm,tau,hm]
    unfold tau at *
    have hk1 : depth w ≤ M w k := Nat.le_mul_of_pos_left _ (by positivity)
    exact ⟨hc,by omega,by omega,by omega,by omega⟩

end WittCarryAtlas.Ratios
