import WittCarryAtlas.Shared16.Head
import WittCarryAtlas.First16.Horizon

/-! Shared prefix and signed gaps for the two endpoint shapes. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Shared16
open Witt First16 Transport
open Ternary (IsSign A_repeat_sign)

def short (v : Word) (a : ZMod 3) := v ++ [a,-a,-a,0,a]
def long (v : Word) (a s : ZMod 3) := v ++ [a,a,s,-a,-a]

variable {v : Word} {a b s : ZMod 3} {d j k : ℕ}

theorem change_sign (ha : IsSign a) (hb : IsSign b)
    (ht : HasOrder (A v) d) (hy : Van (3*d) (B v)) :
    Van (6*d) (A (v ++ [b,b]) - A (v ++ [a,a])) := by
  rw [show A (v ++ [b,b]) - A (v ++ [a,a]) =
    (C a - C b) * (B v^2 + A v^8 - A v^2*B v^2) by
      rw [A_repeat_sign v hb, A_repeat_sign v ha]; ring]
  have vt : Van d (A v) := ht.ge
  refine Van.scale ?_ _
  exact (((hy.pow 2).lower (by omega)).add ((vt.pow 8).lower (by omega))).sub
    (((vt.pow 2).mul (hy.pow 2)).lower (by omega))

structure Seed (v : Word) (a : ZMod 3) (d j : ℕ) : Prop where
  sign : IsSign a
  bound : 3*j < 2*d
  t : HasOrder (A v) d
  y : Van (3*d) (B v)
  head : HasOrder (A (v ++ [a,a]) + A v^5) (5*d+j)

theorem Seed.flip (h : Seed v a d j) (hb : IsSign b) : Seed v b d j := by
  refine ⟨hb,h.bound,h.t,h.y,?_⟩
  have hs := h.bound
  have e := exact_add h.head ((change_sign h.sign hb h.t h.y).lower (by omega))
  rwa [add_right_comm, add_sub_cancel] at e

structure Expansions (v : Word) (a s : ZMod 3) (d : ℕ) : Prop where
  ds : HasOrder (A (short v a)) (12*d)
  dl : HasOrder (A (long v a s)) (18*d)
  fs : Van (40*d) (A (short v a ++ [a]) -
    (A v^24*A (v ++ [a,a])^3 + A v^34*A (v ++ [a,a]) - A v^39))
  fl : Van (47*d) (A (long v a s ++ [a]) -
    (A (v ++ [a,a])^9 + A v^30*A (v ++ [a,a])^3 - A v^45))

theorem delays (h : Seed v a d j) (e : Expansions v a s d) :
    HasOrder (A (short v a ++ [a])) (39*d+j) ∧
    HasOrder (A (long v a s ++ [a])) (45*d+3*j) := by
  have hs := h.bound
  exact ⟨short_order h.t h.head (by omega) e.fs, long_order h.t h.head hs e.fl⟩

theorem ties (h : Seed v a d j) (e : Expansions v a s d) :
    (HasOrder (B (short v a)) (24*d) ∧ HasOrder (A (short v a ++ [-a])) (24*d)) ∧
    (HasOrder (B (long v a s)) (36*d) ∧ HasOrder (A (long v a s ++ [-a])) (36*d)) := by
  have hs := h.bound
  obtain ⟨sf,lf⟩ := delays h e
  rw [show 24*d = 2*(12*d) by omega, show 36*d = 2*(18*d) by omega]
  exact ⟨fork (opposite h.sign) e.ds (k:=39*d+j) (by omega) (by rwa [neg_neg]),
    fork (opposite h.sign) e.dl (k:=45*d+3*j) (by omega) (by rwa [neg_neg])⟩

def gap (w : Word) (a : ZMod 3) : ℤ :=
  ((A (mirror w ++ [-a])).natTrailingDegree : ℤ) - (A (w ++ [a])).natTrailingDegree

theorem triple (h : Seed v a d j) (hm : Seed (mirror v) (-a) d k)
    (e : Expansions v a s d) (em : Expansions (mirror v) (-a) (-s) d) :
    gap (short v a) a = (k:ℤ)-j ∧ gap (long v a s) a = 3*gap (short v a) a := by
  obtain ⟨sf,lf⟩ := delays h e
  obtain ⟨sm,lm⟩ := delays hm em
  unfold gap
  rw [show mirror (short v a) = short (mirror v) (-a) by simp [short,mirror],
      show mirror (long v a s) = long (mirror v) (-a) (-s) by simp [long,mirror],
      natTrailingDegree_eq_of_trailingDegree_eq_some sf,
      natTrailingDegree_eq_of_trailingDegree_eq_some sm,
      natTrailingDegree_eq_of_trailingDegree_eq_some lf,
      natTrailingDegree_eq_of_trailingDegree_eq_some lm]
  omega

end WittCarryAtlas.Shared16
