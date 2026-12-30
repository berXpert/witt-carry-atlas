import WittCarryAtlas.High16.WordBranches

/-! The two high responses on actual Witt words, with their boundary coefficients. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Ternary hiding Van
open Witt Transport Descent16

variable {w : List (ZMod 3)} {m : ℕ} {b : ZMod 3}

/-- Apply the long repeat to a tie with a corrected fifth power. -/
theorem Tie.returned (h : Tie w m) (hb : IsSign b)
    (he : Van (3*m) (A (w++[b]))) (hc : Van (6*m) (auxC w - A w^3 + A w^5)) :
    Van (8*m) (A (w++[0,-b,-b]) - A w^4 * A (w++[b])) := by
  let c : P := C (-b)
  have hc2 : c^2 = 1 := by
    rw [show c = C (-b) by rfl,← map_pow,sq_eq_one_iff.mpr (neg_sign hb),map_one]
  have hx : A (w++[0]) = A w+B w := U_append_zero w
  have hs : Van (6*m) (B (w++[0]) - A w^3 + A w*B w*A (w++[0]) + A w^5) := by
    rw [B_append_zero,hx]
    convert hc using 1
    ring
  have eq : A (w++[b]) = B w + c*A w^2 := by
    rw [A,U_append_sign w hb,show c = C (-b) by rfl,map_neg,neg_mul,sub_eq_add_neg]
  rw [eq] at he ⊢
  rw [show w++[0,-b,-b] = (w++[0])++[-b,-b] by simp,A_repeat_sign _ (neg_sign hb)]
  exact long_repeat (a:=A w) (f:=B w) (m:=m) h.first.ge h.second.ge hc2 he hx hs
    (shift_bound w m h.windows h.first h.second)

theorem Tie.bound (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    Van (16*m) (A (v++[0,-b,-b]) - A v^4 * A (v++[b])) := by
  have he := h.delayed hb
  have ve : Van (3*(2*m)) (A ((w++[0,b])++[b])) := by
    apply le_order_iff.mpr
    exact fun i hi => he.1 i (by omega)
  have hc := corrected_return w hb h.first h.second (Nat.le_refl _) h.correct (h.residue hb)
  rw [show 16*m = 8*(2*m) by omega]
  apply (h.child hb).1.returned hb ve
  rw [show 6*(2*m) = 12*m by omega]
  exact hc

theorem Tie.heads (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    let β := (B w).coeff (2*m)
    Head (series (A (v++[0,-b,-b]))) (14*m) (-β-b) ∧
    Head (series (A (v++[0,b,b,0]))) (14*m) (-β+b) := by
  let v := w++[0,b]
  have hp := h.pos
  have hn : -b ≠ 0 := by rcases hb with rfl|rfl <;> simp
  have hs := h.child_head hb
  have hx := (pow4 hs hn).mul (h.delayed hb)
  rw [show 4*(2*m)+6*m = 14*m by omega,(show ∀ c : F, 1*c = c by decide) _] at hx
  have hv := approx_of_van ((h.bound hb).lower (by omega : 14*m+1 ≤ 16*m))
  rw [series_mul,show A (w++[0,b]) ^ 4 = (A (w++[0,b]) ^ 2)^2 by ring,series_sq,series_sq] at hv
  have hd := hx.transfer hv
  obtain ⟨t,eq⟩ := h.child hb
  have br := t.branches hb
  have hg := Companion16.signed t.stem t.window (by
    change Companion16.Branches _ _ (series (A (v++[0,-b,-b])))
      (series (A (v++[0,b,b]))) (series (A (v++[0,b,b,0]))) _ _
    rwa [show series (B (w++[0,b])) (2*(2*m)) = b from eq])
  rw [show 7*(2*m) = 14*m by omega,hs.2] at hg
  have eg := hd.plus hg
  have algebra : ∀ z y : ZMod 3, -z-y + -y = -z+y := by decide
  have zz : Head (plus (series (A (v++[0,-b,-b])))
       (sub (series (A (v++[0,b,b,0]))) (series (A (v++[0,-b,-b]))))) (14*m)
       (-(B w).coeff (2*m)-b + -b) := eg
  rw [algebra] at zz
  refine ⟨hd,zz.transfer ?_⟩
  intro i _
  exact (show ∀ r s : F, r = s + (r-s) by decide) _ _

theorem word_order (w : List (ZMod 3)) :
    Order (series (A w)) (A w).natTrailingDegree := by
  have hz : HasOrder (A w) (A w).natTrailingDegree := d_eq_natTrailingDegree w
  have hh := hasOrder_iff.mp hz
  exact hh

/-- No order-finiteness, series comparison or residue assumptions. -/
theorem Tie.exchange (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    let β := (B w).coeff (2*m)
    let d := (A (v++[0,-b,-b])).natTrailingDegree
    let g := (A (v++[0,b,b,0])).natTrailingDegree
    (b = -β ∧ 14*m < d ∧ g = 14*m) ∨ (b = β ∧ d = 14*m ∧ 14*m < g) := by
  have hn : b ≠ 0 := by rcases hb with rfl|rfl <;> simp
  exact High16.exchange (c:=(B w).coeff (2*m)) (b:=b) (r:=m)
    h.second.coeff_ne_zero hn (h.heads hb)
    (word_order ((w++[0,b])++[0,-b,-b])) (word_order ((w++[0,b])++[0,b,b,0]))

/-- The zeroth cutoff implies the second higher window. -/
theorem Tie.of_bounds (hp : 0 < m) (ha : HasOrder (A w) m) (hf : HasOrder (B w) (2*m))
    (h0 : 4*m < win w 0) (h1 : 8*m ≤ win w 1) : Tie w m := by
  have h2 : 3*win w 0 ≤ win w 2 := win_two w 0
  exact ⟨hp,ha,hf,h0,h1,by omega⟩

/-- A companion zero step also gives the exact second depth of either repetition. -/
theorem Tie.second_repeat (h : Tie w m) (hb : IsSign b) :
    HasOrder (B (w++[0,b,b])) (6*m) := by
  have hp := h.pos
  have hn : -b ≠ 0 := by rcases hb with rfl|rfl <;> simp
  have hx := h.zero_first
  have hx3 : HasOrder (A (w++[0])^3) (3*m) := by
    rw [pow_succ,show 3*m = 2*m + m by omega]
    exact hx.sq.mul hx
  have ho : HasOrder (C (-b) * (A (w++[0])^3)^2) (6*m) := by
    unfold HasOrder
    rw [trailingDegree_mul,trailingDegree_C hn,zero_add,show 6*m = 2*(3*m) by omega]
    exact hx3.sq
  have ht := exact_add ho ((h.next_B hb).lower (by omega))
  rw [add_sub_cancel] at ht
  rwa [show w++[0,b,b] = (w++[0,b])++[b] by simp]

/-- Among the two repeated signs exactly the opposite of the delayed one descends. -/
theorem Tie.descent (h : Tie w m) (hb : IsSign b) :
    (B (w++[0,b,b])).natTrailingDegree < (A (w++[0,b,b])).natTrailingDegree ↔
      b = -(B w).coeff (2*m) := by
  rw [natTrailingDegree_eq_of_trailingDegree_eq_some (h.second_repeat hb),
    show w++[0,b,b] = (w++[0])++[b,b] by simp]
  exact (Descent16.repeated h.stem h.window (h.repeat hb) (word_order _)).2

/-- Exact descending depth below the first excluded coefficient of Tie.bound. -/
theorem Tie.descending_depth (h : Tie w m) (hb : IsSign b)
    (hk : (A (w++[0,b,b])).natTrailingDegree < 8*m) :
    (A ((w++[0,b])++[0,-b,-b])).natTrailingDegree =
      8*m + (A (w++[0,b,b])).natTrailingDegree := by
  let v := w++[0,b]
  have ha : HasOrder (A v ^ 4) (8*m) := by
    rw [show A v ^ 4 = (A v ^ 2)^2 by ring,show 8*m = 2*(2*(2*m)) by omega]
    exact (h.child hb).1.first.sq.sq
  have he : HasOrder (A (v++[b])) (A (w++[0,b,b])).natTrailingDegree := by
    rw [show v++[b] = w++[0,b,b] by simp [v]]
    exact d_eq_natTrailingDegree _
  have ht := exact_add (ha.mul he) ((h.bound hb).lower (by omega))
  rw [add_sub_cancel] at ht
  exact natTrailingDegree_eq_of_trailingDegree_eq_some ht

end WittCarryAtlas.High16
