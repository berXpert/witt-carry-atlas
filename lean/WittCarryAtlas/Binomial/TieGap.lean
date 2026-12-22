import WittCarryAtlas.Binomial.Jets

/-! # Reversing the second sign at ratio two -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}
open Ratios
variable {r : ℚ}
set_option maxHeartbeats 1000000

def Tie (w : List 𝔽) := Safe w ∧ unitEnd w ∧ secondDepth w = 2*depth w

def flipTie (w : List 𝔽) := w++[-secondSign w]++[1]

theorem Tie.step (hw : Tie w) (hg : Gap w h) (hh : 0 < h) :
    Tie (flipTie w) ∧ depth (flipTie w) = 3*depth w ∧
      lowSign (flipTie w) = lowSign w ∧ secondSign (flipTie w) = -secondSign w ∧
      Gap (flipTie w) (min (3*h) (depth w)) := by
  obtain ⟨hs,hu,he⟩ := hw
  obtain ⟨ha,hb⟩ := hg.jets
  let u := w++[-secondSign w]
  have hn := neg_ne_zero.mpr (high_ne w)
  have ht := hu.scales.1
  have hv : Jet (A u) (2*depth w) (-secondSign w) h := by
    rw [he] at hb
    have hm := hb.sub ((ha.sq (low_ne w)).scale (-secondSign w))
    rw [mul_one,show ∀ x : 𝔽, x - -x = -x by decide] at hm
    rw [show A u = B w-C (-secondSign w)*A w^2 from
      U_append_sign _ (sq_eq_one_iff.mp (unit_sq hn))]
    exact hm
  have hp := depth_pos w
  have hd := (hv.first hn hh).depth_sign.1
  have hx : Van (B u - A w^3) (4*depth w) :=
    hs.unit_cube hu hn le_rfl (by omega) (by omega)
  have hc : Van (B u) (3*depth w) :=
    hx.perturb ((depth_first w).1.pow 3) (by omega)
  have hj : 3*depth w ≤ secondDepth u := ENat.coe_le_coe.mp
    (le_trans hc (e_eq_natTrailingDegree _).le)
  have hu' : unitEnd u := end_unit _ hn
  have := hu'.scales.1
  have hx' : Van (A (flipTie w) - A w^3) (4*depth w) := by
    rw [show A (flipTie w) = B u-C 1*A u^2 from U_append_sign _ (Or.inl rfl),sub_right_comm]
    exact hx.sub ((((depth_first u).1.pow 2).left _).cut (by omega))
  have hsu : Safe u := hs.unit hn
  have hy' : Van (B (flipTie w) - A u^3) (8*depth w) :=
    hsu.unit_cube hu' one_ne_zero (by omega) (by omega) (by omega)
  let k := min (3*h) (depth w)
  have hm := (ha.cube.cut (show k ≤ 3*h from min_le_left _ _)).transfer hx' (by unfold k; omega)
  have ho := (hv.cube.cut (show k ≤ 3*h from min_le_left _ _)).transfer hy' (by unfold k; omega)
  obtain ⟨hd',he',hα,hβ,hg'⟩ := jet_pair hm ho (low_ne w) hn (by unfold k; omega)
  exact ⟨⟨(hs.unit hn).unit one_ne_zero,end_unit u one_ne_zero,by omega⟩,hd',hα,hβ,hg'⟩

theorem tie_start : Tie [1] ∧ depth [1] = 2 ∧ secondSign [1] = 1 := by
  have hd : depth [1] = 2 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1.1)
  have he : secondDepth [1] = 4 := ENat.coe_inj.mp
    ((e_eq_natTrailingDegree _).symm.trans Examples.witness_1.2.1)
  exact ⟨⟨safe_nil.unit one_ne_zero,end_unit [] one_ne_zero,by omega⟩,hd,
    by rw [secondSign,he]; exact Examples.witness_1.2.2.2⟩

theorem tie_growth (n : ℕ) :
    let u := flipTie^[n+1] [1]
    Tie u ∧ depth u = 6*3^n ∧ Gap u (2*3^n) := by
  induction n with
  | zero =>
    obtain ⟨ht,hd,_⟩ := tie_start
    obtain ⟨hu,he,_,_,hg⟩ := ht.step (gap_one _) (by decide)
    rw [hd] at he hg
    exact ⟨hu,he,hg⟩
  | succ n ih =>
    obtain ⟨ht,hd,hg⟩ := ih
    obtain ⟨hu,he,_,_,hg'⟩ := ht.step hg (by positivity)
    dsimp only
    rw [Function.iterate_succ_apply',pow_succ]
    exact ⟨hu,by omega,hg'.cut (by omega)⟩

theorem tie_gap (hc : c ≠ 0) (n h : ℕ) :
    ∃ w, Tie w ∧ n ≤ depth w ∧ secondSign w = c ∧ Gap w h := by
  let k := max n h
  have hk : k < 3^k := Nat.lt_pow_self (by decide)
  have hn : n ≤ k := le_max_left _ _
  have hh : h ≤ k := le_max_right _ _
  obtain ⟨ht,hd,hg⟩ := tie_growth k
  let u := flipTie^[k+1] [1]
  by_cases he : secondSign u = c
  · exact ⟨u,ht,by unfold u; omega,he,hg.cut (by omega)⟩
  have hb : -secondSign u = c :=
    (by decide : ∀ x y : 𝔽, x ≠ 0 → y ≠ 0 → x ≠ y → -x = y) _ _ (high_ne _) hc he
  obtain ⟨hu,hd',_,hy,hg'⟩ := ht.step hg (by positivity)
  exact ⟨_,hu,by omega,hy.trans hb,hg'.cut (by omega)⟩

end WittCarryAtlas.Binomial
