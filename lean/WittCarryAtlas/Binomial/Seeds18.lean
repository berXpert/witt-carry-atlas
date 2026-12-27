import WittCarryAtlas.Binomial.Response18
import WittCarryAtlas.Ternary.GapOpen

/-! # Five-unit seeds for transport, with arbitrary initial zeros -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Seeds18
open Witt Ternary Transport18 Response18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {n k i j : ℕ} {a b c d e x β : 𝔽} {p : 𝒫}

/-- A one-term jet. The displayed trit is allowed to vanish. -/
def Jet (p : 𝒫) (x : 𝔽) (i j : ℕ) := Van (p-C x*X^i) j

theorem Jet.low (h : Jet p x i j) (hi : i ≤ j) : Van p i := by
  have ht : Van (X^i) i := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  simpa using (Van.add (Van.cut h hi) (ht.left (C x)))

theorem Jet.cube (h : Jet p x i j) : Jet (p^3) x (3*i) (3*j) := by
  have ht := Van.cube h
  rw [mul_pow,cube_const,← pow_mul,Nat.mul_comm i 3] at ht
  exact ht

theorem Jet.hidden (h : Jet p x (3*i) j) : Rel p 0 j := by
  refine ⟨C x*X^i, ?_⟩
  rw [sub_zero,mul_pow,cube_const,← pow_mul,Nat.mul_comm i 3]
  exact h

private theorem jet_of (hp : Van p i) (hx : p.coeff i = x) : Jet p x i (i+1) := by
  apply Van.of_eq
  intro k hk
  rw [coeff_C_mul_X_pow]
  split
  · subst k; exact hx
  · exact le_order_iff.mp hp k (by omega)

private theorem depth_of (hp : Van (A w) i) : i ≤ depth w :=
  ENat.coe_le_coe.mp (le_trans hp (d_eq_natTrailingDegree _).le)

private theorem first (w : List 𝔽) (ha : a ≠ 0) :
    A (w++[a]) = B w-C a*A w^2 := U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha))

theorem intermediate (hp : Jet (A w) x i j) (hq : Jet (B w) β (2*i) (i+j))
    (hi : i ≤ j) (hx : x ≠ 0) (ha : a ≠ 0) :
    Jet (A (w++[a])) (β-a) (2*i) (i+j) := by
  have ht : Van (X^i) i := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  have hs := Van.squares hp (hp.low hi) (ht.left (C x))
  rw [mul_pow,← map_pow,unit_sq hx,← pow_mul,Nat.mul_comm i 2,Nat.add_comm j i] at hs
  unfold Jet at *
  rw [first w ha]
  convert hq.sub (hs.left (C a)) using 1
  rw [map_sub,map_one]
  ring

/-- Arbitrary leading zeros preserve the opening orders and signs. -/
theorem opening (n : ℕ) (hc : c ≠ 0) :
    Jet (A (gap [] n++[c])) (-c) 2 3 ∧ Jet (B (gap [] n++[c])) c 4 5 := by
  obtain ⟨hd,hs⟩ := stateC.initial.persist n
  rw [initial_depth] at hd
  obtain ⟨he,hx⟩ := depth_high hs.high hc
  rw [hd] at he
  obtain ⟨_,hf,hβ⟩ := hs.opening hc
  unfold tied at hf
  unfold trigger at hβ
  unfold lowSign at hx
  rw [he] at hf hx hβ
  have ha := (depth_first (gap [] n++[c])).1
  have hb := (second_first (gap [] n++[c])).1
  rw [he] at ha
  rw [hf] at hb
  exact ⟨jet_of ha hx, jet_of hb hβ⟩

/-- At rows one to three these universal comparisons suffice before the units. -/
theorem early_rows (w : List 𝔽) :
    rowAgree w 1 8 ∧ rowAgree w 2 26 ∧ rowAgree w 3 80 := by
  induction w using List.reverseRec with
  | nil => exact ⟨rowAgree.initial (by decide) (by decide),
      rowAgree.initial (by decide) (by decide),rowAgree.initial (by decide) (by decide)⟩
  | append_singleton w b ih =>
    have h4 : rowAgree w 4 161 := high w 0 4 (by decide)
    obtain ⟨_,h2,h3⟩ := ih
    refine ⟨(h2.mono (by decide)).shift ?_,(h3.mono (by decide)).shift ?_,
      (h4.mono (by decide)).shift ?_⟩
    all_goals
      apply lt_of_lt_of_le _ (Nat.le_mul_of_pos_right _ (depth_pos w))
      unfold cutoff
      split <;> decide

/-- Keep the fourth power of the first response at the short seed windows. -/
theorem fourth (hp : Van (A w) i) (hq : Van (B w) j) (hu : a ≠ 0)
    (hr : rowAgree w 0 (k-1)) (hk : 1 ≤ k) (hi : k ≤ 5*i) (hj : k ≤ 3*j)
    (hl : k ≤ 2*i+2*j) (ht : k ≤ 4*i+j) :
    Van (B (w++[a])-(A w^3+C a*A w^4)) k := by
  have h0 := row_aux hp hq hr hk (by omega) hj
  have h5 := (hp.pow 5).cut hi
  have h7 := (hp.pow 7).cut (show k ≤ 7*i by omega)
  have h8 := ((hp.pow 8).left (C a)).cut (show k ≤ 8*i by omega)
  have h22 := (((hp.pow 2).left (C a)).mul (hq.pow 2)).cut hl
  have h41 := ((hp.pow 4).mul hq).cut ht
  rw [B_append_sign _ (sq_eq_one_iff.mp (unit_sq hu))]
  convert ((((h0.add h5).sub h7).sub h8).add h22).sub h41 using 1
  ring

private theorem short_cube (he : Van (p-(A w^3+C a*A w^4)) k)
    (hp : Van (A w) i) (hk : n ≤ k) (hi : n ≤ 4*i) :
    Van (p-A w^3) n := by
  apply (he.cut hk).trans
  rw [add_sub_cancel_left]
  exact ((hp.pow 4).left _).cut hi

private theorem explicit_class (he : Van (p-(A w^3+C a*A w^4)) k)
    (hp : Van (A w) i) (hc : Rel (A w) 0 j) (hi : i ≤ j) (hn : k ≤ j+3*i) :
    Rel p 0 k := by
  obtain ⟨r,hr⟩ := ((power hc hp hi 3).cut hn).scale a
  refine ⟨A w+r, ?_⟩
  rw [sub_zero,add_pow_char]
  convert he.add hr using 1
  ring

private theorem carry_gap (ha : Jet (A w) x i j)
    (hy : Van (A (w++[a])) (2*i)) (hb : b ≠ 0)
    (hz : Van (B (w++[a])-A w^3) (4*i)) (hi : 4*i ≤ 3*j) :
    Jet (A (w++[a]++[b])) x (3*i) (4*i) := by
  have ht := hz.trans (Van.cut ha.cube hi)
  unfold Jet
  rw [first _ hb]
  convert ht.sub (((hy.pow 2).left (C b)).cut (show 4*i ≤ 2*(2*i) by omega)) using 1
  ring

private theorem rows_first (hc : c ≠ 0) (ha : a ≠ 0) (h0 : 2 ≤ depth (w++[c])) :
    rowAgree (w++[c]) 0 7 ∧ rowAgree (w++[c]++[a]) 0 13 := by
  have hd := depth_pos w
  constructor
  · exact ((early_rows w).1.mono (by decide)).shift
      (by norm_num only [cutoff,if_neg hc,triplingLimit]; omega)
  · apply rowAgree.shift
    · exact ((early_rows w).2.1.mono (by decide)).shift
        (by norm_num only [cutoff,if_neg hc,triplingLimit]; omega)
    · norm_num only [cutoff,if_neg ha,triplingLimit]; omega

private theorem lower {p q : 𝒫} (h : Van (p-q) j) (hq : Van q i) (hi : i ≤ j) :
    Van p i := by
  simpa only [sub_add_cancel] using (h.cut hi).add hq

private theorem short8 (hl : Van (A w) 2) (hq : Van (B w) 4) (ha : a ≠ 0)
    (r0 : rowAgree w 0 7) : Van (B (w++[a])-A w^3) 8 :=
  short_cube (fourth hl hq ha (k:=8) r0 (by decide)
    (by decide) (by decide) (by decide) (by decide)) hl (le_refl _) (by decide)

private theorem short14 (hl : Van (A w) 4) (hq : Van (B w) 6) (ha : a ≠ 0)
    (r0 : rowAgree w 0 13) : Van (B (w++[a])-A w^3) 14 :=
  short_cube (fourth hl hq ha (k:=14) r0 (by decide)
    (by decide) (by decide) (by decide) (by decide)) hl (le_refl _) (by decide)

private theorem next_jet {q : 𝒫} (h : Van (p-q^3) n) (hq : Jet q x i j)
    (hn : n ≤ 3*j) : Jet p x (3*i) n := h.trans (Van.cut hq.cube hn)

/-- The first pair produces the short input gaps for the second. -/
theorem first_pair (ha : a ≠ 0) (hb : b ≠ 0)
    (hx : x ≠ 0) (hp : Jet (A w) x 2 3) (hq : Jet (B w) β 4 5)
    (r0 : rowAgree w 0 7) (r1 : rowAgree (w++[a]) 0 13) :
    Jet (A (w++[a]++[b])) x 6 8 ∧ Jet (B (w++[a]++[b])) (β-a) 12 14 ∧
    4 ≤ depth (w++[a]) := by
  have hl := hp.low (by decide)
  have hy := intermediate hp hq (by decide) hx ha
  rw [show 2*2 = 4 by decide, show 2+3 = 5 by decide] at hy
  have he := hy.low (by decide)
  have hz := short8 hl (hq.low (by decide)) ha r0
  have hlz : Van (B (w++[a])) 6 := lower hz (hl.pow 3) (by decide)
  have hv := short14 he hlz hb r1
  have hA := carry_gap hp he hb hz (by decide)
  have hB := next_jet hv hy (by decide)
  rw [show 3*2 = 6 by decide, show 4*2 = 8 by decide] at hA
  rw [show 3*4 = 12 by decide] at hB
  exact ⟨hA,hB,depth_of he⟩

set_option maxHeartbeats 1200000 in
/-- Four units after a one-term seed suffice for Start. -/
theorem from_opening (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (hd : d ≠ 0) (he : e ≠ 0)
    (hx : x ≠ 0) (hp : Jet (A (w++[c])) x 2 3) (hq : Jet (B (w++[c])) β 4 5) :
    Start (w++[c]++[a]++[b]++[d]++[e]) 3 x (β-a-d) := by
  have h0 := depth_of (hp.low (by decide))
  obtain ⟨hr,hs⟩ := rows_first hc ha h0
  obtain ⟨hu,hv,h1⟩ := first_pair ha hb hx hp hq hr hs
  have h2 := depth_of (hu.low (by decide))
  have hy := intermediate hu hv (by decide) hx hd
  have h3 := depth_of (hy.low (by decide))
  have hw := depth_pos w
  have r2 : rowAgree (w++[c]++[a]++[b]) 0 25 := by
    apply rowAgree.shift
    · apply rowAgree.shift
      · exact ((early_rows w).2.2.mono (by decide)).shift
          (by norm_num only [cutoff,if_neg hc,triplingLimit]; omega)
      · norm_num only [cutoff,if_neg ha,triplingLimit]; omega
    · norm_num only [cutoff,if_neg hb,triplingLimit]; omega
  have r3 : rowAgree (w++[c]++[a]++[b]++[d]) 0 49 := by
    apply rowAgree.shift
    · apply rowAgree.shift
      · apply rowAgree.shift
        · exact ((high w 0 4 (by decide)).mono (by decide)).shift
            (by norm_num only [cutoff,if_neg hc,triplingLimit]; omega)
        · norm_num only [cutoff,if_neg ha,triplingLimit]; omega
      · norm_num only [cutoff,if_neg hb,triplingLimit]; omega
    · norm_num only [cutoff,if_neg hd,triplingLimit]; omega
  have hlu := hu.low (by decide)
  have hly := hy.low (by decide)
  have hz := fourth hlu (hv.low (by decide)) hd (k:=26) r2 (by decide)
    (by decide) (by decide) (by decide) (by decide)
  have hz' := short_cube hz hlu (show 24 ≤ 26 by decide) (by decide)
  have hlz := lower hz' (hlu.pow 3) (by decide)
  have ht := fourth hly hlz he (k:=50) r3 (by decide)
    (by decide) (by decide) (by decide) (by decide)
  have ht' := short_cube ht hly (show 42 ≤ 50 by decide) (by decide)
  have hc₁ := explicit_class hz hlu (Jet.hidden (i:=2) hu) (by decide) (by decide)
  have hc₂ := explicit_class ht hly (Jet.hidden (i:=4) hy) (by decide) (by decide)
  have hc₃ := (power (Jet.hidden (i:=4) hy) hly (by decide) 1).scale e
  refine ⟨by decide,hx,initial_rows ha hb hd he h0 h1 h2 h3,
    carry_gap hu hly he hz' (by decide),next_jet ht' hy (by decide),?_,hc₂⟩
  rw [first _ he]
  simpa only [mul_zero,sub_zero] using hc₁.sub hc₃

/-- Five arbitrary units after any run of leading zeros. -/
theorem five_units (n : ℕ) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : d ≠ 0) (he : e ≠ 0) :
    Start (List.replicate n 0 ++ [c,a,b,d,e]) 3 (-c) (c-a-d) := by
  obtain ⟨hp,hq⟩ := opening n hc
  simpa only [gap_eq,List.nil_append,List.append_assoc,List.cons_append] using
    from_opening hc ha hb hd he (neg_ne_zero.mpr hc) hp hq

end WittCarryAtlas.Binomial.Seeds18
