import WittCarryAtlas.Ternary.OpposedLabels
import WittCarryAtlas.Ternary.OpposedWindows

/-! # Normalizing the odd and even errors at a common scale -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)


theorem ternary_square (x y : 𝒫) : (x+y)^2 = x^2-x*y+y^2 := by
  have h : (3 : 𝒫) = 0 := CharP.cast_eq_zero _ 3
  linear_combination x*y*h

def errE (u y z : 𝒫) (m : 𝔽) := u - C m * y^4 - z
def errJ (o y : 𝒫) (a : 𝔽) := o + C a * y^2

def mix (a b h m : 𝔽) (y z D V : 𝒫) :=
  C (b-h*m^2)*y^4 + C (h*m)*z + C (h*m)*D - C (a*b)*V

variable {a b c h m : 𝔽} {u o u' o' y z : 𝒫} {p : ℕ}

private theorem odd_error (ha : a ≠ 0)
    (hy : Van y (2*p)) (hz : Van z (9*p)) (hj : Van (errJ o y a) (5*p))
    (hd : Van (errE u y z m) (9*p))
    (ho : Van (o' - (o^3+C b*o^4-C h*u^2)) (18*p)) :
    Van (errJ o' (y^3) a -
      (errJ o y a ^ 3 + y^4 * mix a b h m y z (errE u y z m) (y^2*errJ o y a))) (18*p) := by
  have ha2 : (C a : 𝒫)^2 = 1 := by rw [← map_pow, unit_sq ha, map_one]
  have h0 : Van o (4*p) := by
    have ht := (hj.cut (show 4*p ≤ 5*p by omega)).sub (((hy.pow 2).left (C a)).cut (by omega))
    simpa [errJ] using ht
  have h1 := (((hj.pow 3).mul h0).left (C b)).cut (show 18*p ≤ 3*(5*p)+4*p by omega)
  have h2 := (((hz.add hd).pow 2).left (C h)).cut (show 18*p ≤ 2*(9*p) by omega)
  convert (ho.add h1).sub h2 using 1
  unfold mix errJ errE
  rw [add_pow_char, mul_pow, cube_const]
  simp only [map_sub, map_mul, map_pow]
  have hs := ternary_square (C m*y^4) (z + (u-C m*y^4-z))
  rw [show C m*y^4 + (z+(u-C m*y^4-z)) = u by ring] at hs
  rw [hs]
  linear_combination C b*y^8*ha2

private theorem even_error (ha : a ≠ 0)
    (hj : Van (errJ o' (y^3) a) (15*p))
    (he : Van (u' - (u^3-C c*o'^2)) (30*p)) (m : 𝔽) (z : 𝒫) :
    Van (errE u' (y^3) (z^3) (m-c) -
      (errE u y z m ^ 3 - C (a*c)*((y^3)^2*errJ o' (y^3) a))) (30*p) := by
  have ha2 : (C a : 𝒫)^2 = 1 := by rw [← map_pow, unit_sq ha, map_one]
  have ht := ((hj.pow 2).left (C c)).cut (show 30*p ≤ 2*(15*p) by omega)
  convert he.sub ht using 1
  unfold errE errJ
  rw [sub_pow_char, sub_pow_char, mul_pow, cube_const, ternary_square o', map_sub, map_mul]
  have h3 : (3 : 𝒫) = 0 := CharP.cast_eq_zero _ 3
  linear_combination 2*C c * (y^3)^4 * ha2 + C c * y^12 * h3

def labelsE (Y Z : 𝒫) (a b : 𝔽) (l : Steps) :=
  realize Y Z l.length (transferState a b 1 0 l).1 (transferState a b 0 1 l).1
def labelsV (Y Z : 𝒫) (a b : 𝔽) (l : Steps) :=
  realize Y Z l.length (transferState a b 1 0 l).2 (transferState a b 0 1 l).2

theorem labels_step (Y Z : 𝒫) (a b h c : 𝔽) (l : Steps) :
    let y := Y^(3^l.length)
    let z := Z^(3^l.length)
    labelsV Y Z a b ((h,c)::l) = labelsV Y Z a b l ^ 3 +
      y^10 * mix a (endDigit b l) h (balance a b l) y z
        (labelsE Y Z a b l) (labelsV Y Z a b l) ∧
    labelsE Y Z a b ((h,c)::l) = labelsE Y Z a b l ^ 3 - C (a*c)*labelsV Y Z a b ((h,c)::l) := by
  have hu := transfer_bounds a b 1 0 l
  have ht := transfer_bounds a b 0 1 l
  dsimp only
  constructor
  · unfold labelsV labelsE
    simp only [transferState, List.length_cons, realize_add, realize_shift,
      realize_cube Y Z hu.2.1 ht.2.1]
    unfold increment mix
    rw [realize_sub, realize_add, realize_scale, realize_scale, realize_const]
    simp only [mul_zero, mul_one, zero_add, add_zero, ← pow_mul]
    ring
  · unfold labelsE labelsV
    simp only [transferState, List.length_cons, realize_sub, realize_scale,
      realize_cube Y Z hu.1 ht.1]

/-- The factor y² puts the odd error on the same scale as the even one. -/
def tracks (a m : 𝔽) (p : ℕ) (y z o u E V : 𝒫) :=
  Van (errJ o y a) (5*p) ∧ Van (errE u y z m) (9*p) ∧
  Van (errE u y z m - E) (10*p) ∧ Van (y^2 * errJ o y a - V) (10*p)

theorem tracks_step (ha : a ≠ 0) (hy : Van y (2*p)) (hz : Van z (9*p))
    (ho : Van (o' - (o^3+C b*o^4-C h*u^2)) (18*p))
    (he : Van (u' - (u^3-C c*o'^2)) (30*p))
    {E V : 𝒫} (ht : tracks a m p y z o u E V) :
    let V' := V^3 + y^10 * mix a b h m y z E V
    tracks a (m-c) (3*p) (y^3) (z^3) o' u' (E^3-C (a*c)*V') V' := by
  obtain ⟨hj,hd,hD,hV⟩ := ht
  have hh := odd_error ha hy hz hj hd ho
  let D := errE u y z m
  let J := errJ o y a
  let M := mix a b h m y z D (y^2*J)
  have hM : Van M (8*p) := by
    unfold M mix
    exact (((((hy.pow 4).left _).cut (by omega)).add ((hz.left _).cut (by omega))).add
      ((hd.left _).cut (by omega))).sub ((((hy.pow 2).mul hj).left _).cut (by omega))
  have hj' : Van (errJ o' (y^3) a) (15*p) := by
    have hx := ((hj.pow 3).cut (show 15*p ≤ 3*(5*p) by omega)).add
      (((hy.pow 4).mul hM).cut (by omega))
    simpa only [M, D, J, sub_add_cancel] using (hh.cut (show 15*p ≤ 18*p by omega)).add hx
  have hV' : Van ((y^3)^2*errJ o' (y^3) a - (V^3+y^10*mix a b h m y z E V)) (30*p) := by
    have hx := (((hy.pow 3).pow 2).mul hh).cut (show 30*p ≤ 2*(3*(2*p))+18*p by omega)
    have hw := ((hy.pow 10).mul ((hD.left (C (h*m))).sub (hV.left (C (a*b))))).cut
      (show 30*p ≤ 10*(2*p)+10*p by omega)
    convert (hx.add (hV.cube.cut (by omega))).add hw using 1
    unfold mix
    ring
  have hh' := even_error ha hj' he m z
  have hd' : Van (errE u' (y^3) (z^3) (m-c)) (27*p) := by
    have hx := ((hd.pow 3).cut (show 27*p ≤ 3*(9*p) by omega)).sub
      (((((hy.pow 3).pow 2).mul hj').left (C (a*c))).cut (by omega))
    simpa only [sub_add_cancel] using (hh'.cut (show 27*p ≤ 30*p by omega)).add hx
  dsimp only [tracks]
  rw [show 5*(3*p)=15*p by omega, show 9*(3*p)=27*p by omega, show 10*(3*p)=30*p by omega]
  refine ⟨hj',hd',hh'.trans ?_,hV'⟩
  convert (hD.cube.cut (show 30*p ≤ 3*(10*p) by omega)).sub (hV'.left (C (a*c))) using 1
  ring

end WittCarryAtlas.Ternary
