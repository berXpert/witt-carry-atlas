import WittCarryAtlas.Boundary16.Delay

/-! The boundary tests on actual normalized Witt responses. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Boundary16
open Witt Ternary First16
open Transport (P win)

def xRow (z : Word) (c : ZMod 3) := C c * A z
def yRow (z : Word) (c : ZMod 3) := C c * B z
def delayed (w : Word) (c : ZMod 3) := C c * A (w ++ [-c])
def child (w : Word) (c : ZMod 3) := A (w ++ [c,c,c])
def boundaryHead (z w : Word) (c : ZMod 3) := head (xRow z c) (yRow z c) (delayed w c)
def Tested (z w : Word) (c : ZMod 3) (r m : ℕ) :=
  Fork (xRow z c) (yRow z c) (delayed w c) (C c * child w c) r m

variable {z w : Word} {h c : ZMod 3} {m r j : ℕ}

theorem unscale {a : P} (hc : IsSign c) (ha : HasOrder (C c * a) m) : HasOrder a m := by
  have hn : c ≠ 0 := by rcases hc with h | h <;> simp [h]
  unfold HasOrder at *
  rwa [trailingDegree_mul, trailingDegree_C hn, zero_add] at ha

theorem tested_delay (hc : IsSign c) (t : Tested z w c r m) (hj : 16*j < 15*r)
    (hh : HasOrder (boundaryHead z w c) (15*r+j)) :
    HasOrder (child w c) (m+(15*r+j)) :=
  unscale hc ((Fork.exact_delay t hj hh).1)

/-- The next normalized Y has the opposite cubed leading term by the
Witt unit formula and the index-one numerical window. -/
theorem next_y (hc : IsSign c) (hu : IsSign h) (hw : 18*r ≤ win z 1)
    (t : Tested z (z ++ [h]) c r m) :
    Transport.Van (9*r+1) (yRow ((z ++ [h]) ++ [c]) (-c) + yRow z c ^ 3) := by
  unfold Tested at t
  have hr := t.pos
  have hm := t.boundary
  have ha : HasOrder (A z) (2*r) := unscale hc t.hx
  have hb : HasOrder (B z) (3*r) := unscale hc t.hy
  have he : HasOrder (A ((z++[h])++[-c])) m := unscale hc t.he
  have ho : HasOrder (A (z++[h])) (3*r) := by
    rw [A, U_append_sign z hu]
    have hy := order_of_ne ha hb (by omega) hu
    rwa [min_eq_left (by omega : 3*r ≤ 2*(2*r))] at hy
  have ht := (fork hc ho (by omega) he).1
  have hv : 9*r+1 ≤ win (z++[h]) 0 := by
    have hn : h ≠ 0 := by rcases hu with u|u <;> simp [u]
    rw [Transport.win_append, natTrailingDegree_eq_of_trailingDegree_eq_some ha,
      Transport.cap, if_neg hn]
    norm_num [Transport.lim]
    omega
  have v := Binary16.unit_cube ho ht hv (by omega) (by omega) hc
  have va : Transport.Van (2*r) (A z) := ha.ge
  have vd : Transport.Van (4*r) (A (z++[h])-B z) := by
    rw [A, U_append_sign z hu, sub_right_comm, sub_self, zero_sub, ← neg_mul]
    exact ((va.pow 2).scale _).lower (by omega)
  have v1 : Transport.Van (3*r) (A (z++[h])) := ho.ge
  have v2 : Transport.Van (3*r) (B z) := hb.ge
  have vv := v.add ((v1.powdiff v2 vd 2).lower (by omega))
  rw [sub_add_sub_cancel] at vv
  have hs : (C c : P)^3 = C c := by
    rw [← map_pow, show c^3 = c from (by decide : ∀ b : ZMod 3, b^3=b) c]
  rw [yRow, yRow, map_neg, mul_pow, hs]
  convert vv.scale (-C c) using 1
  ring

def left : Word := [1,2,2,1,1,2]
def right : Word := [2,1,1,2,2,1]

theorem delays_411_407
    (l : Tested left (left++[2]) 1 18 135)
    (r : Tested right (right++[1]) (-1) 18 135)
    (hl : HasOrder (boundaryHead left (left++[2]) 1) 276)
    (hr : HasOrder (boundaryHead right (right++[1]) (-1)) 272) :
    HasOrder (child (left++[2]) 1) 411 ∧ HasOrder (child (right++[1]) (-1)) 407 :=
  ⟨tested_delay (j := 6) (Or.inl rfl) l (by decide) hl,
   tested_delay (j := 2) (Or.inr rfl) r (by decide) hr⟩

theorem no_second_pass (hc : IsSign c) (hu : IsSign h) (hw : 18*r ≤ win z 1)
    (t : Tested z (z ++ [h]) c r m)
    (u : Tested ((z ++ [h]) ++ [c]) (((z ++ [h]) ++ [c]) ++ [c]) (-c) (3*r) (3*m))
    (hy : (yRow z c).coeff (3*r) = 1) :
    HasOrder (child (z ++ [h]) c) (3*m) ∧
    Transport.Van (3*(3*m)+1) (child (((z ++ [h]) ++ [c]) ++ [c]) (-c)) := by
  obtain ⟨hf,hg⟩ := Fork.no_two_passes t u hy (next_y hc hu hw t)
  refine ⟨unscale hc hf, ?_⟩
  have hn : -c ≠ 0 := by rcases hc with e | e <;> simp [e]
  unfold Transport.Van at *
  rwa [trailingDegree_mul, trailingDegree_C hn, zero_add] at hg

end WittCarryAtlas.Boundary16
