import WittCarryAtlas.High16.Remainder
import WittCarryAtlas.Residue16.Bridge

/-! A numeric ghost cutoff implies the Chapter 16 series window on actual words. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Witt Ternary Transport Descent16

structure Tie (w : List (ZMod 3)) (m : ℕ) : Prop where
  pos : 0 < m
  first : HasOrder (A w) m
  second : HasOrder (B w) (2*m)
  cutoff : 4*m < win w 0
  windows : Windows w m

variable {w : List (ZMod 3)} {m : ℕ} {b : ZMod 3}

theorem Tie.stem (h : Tie w m) : Stem (series (A w)) (series (B w)) m :=
  read_stem h.pos h.first h.second

theorem Tie.zero_first (h : Tie w m) : HasOrder (A (w++[0])) m := by
  have hp := h.pos
  have vf : Van (2*m) (B w) := h.second.ge
  rw [A,U_append_zero]
  exact exact_add h.first (vf.lower (by omega))

theorem Tie.correct (h : Tie w m) : Correct w m (2*m) :=
  seed_correct w m (2*m) h.first h.second (by have := h.pos; omega)
    (by have := h.cutoff; omega)

theorem Tie.window (h : Tie w m) :
    Window (series (A w)) (series (B w)) (series (A (w++[0])))
      (series (B (w++[0]))) (series (auxC (w++[0]))) m := by
  have hp := h.pos
  have va : Van m (A w) := h.first.ge
  have vf : Van (2*m) (B w) := h.second.ge
  have hx : A (w++[0]) = A w+B w := U_append_zero w
  refine ⟨by rw [hx,series_add],?_,?_⟩
  · rw [← series_cube,← series_sub,← series_mul,← series_mul]
    apply approx_of_van
    rw [B_append_zero,hx,add_pow_char]
    have hc := h.correct
    unfold Correct at hc
    rw [show (A w ^ 3 + B w ^ 3 - (auxC w - A w * B w * (A w + B w))) -
        A w * B w * (A w + B w) =
        B w^3 + A w^5 - (auxC w - A w^3 + A w^5) by ring]
    exact (((vf.pow 3).lower (by omega)).add ((va.pow 5).lower (by omega))).sub
      (hc.lower (by omega))
  · rw [← series_cube]
    exact approx_of_van ((shift_bound w m h.windows h.first h.second).lower (by omega))

theorem Tie.zero_second (h : Tie w m) : Van (3*m) (B (w++[0])) := by
  have vx : Van m (A (w++[0])) := h.zero_first.ge
  have va : Van m (A w) := h.first.ge
  have vf : Van (2*m) (B w) := h.second.ge
  have hc := h.correct
  unfold Correct at hc
  rw [B_append_zero,← show A (w++[0]) = A w+B w from U_append_zero w,
    show auxC w = (auxC w-A w^3+A w^5)-A w^5+A w^3 by ring]
  exact (((hc.lower (by omega)).sub ((va.pow 5).lower (by omega))).add (va.pow 3)).sub
    (((va.mul vf).mul vx).lower (by omega))

theorem Tie.repeat (h : Tie w m) (hb : IsSign b) :
    Approx (series (A ((w++[0])++[b,b])))
      (Descent16.response (series (A (w++[0]))) (series (B (w++[0])))
        (series (auxC (w++[0]))) b) (6*m) := by
  have hp := h.pos
  rw [Descent16.response,← series_cube,← series_sq,← series_sq,← series_scale,
      ← series_sub,← series_mul,← series_add,← series_sub,A_repeat_sign _ hb]
  apply approx_of_van
  exact (short_repeat (u:=auxC (w++[0])) (c:=C b) (m:=m)
    (x:=A (w++[0])) h.zero_first.ge h.zero_second).lower (by omega)

theorem Tie.delayed (h : Tie w m) (hb : IsSign b) :
    Head (series (A ((w++[0,b])++[b]))) (6*m) (-(B w).coeff (2*m) - b) := by
  rw [show (w++[0,b])++[b] = (w++[0])++[b,b] by simp]
  exact (leading h.stem h.window b).transfer (h.repeat hb)

theorem Tie.child_head (h : Tie w m) (hb : IsSign b) :
    Head (series (A (w++[0,b]))) (2*m) (-b) := by
  rw [show w++[0,b] = (w++[0])++[b] by simp]
  exact (High16.shift h.stem h.window (read_sign _ hb)).2

theorem Tie.child (h : Tie w m) (hb : IsSign b) :
    Tie (w++[0,b]) (2*m) ∧ (B (w++[0,b])).coeff (2*(2*m)) = b := by
  have hp := h.pos
  have hn : b ≠ 0 := by rcases hb with rfl|rfl <;> simp
  have he := h.delayed hb
  rw [read_sign _ hb] at he
  obtain ⟨s,eq⟩ := inherited h.pos (b:=b) hn (h.child_head hb) he
  refine ⟨⟨by omega,hasOrder_iff.mpr s.first,hasOrder_iff.mpr s.second,?_,
    h.windows.step hb h.first h.second hp⟩,eq⟩
  rw [show w++[0,b] = (w++[0])++[b] by simp,win_append,win_append]
  simp only [cap,if_neg hn,if_true,natTrailingDegree_eq_of_trailingDegree_eq_some h.first,
    natTrailingDegree_eq_of_trailingDegree_eq_some h.zero_first]
  have h2 := h.windows.2
  norm_num [lim]
  omega

end WittCarryAtlas.High16
