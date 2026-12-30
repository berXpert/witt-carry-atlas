import WittCarryAtlas.High16.ThirdsJet

/-! At most one triple of unit digits can lead from a fixed boundary prefix
to a high tied short stem. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3

private theorem scalar {n k : ℕ} {f : P} {t : 𝔽}
    (ho : HasOrder f n) (hv : Van k (C t*f)) (hn : n < k) : t = 0 := by
  have h := le_order_iff.mp hv n hn
  rw [coeff_C_mul] at h
  exact (mul_eq_zero.mp h).resolve_right ho.coeff_ne_zero

private theorem independent {r : ℕ} {f g h : P} {a b c : 𝔽}
    (hr : 0 < r) (hf : HasOrder f (44*r)) (hg : HasOrder g (45*r)) (hh : HasOrder h (46*r))
    (hv : Van (47*r) (C a*f+C b*g+C c*h)) : a = 0 ∧ b = 0 ∧ c = 0 := by
  have vg : Van (45*r) g := hg.ge
  have vh : Van (46*r) h := hh.ge
  have hg' := ((hv.lower (by omega : 46*r ≤ _)).sub (vh.scale (C c)))
  rw [add_sub_cancel_right] at hg'
  have hf' := ((hg'.lower (by omega : 45*r ≤ _)).sub (vg.scale (C b)))
  rw [add_sub_cancel_right] at hf'
  have ha := scalar hf hf' (by omega)
  rw [ha,map_zero,zero_mul,zero_add] at hg' hv
  have hb := scalar hg hg' (by omega)
  rw [hb,map_zero,zero_mul,zero_add] at hv
  exact ⟨ha,hb,scalar hh hv (by omega)⟩

theorem identify {r : ℕ} {z w d l : P} {t u t' u' : 𝔽}
    (hr : 0 < r) (hz : HasOrder z (3*r)) (hw : HasOrder w (10*r)) (hd : HasOrder d (14*r))
    (h : Van (47*r) (jet z w d l (C t) (C u)))
    (h' : Van (47*r) (jet z w d l (C t') (C u'))) : t = t' ∧ u = u' := by
  have hx : First z (3*r) (z.coeff (3*r)) := ⟨hz.ge,rfl,hz.coeff_ne_zero⟩
  have hf := ((hx.pow 10).order.mul hd)
  have hg := (hx.pow 15).order
  have hh := ((hx.pow 12).order.mul hw)
  rw [show 10*(3*r)+14*r = 44*r by omega] at hf
  rw [show 15*(3*r) = 45*r by omega] at hg
  rw [show 12*(3*r)+10*r = 46*r by omega] at hh
  have hv : Van (47*r) (C (t-t')*(z^10*d) + C ((u-u*t)-(u'-u'*t'))*(z^15) +
      C ((u+t*(1+u))-(u'+t'*(1+u')))*(z^12*w)) := by
    simp only [map_sub,map_mul,map_add,map_one]
    unfold jet at h h'
    convert h.sub h' using 1; ring
  obtain ⟨ha,hb,hc⟩ := independent hr hf hg hh hv
  have he := sub_eq_zero.mp ha
  subst t'
  refine ⟨rfl,?_⟩
  exact (show ∀ t u v : 𝔽, u-u*t-(v-v*t) = 0 → u+t*(1+u)-(v+t*(1+v)) = 0 →
    u = v by decide) _ _ _ hb hc

variable {v : List 𝔽} {p a b p' a' b' : 𝔽}

theorem Case.unique (w : Case v p a b) (w' : Case v p' a' b')
    (hh : highStem (stem v p a b)) (hh' : highStem (stem v p' a' b')) :
    p = p' ∧ a = a' ∧ b = b' := by
  let r := depth v / 3
  have := w.base.eq
  have := depth_pos v
  have hr : depth v = 3*r := by unfold r; omega
  have hs := w.split_coeff hh hr
  have hs' := w'.split_coeff hh' hr
  have hl := (second_first v).2.2
  have he : b = a ↔ b' = a' := by
    by_cases h : b = a <;> by_cases h' : b' = a' <;> simp [h,h'] at hs hs' ⊢
    · exact (neg_ne_zero.mpr hl) (hs'.symm.trans hs)
    · exact (neg_ne_zero.mpr hl) (hs.symm.trans hs')
  by_cases h : b = a
  · have h' := he.mp h
    subst b
    subst b'
    obtain ⟨hp,ha⟩ := w.equal_digits hh
    obtain ⟨hp',ha'⟩ := w'.equal_digits hh'
    exact ⟨hp.trans hp'.symm,ha.trans ha'.symm,ha.trans ha'.symm⟩
  have h' := mt he.mpr h
  rw [if_neg h] at hs
  have hd : HasOrder (delta v) (14*r) :=
    hasOrder_iff.mpr ⟨le_order_iff.mp (w.delta_bound hh hr),hs.symm ▸ neg_ne_zero.mpr hl⟩
  have hz := w.base.first_zero
  rw [hr] at hz
  obtain ⟨ht,hu⟩ := identify (by omega) hz (w.base.gap_order hr) hd
    (w.opposite_jet hh hr h) (w'.opposite_jet hh' hr h')
  have hp := mul_right_cancel₀ hl hu
  subst p'
  have ha := mul_left_cancel₀ w.hp ht
  subst a'
  exact ⟨rfl,rfl,(show ∀ a b c : 𝔽, a ≠ 0 → b ≠ 0 → c ≠ 0 → b ≠ a → c ≠ a →
    b = c by decide) _ _ _ w.ha w.hb w'.hb h h'⟩

end WittCarryAtlas.High16.Thirds
