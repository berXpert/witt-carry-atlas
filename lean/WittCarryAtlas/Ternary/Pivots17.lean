import WittCarryAtlas.Ternary.State17

/-! # Canonical pivot coefficients and exact residual transport -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
local notation "Steps" => List (𝔽 × 𝔽)
variable {ds : Steps} {p q r : 𝔽} {g : ℕ}

def Pivots17 (w : List 𝔽) (k : ℕ) (v : State17) :=
  let f := num17 (A w) (B w) v
  f.coeff (493*k) = 0 ∧ f.coeff (494*k) = 0 ∧ f.coeff (495*k) = 0

private theorem triangular17 (hx : First x n a) (hy : First y m b) (hz : First z k c)
    (hn : n < m) (hm : m < k) (f : 𝒫) :
    ∃! v : State17, let g := f-C v.1*x-C v.2.1*y-C v.2.2*z
                    g.coeff n = 0 ∧ g.coeff m = 0 ∧ g.coeff k = 0 := by
  simp only [coeff_sub,coeff_C_mul,hx.2.1,hy.2.1,hz.2.1,
    le_order_iff.mp hy.1 n hn,le_order_iff.mp hz.1 n (hn.trans hm),
    le_order_iff.mp hz.1 m hm,mul_zero,sub_zero,sub_eq_zero]
  let p := f.coeff n / a
  let q := (f.coeff m-p*x.coeff m)/b
  let r := (f.coeff k-p*x.coeff k-q*y.coeff k)/c
  refine ⟨(p,q,r),⟨(div_mul_cancel₀ _ hx.2.2).symm,(div_mul_cancel₀ _ hy.2.2).symm,
    (div_mul_cancel₀ _ hz.2.2).symm⟩,?_⟩
  rintro ⟨u,v,s⟩ ⟨hu,hv,hs⟩
  have e₁ : u = p := (eq_div_iff hx.2.2).mpr hu.symm
  subst u
  have e₂ : v = q := (eq_div_iff hy.2.2).mpr hv.symm
  subst v
  have e₃ : s = r := (eq_div_iff hz.2.2).mpr hs.symm
  subst s; rfl

theorem At17.pivots (hw : At17 w) (hd : depth w = 9*k) :
    ∃! v, Pivots17 w k v := by
  have he := hw.2
  have hp := depth_pos w
  have hx := depth_first w
  have hy := second_first w
  rw [hd] at hx
  rw [show secondDepth w = 17*k by omega] at hy
  have h₁ := hy.pow 29
  have h₂ := (hy.pow 28).mul (hx.pow 2)
  have h₃ := (hy.pow 27).mul (hx.pow 4)
  rw [show 29*(17*k) = 493*k by omega] at h₁
  rw [show 28*(17*k)+2*(9*k) = 494*k by omega] at h₂
  rw [show 27*(17*k)+4*(9*k) = 495*k by omega] at h₃
  simp only [Pivots17,num17,mul_assoc]
  exact triangular17 h₁ h₂ h₃ (by omega) (by omega) _

theorem At17.pivot_update (hw : At17 w) (hd : depth w = 9*k)
    (hi : i ≠ 0) (hc : c ≠ 0) (v : State17) :
    Pivots17 (unitPair w i c) (3*k) (update17 i c v) ↔ Pivots17 w k v := by
  have hp := depth_pos w
  have ht := hw.num_transport hd hi hc v
  have h (j : ℕ) (hj : j ≤ 495) :
      (num17 (A (unitPair w i c)) (B (unitPair w i c)) (update17 i c v)).coeff (j*(3*k)) =
      (num17 (A w) (B w) v).coeff (j*k) := by
    have hl := Nat.mul_le_mul_right k hj
    rw [show j*(3*k) = 3*(j*k) by ring,ht.eq _ (by omega),← expand_cube,
      coeff_expand (by decide : 0 < 3),if_pos (dvd_mul_right _ _),Nat.mul_div_cancel_left _ (by decide)]
  simp only [Pivots17,h 493 (by decide),h 494 (by decide),h 495 (by decide)]

theorem At17.num_first (hw : At17 w) (hd : depth w = 9*k)
    (hi : i ≠ 0) (hc : c ≠ 0) {v : State17}
    (hf : First (num17 (A w) (B w) v) n a) (hn : 3*n < 1489*k) :
    First (num17 (A (unitPair w i c)) (B (unitPair w i c)) (update17 i c v)) (3*n) a := by
  have h := (hf.pow 3).congr (hw.num_transport hd hi hc v) hn
  rwa [show ∀ x : 𝔽, x^3 = x by decide] at h


private theorem eliminate17 (hx : First x m a) (hf : Van y (n+1))
    (he : (y-C b*x).coeff m = 0) : Van (y-C b*x) (n+1) := by
  by_cases hm : n < m
  · exact hf.sub ((hx.1.left _).cut hm)
  rw [coeff_sub,coeff_C_mul,le_order_iff.mp hf _ (by omega),zero_sub,neg_eq_zero,
    hx.2.1,mul_eq_zero] at he
  simpa [he.resolve_right hx.2.2] using hf

theorem At17.pivot_bound (hw : At17 w) (hd : depth w = 9*k) {v : State17}
    (hp : Pivots17 w k v) (hf : First (num17 (A w) (B w) v) n a) :
    27*k+3*(R w).natTrailingDegree ≤ n := by
  have he := hw.2
  have hk := depth_pos w
  have hx := depth_first w
  have hy := second_first w
  rw [hd] at hx
  rw [show secondDepth w = 17*k by omega] at hy
  have h₁ := hy.pow 29
  have h₂ := (hy.pow 28).mul (hx.pow 2)
  have h₃ := (hy.pow 27).mul (hx.pow 4)
  rw [show 29*(17*k) = 493*k by omega] at h₁
  rw [show 28*(17*k)+2*(9*k) = 494*k by omega] at h₂
  rw [show 27*(17*k)+4*(9*k) = 495*k by omega] at h₃
  have hv : Van (R w) (R w).natTrailingDegree := (trailingDegree_eq_natTrailingDegree
    (R_ne_zero w)).ge
  by_contra! ht
  have h₀ := ((hx.1.pow 3).mul (hv.pow 3)).cut (show n+1 ≤ 3*(9*k)+3*(R w).natTrailingDegree by omega)
  obtain ⟨hp,hq,hs⟩ := hp
  simp only [num17,mul_assoc,coeff_sub,coeff_C_mul,le_order_iff.mp h₂.1 (493*k) (by omega),
    le_order_iff.mp h₃.1 (493*k) (by omega),le_order_iff.mp h₃.1 (494*k) (by omega),
    mul_zero,sub_zero] at hp hq hs
  have h₄ := eliminate17 (b := v.1) h₁ h₀ (by simp only [R,coeff_sub,coeff_C_mul]; exact hp)
  have h₅ := eliminate17 (b := v.2.1) h₂ h₄ (by simp only [R,coeff_sub,coeff_C_mul]; exact hq)
  have h₆ := eliminate17 (b := v.2.2) h₃ h₅ (by simp only [R,coeff_sub,coeff_C_mul]; exact hs)
  have h : Van (num17 (A w) (B w) v) (n+1) := by simpa only [R,num17,mul_assoc] using h₆
  exact hf.2.2 (hf.2.1.symm.trans (le_order_iff.mp h n (by omega)))

theorem At17.short_run (hw : At17 w) (hd : depth w = 9*k) {v : State17}
    (hp : Pivots17 w k v) (hf : First (num17 (A w) (B w) v) n a)
    (hn : 3*n < 1489*k) (hs : validSteps ds) :
    81*(R (pairs17 w ds)).natTrailingDegree < 1408*depth (pairs17 w ds) := by
  suffices ∃ j m u, At17 (pairs17 w ds) ∧ depth (pairs17 w ds) = 9*j ∧
      Pivots17 (pairs17 w ds) j u ∧
      First (num17 (A (pairs17 w ds)) (B (pairs17 w ds)) u) m a ∧ 3*m < 1489*j by
    obtain ⟨j,m,u,ht,hj,hu,hh,hm⟩ := this
    have := ht.pivot_bound hj hu hh
    omega
  induction ds with
  | nil => exact ⟨k,n,v,hw,hd,hp,hf,hn⟩
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hs
    obtain ⟨j,m,u,hv,hj,hu,hh,hm⟩ := ih ht
    obtain ⟨hw',hd',_⟩ := hv.pair_step hi hc
    rw [pairs17]
    exact ⟨3*j,3*m,update17 i c u,hw',by rw [hd',hj]; ring,(hv.pivot_update hj hi hc u).mpr hu,
      hv.num_first hj hi hc hh hm,by omega⟩

end WittCarryAtlas.Ternary
