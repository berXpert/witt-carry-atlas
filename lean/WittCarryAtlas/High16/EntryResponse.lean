import WittCarryAtlas.High16.Contract

/-! The delayed response at an opening, through the strict 16x cutoff. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
variable {x : ℕ} {s n m j p b e : P}

def model (m j p b : P) :=
  j^3 + (1+p*b)*m^7 + b*m^5*j + b*p*m^3*j^2

private theorem model_identity (hp : p^2 = 1) (hn : n = j-p*m^2) :
    model m j p b = n^3+p*(m^6 + m^3*(p*m^4+b*n^2)) := by
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hn3 : n^3 = j^3-p*m^6 := by
    rw [hn,sub_pow_char,mul_pow,show p^3 = p by rw [pow_succ,hp,one_mul]]
    ring
  have hn2 : n^2 = j^2+p*m^2*j+m^4 := by
    rw [hn]
    linear_combination m^4*hp - p*m^2*j*h3
  rw [model,hn3,hn2]
  linear_combination -(m^7+b*m^5*j)*hp

theorem delayed_model (hp : p^2 = 1) (hn : n = j-p*m^2)
    (vm : Van (2*x) m) (vn : Van (4*x) n)
    (hs : Van (10*x) (s-(m^3-(p*m^4+b*n^2)))) (he : Van (16*x) (e-(n^3+p*s^2))) :
    Van (16*x) (e-model m j p b) := by
  let l := p*m^4+b*n^2
  have vl : Van (8*x) l :=
    (((vm.pow 4).scale p).lower (by omega)).add (((vn.pow 2).scale b).lower (by omega))
  have vy : Van (6*x) (m^3-l) := ((vm.pow 3).lower (by omega)).sub (vl.lower (by omega))
  have vs : Van (6*x) s := by
    have h := (hs.lower (by omega : 6*x ≤ _)).add vy
    rwa [sub_add_cancel] at h
  have h := ((vs.powdiff vy hs 1).lower (by omega : 16*x ≤ _)).add
    ((vl.pow 2).lower (by omega))
  rw [model_identity hp hn]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert he.add (h.scale p) using 1
  unfold l
  linear_combination -p*m^3*(p*m^4+b*n^2)*h3

theorem next_response_of_le {v : List (ZMod 3)} {a : ZMod 3}
    (ha : a ≠ 0) (hd : depth v = 2*x) (he : 4*x ≤ secondDepth v)
    (hc : Van (10*x) (auxC v-A v^3)) :
    Van (10*x) (B (v++[a]) - (A v^3+C a*A v^4)) := by
  have va : Van (2*x) (A v) := hd ▸ (depth_first v).1
  have vb : Van (4*x) (B v) := (ENat.coe_le_coe.mpr he).trans (second_first v).1
  have h := hc.add ((va.pow 5).lower (by omega))
  have h := h.sub ((va.pow 7).lower (by omega))
  have h := h.sub (((va.pow 8).scale (C a)).lower (by omega))
  have h := h.add ((((va.pow 2).mul (vb.pow 2)).scale (C a)).lower (by omega))
  have h := h.sub (((va.pow 4).mul vb).lower (by omega))
  rw [B_append_sign v (sq_eq_one_iff.mp (unit_sq ha))]
  convert h using 1
  ring

theorem next_response {v : List (ZMod 3)} {a : ZMod 3}
    (ha : a ≠ 0) (hd : depth v = 2*x) (he : secondDepth v = 4*x)
    (hc : Van (10*x) (auxC v-A v^3)) :
    Van (10*x) (B (v++[a]) - (A v^3+C a*A v^4)) :=
  next_response_of_le ha hd he.ge hc

end WittCarryAtlas.High16.Entry
