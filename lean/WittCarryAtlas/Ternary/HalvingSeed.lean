import WittCarryAtlas.Ternary.ReturnLaw
import WittCarryAtlas.Examples.SmallWords

/-! # A nine-digit seed from the existing degree-six witness -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

theorem First.match_low (hx : First x n a) (hy : First y n a) : Van (x-y) (n+1) := by
  apply Van.of_eq
  intro i hi
  rcases (show i ≤ n by omega).eq_or_lt with rfl|h
  · exact hx.2.1.trans hy.2.1.symm
  · exact (le_order_iff.mp hx.1 i h).trans (le_order_iff.mp hy.1 i h).symm

/-- Only the first signed term of y and the precision of the pivot cube are used. -/
theorem Pivot.small (hw : Pivot w) (hd : depth w = 10) (hy : First y 6 a)
    (hh : Van (B w - y^3) 20) (hc : c ≠ 0) : First (D (turn w c)) 544 c := by
  have he : secondDepth w = 18 := by have := hw.2; omega
  have ha := depth_first w
  have hb := second_first w
  rw [hd] at ha
  rw [he] at hb
  have even (a : 𝔽) (ha : a ≠ 0) (n : ℕ) : a^(2*n) = 1 := by
    rw [pow_mul,unit_sq ha,one_pow]
  have hx : First (y^10) 60 1 := by
    have h := hy.pow 10
    rw [show a^10 = 1 from even a hy.2.2 5] at h
    exact h
  have hf : First (A w^6) 60 1 := by
    have h := ha.pow 6
    rw [show (A w).coeff 10 ^ 6 = 1 from even _ ha.2.2 3] at h
    exact h
  have ht : Van (B w^30 - A w^54) 546 := by
    have h₀ := (hh.raise (hy.1.pow 3) (by decide) 9).cube
    have h₁ := (hx.match_low hf).cube.cube
    apply ((h₀.cut (show 546 ≤ 3*(20+9*(3*6)) by decide)).add
      (h₁.cut (by decide))).rewrite_poly
    ring
  have hv := ((hb.pow 28).mul (ha.pow 4)).scale hc
  rw [show secondSign w ^ 28 = 1 from even _ hb.2.2 14,
    show (A w).coeff 10 ^ 4 = 1 from even _ ha.2.2 2,one_mul,mul_one] at hv
  apply hv.congr (m := 546) _ (by decide)
  apply (((hw.window hc).cut (show 546 ≤ 27*secondDepth w+6*depth w by omega)).add
    (ht.left (C c))).rewrite_poly
  ring

/-- All four choices work at any eligible source of depth five. -/
theorem TwoSource.seed (hw : TwoSource w) (hd : depth w = 5) (hb : b ≠ 0) (hc : c ≠ 0) :
    let v := turn (entryOne w b) c
    OppCross v ∧ depth v = 108 ∧ secondDepth v = 180 ∧ lowSign v = c ∧
    First (D v) 544 c ∧ J v = 4 ∧ discSign v = c := by
  have he : secondDepth w = 6 := by have := hw.2.2; omega
  obtain ⟨hs,ht,hx,hy,_⟩ := hw.base.open_step hb (by omega)
  have hp : Pivot (entryOne w b) := ⟨⟨hs,ht.1,by omega⟩,by omega⟩
  have hh : Van (B (entryOne w b) - B w^3) 20 := by
    apply (((hw.base.first_B hb (by omega)).cut (show 20 ≤ 5*depth w by omega)).add
      (((hw.base.z_van.pow 4).left (C b)).cut (by omega))).rewrite_poly
    ring
  have hf := second_first w
  rw [he] at hf
  have hu := hp.small (by omega) hf hh hc
  obtain ⟨hz,hd',ha⟩ := hp.result hc
  have hd'' : depth (turn (entryOne w b) c) = 108 := by omega
  have ho := hz.1.2.2
  refine ⟨hz,hd'',by omega,ha,hu,?_⟩
  have ht' : First (D (turn (entryOne w b) c)) (5*depth (turn (entryOne w b) c)+4) c := by
    rw [hd'']; exact hu
  exact ht'.disc_read

def halvingSeed : List 𝔽 := [1,1,0,1,0,1,1,0,2]

theorem halving_seed :
    OppCross halvingSeed ∧ depth halvingSeed = 108 ∧ secondDepth halvingSeed = 180 ∧
    lowSign halvingSeed = 1 ∧ First (D halvingSeed) 544 1 ∧
    J halvingSeed = 4 ∧ discSign halvingSeed = 1 := by
  have he : halvingSeed = turn (entryOne [1,1] 1) 1 := by
    simp [halvingSeed,turn,entryOne,repeatAt,entryTwo,show (-1:𝔽) = 2 by decide]
  rw [he]
  obtain ⟨hd,hb,_⟩ := Examples.witness_11
  have hx : depth ([1,1] : List 𝔽) = 5 := by
    rw [d_eq_natTrailingDegree] at hd
    exact ENat.coe_inj.mp hd
  have hy : secondDepth ([1,1] : List 𝔽) = 6 := by
    rw [e_eq_natTrailingDegree] at hb
    exact ENat.coe_inj.mp hb
  have hw : TwoSource [1,1] :=
    ⟨(safe_nil.unit one_ne_zero).unit one_ne_zero,⟨[1],1,one_ne_zero,rfl⟩,by rw [hx,hy]⟩
  exact hw.seed hx one_ne_zero one_ne_zero

end WittCarryAtlas.Ternary
