import WittCarryAtlas.High16.EntryJets

/-! The equal last digits reduce to the 5/3 entry polynomial at the wider cutoff. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {x h : ℕ} {t u z m j q k : P}

theorem open_approx (vt : Van x t) (vu : Van h u) (hh : x ≤ h) (q : P) :
    Van (3*x) (openPoly t u q - (-q)*(t+u)^2) := by
  have vz := vt.add (vu.lower hh)
  rw [openPoly,neg_mul,sub_neg_eq_add,sub_add_cancel]
  exact (vt.pow 3).sub (((vt.mul vu).mul vz).lower (by omega))

theorem open_van (vt : Van x t) (vu : Van h u) (hh : x ≤ h) (q : P) :
    Van (2*x) (openPoly t u q) := by
  have hv := ((open_approx vt vu hh q).lower (by omega : 2*x ≤ _)).add
    (((vt.add (vu.lower hh)).pow 2).scale (-q))
  rwa [sub_add_cancel] at hv

theorem fifth_approx (vz : Van x z) (vm : Van (2*x) m) (hq : q^2 = 1)
    (hm : Van (3*x) (m-(-q)*z^2)) :
    Van (11*x) (m^5+q*z^10) := by
  have h := (vm.powdiff ((vz.pow 2).scale (-q)) hm 4).lower (by omega : 11*x ≤ _)
  rw [show 4+1 = 5 by decide,show (-q*z^2)^5 = -((q^2)^2*q*z^10) by ring,hq,
    one_pow,one_mul,sub_neg_eq_add] at h
  exact h

private theorem anisotropic (hk : Van (5*x) k) (hz : HasOrder z x)
    (he : Van (16*x) (k*(k^2+z^10))) : Van (6*x) k := by
  have h1 : Van (10*x) (k^2) := (hk.pow 2).lower (by omega)
  have vz : Van x z := hz.ge
  have h2 := vz.pow 10
  have hm : HasOrder (k^2+z^10) (10*x) := by
    refine hasOrder_iff.mpr ⟨le_order_iff.mp (h1.add h2),?_⟩
    have hz' : First z x (z.coeff x) := ⟨vz,rfl,hz.coeff_ne_zero⟩
    rw [coeff_add,(hz'.pow 10).2.1,pow_two,show 10*x = 5*x+5*x by omega,
      coeff_mul_of_order_ge hk hk]
    exact (show ∀ a b : 𝔽, b ≠ 0 → a*a+b^10 ≠ 0 by decide) _ _ hz.coeff_ne_zero
  rw [mul_comm k] at he
  exact cancel_order (m:=10*x) (n:=6*x) hm (he.lower (by omega : 10*x+6*x ≤ _))

private theorem equal_core (hz : HasOrder z x) (vm : Van (2*x) m) (vj : Van (5*x) j)
    (hq : q^2 = 1) (hm : Van (3*x) (m-(-q)*z^2))
    (he : Van (16*x) (model m j q (-q) - z^15)) :
    Van (6*x) (j+z^5) := by
  have vz : Van x z := hz.ge
  have hv := (((fifth_approx vz vm hq hm).mul vj).scale q).lower (by omega : 16*x ≤ _)
  have hw := ((vm.pow 3).mul (vj.pow 2)).lower (by omega : 16*x ≤ _)
  apply anisotropic (vj.add (vz.pow 5)) hz
  rw [mul_add,show (j+z^5)*(j+z^5)^2 = (j+z^5)^3 by ring,add_pow_char]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  unfold model at he
  rw [mul_neg,← pow_two,hq,add_neg_cancel,zero_mul,add_zero,neg_mul q q,← pow_two,hq] at he
  convert (he.add hv).add hw using 1
  linear_combination -(z^10*j)*hq+z^15*h3

theorem equal_prefix {v : List 𝔽} {p a : 𝔽} (e : Entry v p) (ha : a ≠ 0)
    (ht : tied (stem v p a (-p))) (hh : highStem (stem v p a (-p))) :
    Van (6*depth v) (A v^5+B v^3) := by
  have h := e.same_ratio ha ht hh
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have vx : HasOrder (A v+B v) (depth v) := by
    rw [← show A (v++[0]) = _ from U_append_zero v,← e.zero_depth.1]
    exact d_eq_natTrailingDegree _
  have vj : Van (5*depth v) (residualPoly (A v) (B v)) :=
    ((vb.pow 3).lower (by omega)).add (((va.pow 4).mul vb).lower (by omega))
  have hp : (C p : P)^2 = 1 := by rw [← map_pow,unit_sq e.ne,map_one]
  have he := e.prefix_match ha (neg_ne_zero.mpr e.ne) ht hh
  rw [entryPoly,map_neg] at he
  have hk := equal_core vx (open_van va vb (by omega) (C p)) vj hp
    (open_approx va vb (by omega) (C p)) he
  have vz : Van (depth v) (A v+B v) := vx.ge
  have hv := ((va.pow 3).mul (vb.pow 2)).lower (by omega : 6*depth v ≤ _)
  have hw := ((vb.pow 3).mul (vz.pow 2)).lower (by omega : 6*depth v ≤ _)
  unfold residualPoly at hk
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  rw [show (A v+B v)^5 = (A v+B v)^3*(A v+B v)^2 by ring,add_pow_char] at hk
  convert (hk.sub hv).sub hw using 1
  linear_combination -(A v^4*B v)*h3

end WittCarryAtlas.High16.Entry
