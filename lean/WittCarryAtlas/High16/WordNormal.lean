import WittCarryAtlas.High16.NormalForm

/-! The ordinary, short and general tests share a polynomial input r for R. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P shift_bound)
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {r : P}

/-- The two actual responses, labelled F and G in the Chapter 16 tests. -/
def fastResponse (w : List 𝔽) := A (w++[0,-trigger w,-trigger w])
def companionResponse (w : List 𝔽) := A (w++[0,trigger w,trigger w,0])

def delayedChild (w : List 𝔽) := A (w++[trigger w])
def discrepancy (w : List 𝔽) := auxC w - A w^3

/-- A polynomial agreeing with the ghost discrepancy in degrees below 6m. -/
def represents (w : List 𝔽) (r : P) := Van (6*depth w) (discrepancy w - r)

theorem represents_self (w : List 𝔽) : represents w (discrepancy w) := by
  simp [represents,Van]

def testPoly (w : List 𝔽) (r : P) := A w^2 * delayedChild w - r
def cubicTerms (w : List 𝔽) :=
  delayedChild w^3 + C (trigger w)*(A w^5 * delayedChild w)

theorem Tie.discrepancy_order (t : Tie w (depth w)) :
    Van (4*depth w+1) (High16.discrepancy w) := by
  have hc := t.correct
  unfold Transport.Correct at hc
  have va : Van (depth w) (A w) := t.first.ge
  have hp := t.pos
  have v := (hc.lower (by omega : 4*depth w+1 ≤ _)).sub ((va.pow 5).lower (by omega))
  rwa [add_sub_cancel_right] at v

private theorem combine_gap {x y f b j v g : P} {n : ℕ}
    (hd : Van n (x-f-b*j)) (hs : Van n (y- -b*v)) (hg : Van n (b*(j-v)-g)) :
    Van n (x+y-f-g) := by
  convert (hd.add hs).add hg using 1
  ring

theorem Tie.word_normal (t : Tie w (depth w)) :
    let m := depth w
    let d := testPoly w (discrepancy w)
    Van (8*m) (fastResponse w - (A w^2*(d-A w^5) + cubicTerms w +
      A w*delayedChild w*discrepancy w)) ∧
    Van (8*m) (companionResponse w - fastResponse w -
      (A w^7+C (trigger w)*(A w^3*d))) := by
  have ht : tied w := natTrailingDegree_eq_of_trailingDegree_eq_some t.second
  have hb : IsSign (trigger w) := sq_eq_one_iff.mp (unit_sq ht.trigger_ne)
  have hc : (C (trigger w) : P)^2 = 1 := by
    rw [← map_pow,sq_eq_one_iff.mpr hb,map_one]
  have he : delayedChild w = B w - C (trigger w)*A w^2 := U_append_sign w hb
  have hx : A (w++[0]) = A w + B w := U_append_zero w
  have hj : B (w++[0]) - A w^3 + A w*B w*A (w++[0]) = discrepancy w := by
    rw [B_append_zero,hx,discrepancy]; ring
  have hr := t.discrepancy_order.lower (by omega : 4*depth w ≤ _)
  rw [← hj] at hr
  constructor
  · have h := repeat_normal (a:=A w) (f:=B w) (m:=depth w) (y:=B (w++[0]))
      t.first.ge t.second.ge hc hx hr (shift_bound w _ t.windows t.first t.second)
    dsimp only at h
    rw [hj,← he] at h
    rw [fastResponse,show w++[0,-trigger w,-trigger w] =
      (w++[0])++[-trigger w,-trigger w] by simp, A_repeat_sign _ (neg_sign hb),map_neg]
    unfold testPoly cubicTerms
    rw [← add_assoc]
    exact h
  · have hg := gap_normal (a:=A w) (f:=B w) (m:=depth w) (y:=B (w++[0]))
      t.first.ge t.second.ge hc hx hr
    dsimp only at hg
    rw [hj,← he] at hg
    have hd := t.repeat_diff hb
    have hs := t.next_B hb
    rw [map_neg,show (w++[0,trigger w])++[trigger w] = w++[0,trigger w,trigger w] by simp] at hs
    rw [show (w++[0])++[trigger w,trigger w] = w++[0,trigger w,trigger w] by simp,
      show (w++[0])++[-trigger w,-trigger w] = w++[0,-trigger w,-trigger w] by simp] at hd
    rw [companionResponse,fastResponse,testPoly,show w++[0,trigger w,trigger w,0] =
      (w++[0,trigger w,trigger w])++[0] by simp,
      show A ((w++[0,trigger w,trigger w])++[0]) = _ from U_append_zero _]
    exact combine_gap hd hs hg

end WittCarryAtlas.High16
