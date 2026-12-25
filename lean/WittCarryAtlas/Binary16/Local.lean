import WittCarryAtlas.Precision16.Shift
import WittCarryAtlas.First16.Skip

/-! Precision and unit estimates for two possible ternary continuations. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binary16
open Witt Ternary
open Transport (win win_two win_append exact_add P window_agreement)
open First16 (Word fork opposite)
variable {w : Word} {a s : ZMod 3} {d m e k : ℕ}

theorem aux_cube (ha : HasOrder (A w) d) (hb : HasOrder (B w) e)
    (hw : k ≤ win w 0) (hk : k ≤ 4*d) (he : k ≤ 3*e) :
    Transport.Van k (auxC w - A w^3) := by
  apply le_order_iff.mpr
  intro i hi
  have h := ghost_two_C_of_van w (N := i) (n := d) (m := e) ha.ge hb.ge
    (by omega) (by omega)
  have t : Through i (Polynomial.expand ℚ 3 (wordGhost w 0)) (A w^3) := by
    rw [← expand_cube]
    intro j hj
    rw [coeff_expand (by decide : 0 < 3), coeff_expand (by decide : 0 < 3)]
    split
    · exact Through.start w i _ (by omega)
    · exact ⟨0, by simp, by simp⟩
  exact le_order_iff.mp (h.unique (t.transfer (window_agreement w 0 i (by omega)))) i (by omega)

theorem unit_cube (ha : HasOrder (A w) d) (hb : HasOrder (B w) e)
    (hw : k ≤ win w 0) (hk : k ≤ 4*d) (he : k ≤ 3*e) (hs : IsSign s) :
    Transport.Van k (B (w ++ [s]) - A w^3) := by
  have va : Transport.Van d (A w) := ha.ge
  have vb : Transport.Van e (B w) := hb.ge
  rw [B_append_sign w hs]
  rw [show auxC w + C s * A w ^ 4 + A w ^ 5 - A w ^ 7 - C s * A w ^ 8 +
      C s * A w ^ 2 * B w ^ 2 - A w ^ 4 * B w - A w^3 =
      auxC w - A w^3 + C s * A w ^ 4 + A w ^ 5 - A w ^ 7 - C s * A w ^ 8 +
      C s * (A w ^ 2 * B w ^ 2) - A w ^ 4 * B w by ring]
  have h := aux_cube ha hb hw hk he
  refine Transport.Van.sub (Transport.Van.add (Transport.Van.sub (Transport.Van.sub
    (Transport.Van.add (h.add ?_) ?_) ?_) ?_) ?_) ?_
  · exact ((va.pow 4).scale _).lower hk
  · exact (va.pow 5).lower (by omega)
  · exact (va.pow 7).lower (by omega)
  · exact ((va.pow 8).scale _).lower (by omega)
  · exact (((va.pow 2).mul (vb.pow 2)).scale _).lower (by omega)
  · exact ((va.pow 4).mul vb).lower (by omega)

structure Seed (w : Word) (a : ZMod 3) (d m : ℕ) : Prop where
  unit : IsSign a
  low : 2*d < m
  high : 3*m < 7*d
  depth : HasOrder (A w) d
  delay : HasOrder (A (w ++ [-a])) m
  zero : 4*d ≤ win w 0
  one : 7*d ≤ win w 1

theorem Seed.fast (h : Seed w a d m) :
    HasOrder (B w) (2*d) ∧ HasOrder (A (w ++ [a])) (2*d) :=
  fork h.unit h.depth h.low h.delay

theorem Seed.windows (h : Seed w a d m) (hs : IsSign s) :
    7*d ≤ win (w++[a]) 0 ∧
    4*(3*d) ≤ win ((w++[a])++[s]) 0 ∧ 7*(3*d) ≤ win ((w++[a])++[s]) 1 := by
  have hn : a ≠ 0 := by rcases h.unit with e|e <;> simp [e]
  have hp : s ≠ 0 := by rcases hs with e|e <;> simp [e]
  have h0 : 3*win w 0 ≤ win w 2 := win_two w 0
  have h1 : 3*win w 1 ≤ win w 3 := win_two w 1
  have := h.zero
  have hu := h.one
  simp only [win_append, Transport.cap, if_neg hn, if_neg hp,
    natTrailingDegree_eq_of_trailingDegree_eq_some h.depth,
    natTrailingDegree_eq_of_trailingDegree_eq_some h.fast.2]
  norm_num [Transport.lim]
  omega

theorem cube_order {f : P} (hf : HasOrder f m) : HasOrder (f^3) (3*m) := by
  rw [show f^3 = f^2*f by ring, show 3*m = 2*m+m by omega]
  exact hf.sq.mul hf

theorem Seed.middle (h : Seed w a d m) :
    HasOrder (B (w ++ [a])) (3*d) := by
  have hl := h.low
  have hu := h.high
  have hY := unit_cube h.depth h.fast.1 h.zero le_rfl (by omega) h.unit
  have ht := exact_add (cube_order h.depth) (hY.lower (by omega))
  rwa [add_sub_cancel] at ht

end WittCarryAtlas.Binary16
