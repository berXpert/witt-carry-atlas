import WittCarryAtlas.Ternary.FineTransport17

/-! # Finite model survivors for all long-test coefficients -/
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

theorem primitive_fine (hp : p ≠ 0) (q : 𝔽) :
    Primitive17 (startFine17 p q,X^51) 3 6 := by
  have h₁ := ((first_X17 27).plus_high ((first_X17 34).1.left (C p)) (by decide)).plus_high
    ((first_X17 36).1.left (C q)) (by decide)
  refine ⟨⟨_,h₁⟩,⟨_,first_X17 51⟩,?_,33,p*1,rfl,?_⟩
  · change derivative (X^51 : 𝒫) = 0
    rw [derivative_X_pow,show (↑(51:ℕ):𝔽) = 0 by decide,map_zero,zero_mul]
  · change First (derivative (startFine17 p q)) 33 _
    rw [startFine17,map_add,map_add,derivative_C_mul,derivative_C_mul,derivative_X_pow,
      derivative_X_pow,derivative_X_pow,show (↑(27:ℕ):𝔽) = 0 by decide,
      show (↑(34:ℕ):𝔽) = 1 by decide,show (↑(36:ℕ):𝔽) = 0 by decide]
    simp only [map_zero,map_one,zero_mul,one_mul,mul_zero,zero_add,add_zero]
    exact (first_X17 33).scale hp

theorem model17_cube (x y : 𝒫) (ds : Steps) :
    model17 (x^3) (y^3) ds = ((model17 x y ds).1^3,(model17 x y ds).2^3) := by
  induction ds with
  | nil => rfl
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    simp only [model17,ih,modA17,modB17,add_pow_char,sub_pow_char,mul_pow,cube_const]
    congr 1 <;> ring

theorem res17_cube (x y : 𝒫) (ds : Steps) :
    res17 (model17 (x^3) (y^3) ds) = res17 (model17 x y ds)^3 := by
  rw [model17_cube]
  simp only [res17,sub_pow_char]
  ring

private theorem cube_at (h : x.coeff n ≠ 0) : (x^3).coeff (3*n) ≠ 0 := by
  rwa [← expand_cube,coeff_expand (by decide : 0 < 3),if_pos (dvd_mul_right _ _),
    Nat.mul_div_cancel_left _ (by decide)]

private theorem constant_model (hq : q ≠ 0) :
    ((X^17)^9-(X^9+C q*X^12)^17 : 𝒫).coeff 156 ≠ 0 := by
  let f : 𝒫 := X^3+C q*X^4
  have hf := (first_X17 3).plus_high ((first_X17 4).1.left (C q)) (by decide)
  have hg : First (derivative f) 3 (q*1) := by
    rw [show f = X^3+C q*X^4 by rfl,map_add,derivative_C_mul,derivative_X_pow,
      derivative_X_pow,show (↑(3:ℕ):𝔽) = 0 by decide,show (↑(4:ℕ):𝔽) = 1 by decide,
      map_zero,map_one,zero_mul,one_mul,zero_add]
    exact (first_X17 3).scale hq
  have ht : First (derivative ((X^51 : 𝒫)-f^17)) 51 (1^16*(q*1)) := by
    have hz := derivative_res17 f 0
    rw [zero_pow (by decide : 9 ≠ 0),map_sub,map_zero] at hz
    rw [map_sub,derivative_X_pow,show (↑(51:ℕ):𝔽) = 0 by decide,map_zero,zero_mul,hz]
    exact (hf.pow 16).mul hg
  have he : (X^17)^9-(X^9+C q*X^12)^17 = ((X^51 : 𝒫)-f^17)^3 := by
    have hh : f^3 = X^9+C q*X^12 := by
      unfold f
      rw [add_pow_char,mul_pow,cube_const]; ring
    rw [sub_pow_char,show (f^17)^3 = (f^3)^17 by ring,hh,show (X^51 : 𝒫)^3 = (X^17)^9 by ring]
  rw [he]; exact cube_at (derivative_obstruct ht).1

theorem fine_survives (hd : validSteps ds) (h : ds ≠ [] ∨ p ≠ 0 ∨ q ≠ 0) :
    ∃ n < 471*3^ds.length, (res17 (model17 (startFine17 p q) (X^51) ds)).coeff n ≠ 0 := by
  have ht : 0 < 3^ds.length := by positivity
  by_cases hp : p ≠ 0
  · have hv := ((primitive_fine hp q).iterate (by decide) hd).orders.2.2.1
    exact ⟨157*(3^ds.length*3)-6+1,by omega,hv⟩
  push Not at hp
  subst p
  have he : startFine17 0 q = (X^9+C q*X^12)^3 := by
    rw [startFine17,add_pow_char,mul_pow,cube_const,map_zero]; ring
  rw [he,show (X^51 : 𝒫) = (X^17)^3 by ring,res17_cube]
  by_cases hn : ds = []
  · subst ds
    exact ⟨468,by decide,cube_at (constant_model (by tauto))⟩
  have ha := (first_X17 9).plus_high ((first_X17 12).1.left (C q)) (by decide)
  have hv := (model17_positive ha (first_X17 17) hd hn).orders.2.2.1
  exact ⟨3*(157*3^ds.length-6+1),by omega,cube_at hv⟩

end WittCarryAtlas.Ternary
