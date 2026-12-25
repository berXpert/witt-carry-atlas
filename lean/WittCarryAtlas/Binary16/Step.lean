import WittCarryAtlas.Binary16.Local

/-! Either second sign gives the same tripling of depth and delay. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binary16
open Witt Ternary
open Transport (exact_add P)
open First16 (Word opposite)
variable {w : Word} {a s : ZMod 3} {d m : ℕ}

theorem fast_cube (w : Word) (ha : IsSign a) :
    A (w ++ [a]) ^ 3 = A (w ++ [-a]) ^ 3 + C a * (A w ^ 3)^2 := by
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have he : A (w ++ [a]) = A (w ++ [-a]) + C a * A w^2 := by
    rw [show A (w ++ [a]) = _ from U_append_sign w ha,
      show A (w ++ [-a]) = _ from U_append_sign w (opposite ha), map_neg]
    linear_combination (-C a * A w ^ 2) * h3
  have hc : (C a : P)^3 = C a := by
    rw [← map_pow, show a^3 = a from (by decide : ∀ u : ZMod 3, u^3=u) a]
  rw [he, add_pow_char, mul_pow, hc]
  ring

theorem Seed.step (h : Seed w a d m) (hs : IsSign s) :
    Seed ((w++[a])++[s]) (-a) (3*d) (3*m) := by
  let z := w ++ [a]
  let u := z ++ [s]
  have hl := h.low
  have hu := h.high
  obtain ⟨hw,hw0,hw1⟩ := h.windows hs
  have vx : Transport.Van (2*d) (A z) := h.fast.2.ge
  have hy : Transport.Van (4*d) (B z - A w^3) :=
    unit_cube h.depth h.fast.1 h.zero le_rfl (by omega) h.unit
  have hv : Transport.Van (4*d) (A u - A w^3) := by
    rw [show A u = _ from U_append_sign z hs, sub_right_comm]
    exact hy.sub (((vx.pow 2).scale _).lower (by omega))
  have ho : HasOrder (A u) (3*d) := by
    have ht := exact_add (cube_order h.depth) (hv.lower (by omega))
    rwa [add_sub_cancel] at ht
  have hb : Transport.Van (7*d) (B u - A z^3) :=
    unit_cube h.fast.2 h.middle hw (by omega) (by omega) hs
  have vv : Transport.Van (3*d) (A u) := ho.ge
  have vc : Transport.Van (3*d) (A w^3) := (cube_order h.depth).ge
  have hp : Transport.Van (7*d) ((A u)^2-(A w^3)^2) :=
    (vv.powdiff vc hv 1).lower (by omega)
  have he : Transport.Van (7*d) (A (u ++ [a]) - A (w ++ [-a]) ^ 3) := by
    have hq := hb.sub (hp.scale (C a))
    rw [show A z^3 = _ from fast_cube w h.unit] at hq
    rw [show A (u ++ [a]) = _ from U_append_sign u h.unit]
    convert hq using 1
    ring
  have hd := exact_add (cube_order h.delay) (he.lower hu)
  rw [add_sub_cancel] at hd
  refine ⟨opposite h.unit, by omega, by omega, ho, ?_, hw0, hw1⟩
  rw [neg_neg]
  exact hd

end WittCarryAtlas.Binary16
