import WittCarryAtlas.High16.OrdinarySplit
import WittCarryAtlas.High16.OrdinaryAux

/-! The ordinary 7/3 resonance above a tie, through the coefficient detecting
the last digit of the prefix. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z f : List 𝔽} {q a b : 𝔽} {r : ℕ}

theorem seven (h : Ordinary z a b) (hh : highStem (z++[a]++[b]))
    (he : 3*secondDepth z = 7*depth z) :
    b = -a ∧ secondSign z = -lowSign z ∧
    Van (8*depth z) (B z^3 + A z^7 - C a*A z^5*B z - A z^3*B z^2 -
      C a*A z^3*errorTerm z) := by
  have := depth_pos z
  have hx : 2*depth z < secondDepth z := by omega
  obtain ⟨ht,hr⟩ := above hx
  have hs := h.split hh
  rw [excessDepth,if_pos hx,digit,ht,zero_sub,hr] at hs
  rcases hs with heq|⟨hb,_,hs⟩
  · omega
  rw [neg_mul,← pow_two,unit_sq h.ha,neg_one_mul] at hs
  refine ⟨hb,hs,?_⟩
  have hm := h.refined hh
  rw [Thirds.response,hr,digit,ht,zero_sub,hb,← map_sub,← map_mul,
    show (-a)*(a-(-a)) = 1 by
      exact (show ∀ d : 𝔽, d ≠ 0 → (-d)*(d-(-d)) = 1 by decide) _ h.ha,
    map_one,one_mul,← pow_two,← map_pow,neg_sq,unit_sq h.ha,map_one,one_mul,map_neg] at hm
  convert hm using 1; ring

def earlier (x y r : P) (q a : 𝔽) :=
  x^9+y^7-C a*(y^5*x^3+y^3*r)-C q*(y^6*x^2)

theorem reduce_seven {x y m j d : P}
    (vx : Van (7*r) x) (vy : Van (9*r) y) (vm : Van (9*r) m) (vj : Van (21*r) j)
    (vd : Van (40*r+1) d) (hm : m = y-C q*x^2) (hj : Van (27*r) (j-x^3))
    (he : Van (72*r) (j^3+m^7-C a*m^5*j-m^3*j^2-C a*m^3*d)) :
    Van (69*r) (earlier x y d q a) := by
  have h : Van (14*r) (m-y) := by
    rw [hm,sub_right_comm,sub_self,zero_sub,← neg_mul]
    exact ((vx.pow 2).scale _).lower (by omega)
  have h3 := h.pow 3
  rw [sub_pow_char] at h3
  have h6 := ((vm.pow 3).powdiff (vy.pow 3) h3 1)
  rw [show 1+1 = 2 by decide,show (m^3)^2=m^6 by ring,show (y^3)^2=y^6 by ring] at h6
  have h7 : Van (69*r) (m^7-y^7+C q*(y^6*x^2)) := by
    convert (h6.mul vm).lower (by omega : 69*r ≤ _) using 1
    linear_combination y^6*hm
  have hj3 := hj.pow 3
  rw [sub_pow_char,show (x^3)^3=x^9 by ring] at hj3
  have hv := ((he.lower (by omega : 69*r ≤ _)).sub h7).sub (hj3.lower (by omega))
  have hv := hv.add ((((vm.powdiff vy h 4).mul vj).scale (C a)).lower (by omega))
  have hv := hv.add ((((vy.pow 5).mul hj).scale (C a)).lower (by omega))
  have hv := hv.add (((vm.pow 3).mul (vj.pow 2)).lower (by omega))
  have hv := hv.add (((h3.mul vd).scale (C a)).lower (by omega))
  unfold earlier
  convert hv using 1; ring

theorem seven_earlier (h : Ordinary (f++[q]) a b) (hh : highStem (f++[q]++[a]++[b]))
    (hu : unitEnd f) (hq : q ≠ 0) (hf : depth f = 7*r) (hy : secondDepth f = 9*r)
    (hm : depth (f++[q]) = 9*r) (hj : secondDepth (f++[q]) = 21*r) :
    Van (69*r) (earlier (A f) (B f) (errorTerm (f++[q])) q a) := by
  have := depth_pos f
  have hv := (h.seven hh (by omega)).2.2
  have vx : Van (7*r) (A f) := hf ▸ (depth_first _).1
  have vy : Van (9*r) (B f) := hy ▸ (second_first _).1
  have vm : Van (9*r) (A (f++[q])) := hm ▸ (depth_first _).1
  have vj : Van (21*r) (B (f++[q])) := hj ▸ (second_first _).1
  apply reduce_seven vx vy vm vj (h.error_bound.lower (by omega))
    (U_append_sign _ (sq_eq_one_iff.mp (unit_sq hq)))
  · exact (cube_before h.safe.prefix hu hq (by omega) (by omega)).lower (by omega)
  · exact hv.lower (by omega)

end WittCarryAtlas.High16.Ordinary
