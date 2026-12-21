import WittCarryAtlas.Ternary.Compare17

/-! # Three pivot coefficients and the cleared residual -/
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

abbrev State17 := 𝔽 × 𝔽 × 𝔽

def update17 (i c : 𝔽) (v : State17) : State17 :=
  (v.1-c,v.2.1-i*v.1,v.2.2+i+v.1+i*v.2.1)

def bracket17 (x y : 𝒫) (v : State17) :=
  x^3-C v.1*y^2-C v.2.1*y*x^2-C v.2.2*x^4

def num17 (x y : 𝒫) (v : State17) :=
  x^3*(y^9-x^17)^3-C v.1*y^29-C v.2.1*y^28*x^2-C v.2.2*y^27*x^4

theorem num17_factor (x y : 𝒫) (v : State17) :
    num17 x y v = y^27*bracket17 x y v - x^54 := by
  rw [num17,sub_pow_char,bracket17]; ring

private theorem bracket_identity (x y : 𝒫) (i c : 𝔽) (hi : i ≠ 0) (v : State17) :
    (modA17 x y i c)^3-C (update17 i c v).1*(modB17 x y i)^2-
    C (update17 i c v).2.1*(modB17 x y i)*(x^3)^2-
    C (update17 i c v).2.2*(x^3)^4 = (bracket17 x y v)^3 := by
  simp only [update17,modA17,modB17,bracket17,sub_pow_char,add_pow_char,mul_pow,
    cube_const,map_add,map_mul,map_sub]
  have hs : (C i : 𝒫) ^ 2 = 1 := const_sq hi
  grind only

theorem bracket17_transport (hx : Van x (9*k)) (hy : Van y (17*k))
    (hz : Van (z-modA17 x y i c) (40*k)) (ht : Van (t-modB17 x y i) (68*k))
    (hz' : Van (z-x^3) (34*k)) (ht' : Van (t-y^3) (54*k)) (hi : i ≠ 0)
    (v : State17) :
    Van (bracket17 z t (update17 i c v) - (bracket17 x y v)^3) (112*k) := by
  let u := update17 i c v
  have ha := (hx.pow 3).cut (m := 27*k) (by omega)
  have hb := (hy.pow 3).cut (m := 51*k) (by omega)
  have h₁ := (ht.raise ((hb.sub (((hx.pow 6).left (C i)).cut (by omega))) :
    Van (modB17 x y i) (51*k)) (by omega) 1).left (C u.1)
  have h₂ := ((ht'.perturb hb (by omega)).mul (hz'.raise ha (by omega) 1)).left (C u.2.1)
  have h₃ := (ht.mul (ha.pow 2)).left (C u.2.1)
  have h₄ := (hz'.raise ha (by omega) 3).left (C u.2.2)
  rw [← bracket_identity x y i c hi v]
  apply (((((hz.cube.cut (show 112*k ≤ 3*(40*k) by omega)).sub
    (h₁.cut (by omega))).sub (h₂.cut (by omega))).sub (h₃.cut (by omega))).sub
    (h₄.cut (by omega))).rewrite_poly
  unfold bracket17 u
  ring

theorem At17.num_transport (hw : At17 w) (hd : depth w = 9*k)
    (hi : i ≠ 0) (hc : c ≠ 0) (v : State17) :
    Van (num17 (A (unitPair w i c)) (B (unitPair w i c)) (update17 i c v) -
      num17 (A w) (B w) v ^ 3) (1489*k) := by
  have he := hw.2
  have hx := (depth_first w).1.cut hd.ge
  have hy := (second_first w).1.cut (show 17*k ≤ secondDepth w by omega)
  obtain ⟨_,hd',he',_⟩ := hw.pair_step hi hc
  obtain ⟨hz,ht⟩ := hw.sharp hi hc
  have ha : Van (A (unitPair w i c)-A w^3) (34*k) := by
    have h₁ := (hy.pow 2).left (C c)
    have h₂ := (hy.left (C i*C c)).mul (hx.pow 2)
    have h₃ := (hx.pow 4).left (C (i-c))
    apply ((((hz.cut (show 34*k ≤ (9*depth w+1)/2 by omega)).sub
      (h₁.cut (by omega))).sub (h₂.cut (by omega))).add (h₃.cut (by omega))).rewrite_poly
    unfold modA17; ring
  have hb : Van (B (unitPair w i c)-B w^3) (54*k) := by
    apply ((ht.cut (show 54*k ≤ 4*secondDepth w by omega)).sub
      (((hx.pow 6).left (C i)).cut (by omega))).rewrite_poly
    unfold modB17; ring
  have h₀ := bracket17_transport hx hy (hz.cut (by omega)) (ht.cut (by omega)) ha hb hi v
  have h₁ := ((second_first (unitPair w i c)).1.pow 27).mul h₀
  have h₂ : Van (bracket17 (A w) (B w) v) (27*k) :=
    ((((hx.pow 3).cut (by omega)).sub (((hy.pow 2).left _).cut (by omega))).sub
      (((hy.left _).mul (hx.pow 2)).cut (by omega))).sub (((hx.pow 4).left _).cut (by omega))
  have h₃ := (hb.frob 3).mul (h₂.pow 3)
  have h₄ := (ha.raise (hx.pow 3) (by omega) 1).frob 3
  rw [num17_factor,num17_factor,sub_pow_char,mul_pow]
  apply (((h₁.cut (show 1489*k ≤ 27*secondDepth (unitPair w i c)+112*k by omega)).add
    (h₃.cut (by norm_num; omega))).sub (h₄.cut (by norm_num; omega))).rewrite_poly
  ring

end WittCarryAtlas.Ternary
