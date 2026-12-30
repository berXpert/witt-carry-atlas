import WittCarryAtlas.High16.EntryWords

/-! Long matches at the prefix require divisibility of exponents in its first response. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {n d l : ℕ} {f g q : P} {v : List 𝔽} {p : 𝔽}

def supported (f : P) (d l : ℕ) :=
  ∀ i, i < l → f.coeff i ≠ 0 → d ∣ i

theorem factor_support (hd : 0 < d) (hg : HasOrder (expand 𝔽 d g) n)
    (hv : Van (n+l) (f*expand 𝔽 d g-expand 𝔽 d q)) : supported f d l := by
  have h : Van (n+l) (expand 𝔽 d g*(f-expand 𝔽 d (contract d f))) := by
    rw [mul_sub,mul_comm (expand 𝔽 d g) f,mul_comm (expand 𝔽 d g),
      ← map_mul,← contract_mul_expand hd.ne']
    apply le_order_iff.mpr
    intro i hi
    rw [coeff_sub,sub_eq_zero,coeff_expand hd]
    split
    · rename_i he
      rw [coeff_contract hd.ne',Nat.div_mul_cancel he]
    · rename_i he
      have h' := le_order_iff.mp hv i hi
      rwa [coeff_sub,coeff_expand hd,if_neg he,sub_zero] at h'
  have h' := cancel_order hg h
  intro i hi hc
  have hi' := le_order_iff.mp h' i hi
  rw [coeff_sub,sub_eq_zero,coeff_expand hd] at hi'
  exact by_contra fun hn => hc (hi'.trans (if_neg hn))

private theorem expand_nine (f : P) : expand 𝔽 9 f = f^9 := by
  rw [show (9:ℕ) = 3*3 by decide,← expand_expand,expand_cube,expand_cube,pow_mul]

theorem equal_grid (hr : 3*secondDepth v = 5*depth v)
    (hc : Van (6*depth v) (A v^5+B v^3)) :
    secondSign v = -lowSign v ∧ supported (A v) 3 (2*depth v) := by
  have hp := depth_pos v
  have va := (depth_first v).pow 5
  have vb := (second_first v).pow 3
  rw [hr] at vb
  have hi := le_order_iff.mp hc (5*depth v) (by omega)
  rw [coeff_add,va.2.1,vb.2.1] at hi
  have hs : secondSign v = -lowSign v :=
    (show ∀ a b : 𝔽, a^5+b^3 = 0 → b = -a by decide) _ _ hi
  refine ⟨hs,?_⟩
  apply factor_support (g:=A v^3) (q:=B v^2) (n:=9*depth v) (by decide)
  · rw [expand_cube,show (A v^3)^3=A v^9 by ring]
    exact ((depth_first v).pow 9).order
  · rw [expand_cube,expand_cube]
    have h := (Transport.Van.sub va.1 vb.1).mul hc
    convert h.lower (by omega : 9*depth v+2*depth v ≤ _) using 1
    ring

theorem opposite_grid (hp : p ≠ 0) (hr : 9*secondDepth v = 14*depth v)
    (hc : Van (13*depth v+secondDepth v) (B v^9+C p*A v^14)) :
    secondSign v = -p ∧ supported (A v) 9 (secondDepth v) := by
  have hv := depth_pos v
  have va := ((depth_first v).pow 14).scale hp
  have vb := (second_first v).pow 9
  rw [hr] at vb
  have hi := le_order_iff.mp hc (14*depth v) (by omega)
  rw [coeff_add,vb.2.1,va.2.1] at hi
  have hs := (show ∀ a b p : 𝔽, a ≠ 0 → b^9+p*a^14 = 0 → b = -p by decide)
    _ _ _ (depth_first v).2.2 hi
  refine ⟨hs,?_⟩
  apply factor_support (g:=A v^3) (q:=B v^2) (n:=27*depth v) (by decide)
  · rw [expand_nine,show (A v^3)^9=A v^27 by ring]
    exact ((depth_first v).pow 27).order
  · rw [expand_nine,expand_nine]
    have h := (Transport.Van.sub va.1 vb.1).mul hc
    have hq : (C p:P)^2 = 1 := by rw [← map_pow,unit_sq hp,map_one]
    convert h.lower (by omega : 27*depth v+secondDepth v ≤ _) using 1
    linear_combination -(A v^28)*hq

end WittCarryAtlas.High16.Entry
