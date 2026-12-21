import WittCarryAtlas.Ternary.Pivots17

/-! # Root-free long comparison in cubed coordinates -/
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

def fine17 (x y : 𝒫) (p q : 𝔽) :=
  x^3*(y^9-x^17)^3-C p*y^29-C q*y^18*x^21

def startFine17 (p q : 𝔽) : 𝒫 := X^27+C p*X^34+C q*X^36

theorem fine_parameter (hx : First x (9*k) a) (hy : First y (17*k) b)
    (hr : Van ((y^9-x^17)^3) (466*k)) :
    ∃ t u, First t k u ∧ Van (x^3-t^27) (34*k) ∧ Van (y-t^17) (22*k) := by
  have hh := hy.pow 8
  rw [show 8*(17*k) = 15*(9*k)+k by omega] at hh
  obtain ⟨t,ht,h⟩ := (hx.pow 15).divide17 hh (5*k)
  rw [sub_pow_char] at hr
  refine ⟨t,_,ht,?_,?_⟩
  · have h₁ := h.frob 3
    have h₂ := hr.raise ((hx.1.pow 17).pow 3) (by omega) 7
    apply (hx.pow 405).cancel17
    apply (((Van.zero (405*(9*k)+34*k)).sub (h₁.cut (by norm_num; omega))).sub
      (h₂.cut (by omega))).rewrite_poly
    ring
  · have h₁ := h.raise hh.1 (by omega) 16
    have h₂ := hy.1.mul (hr.raise ((hx.1.pow 17).pow 3) (by omega) 4)
    apply (hx.pow 255).cancel17
    apply (((Van.zero (255*(9*k)+22*k)).sub (h₁.cut (by omega))).sub
      (h₂.cut (by omega))).rewrite_poly
    ring

theorem fine_window (hx : First x (9*k) a)
    (ht : First t k u) (ha : Van (x^3-t^27) (34*k)) (hb : Van (y-t^17) (22*k))
    (p q : 𝔽) :
    Van (fine17 x y p q - t^459*(x^3-(startFine17 p q).comp t)) (498*k) := by
  have h₁ := (hx.1.pow 3).mul (hb.frob 3)
  have h₂ := (ha.raise (ht.1.pow 27) (by omega) 1).cube.cube
  have h₃ := (hb.raise (ht.1.pow 17) (by omega) 28).left (C p)
  have h₄ := ((hb.raise (ht.1.pow 17) (by omega) 17).mul (hx.1.pow 21)).left (C q)
  have h₅ := (((ht.1.pow 17).pow 18).mul (ha.raise (ht.1.pow 27) (by omega) 6)).left (C q)
  simp only [fine17,startFine17,sub_pow_char,add_comp,mul_comp,pow_comp,C_comp,X_comp]
  apply (((((h₁.cut (show 498*k ≤ 3*(9*k)+3^3*(22*k) by norm_num; omega)).sub
    (h₂.cut (by omega))).sub (h₃.cut (by omega))).sub (h₄.cut (by omega))).sub
    (h₅.cut (by omega))).rewrite_poly
  ring

end WittCarryAtlas.Ternary
