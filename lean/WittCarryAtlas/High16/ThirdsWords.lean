import WittCarryAtlas.High16.Thirds

/-! Order and sign data at the two possible openings of a boundary prefix. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van block_defect_at win)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

theorem open_aux (h : Thirds v) (hp : p ≠ 0) :
    Van (10*depth v) (auxC (opened v p)-A (opened v p)^3) := by
  have hx := depth_pos v
  have hh := h.eq
  have h2 : 10*depth v ≤ win v 2 := by
    obtain ⟨_,_,hm,_,_,hf,_⟩ := scales (clear_of_safe h.safe)
    cases hm with
    | unit _ => omega
    | clean hn _ | even hn _ | odd hn _ => exact (hn h.unit).elim
  let n := 10*depth v-1
  have hz := block_defect_at v p (d:=depth v) (h:=secondDepth v) (N:=n)
    (sq_eq_one_iff.mp (unit_sq hp)) (by unfold n; omega) (d_eq_natTrailingDegree v)
    (second_first v).1 (by omega) (by unfold n; omega) (by unfold n; omega)
  rw [show v++[0,p] = opened v p by simp [opened]] at hz
  obtain ⟨hd,he⟩ := h.opening hp
  have hc := ghost_two_C_of_van (opened v p) (N:=n) (depth_first _).1 (second_first _).1
    (by unfold n; omega) (by unfold n; omega)
  have hv := (hc.sub (Through.expand_low (Through.start _ _))).unique hz
  rw [show n+1 = 10*depth v by unfold n; omega] at hv
  have vx : Van (depth v) (zeroA v) := h.first_zero.ge
  have htail := ((vx.pow 10).scale (C p)).add ((vx.pow 11).lower (by omega))
  have ht := Transport.Van.add hv htail
  rwa [sub_add_cancel] at ht

theorem open_coeff (h : Thirds v) (hp : p ≠ 0) :
    trigger (opened v p) = p + secondSign v := by
  have hz := le_order_iff.mp (h.tail_low hp) (2*depth (opened v p))
    (by rw [(h.opening hp).1]; omega)
  have ho : HasOrder (A (opened v p)) (depth (opened v p)) := d_eq_natTrailingDegree _
  rwa [tail,coeff_sub,coeff_C_mul,ho.coeff_sq,unit_sq ho.coeff_ne_zero,mul_one,sub_eq_zero] at hz

theorem open_tied (h : Thirds v) (hp : p ≠ 0) :
    tied (opened v p) ↔ p = secondSign v := by
  have hn := (second_first v).2.2
  have hc := h.open_coeff hp
  constructor
  · intro ht
    have he := ht.trigger_ne
    rw [hc] at he
    exact (show ∀ p q : 𝔽, p ≠ 0 → q ≠ 0 → p+q ≠ 0 → p = q by decide) _ _ hp hn he
  · intro he
    have hz : trigger (opened v p) ≠ 0 := by
      rw [hc,he]
      exact (show ∀ q : 𝔽, q ≠ 0 → q+q ≠ 0 by decide) _ hn
    obtain ⟨hx,hy⟩ := h.opening hp
    unfold tied
    apply le_antisymm _ (by omega)
    by_contra! hlt
    exact hz (le_order_iff.mp (second_first _).1 _ hlt)

structure Case (v : List 𝔽) (p a b : 𝔽) : Prop where
  base : Thirds v
  hp : p ≠ 0
  ha : a ≠ 0
  hb : b ≠ 0
  tie : tied (stem v p a b)

theorem Case.orders (w : Case v p a b) :
    depth (stem v p a b) = 6*depth v ∧ depth (opened v p++[a]) = 4*depth v ∧
    secondDepth (opened v p++[a]) = 6*depth v := by
  have h := (two_before ⟨_,p,w.hp,rfl⟩ w.ha w.hb (z:=opened v p) w.tie).1
  obtain ⟨h1,h2⟩ := before_tie ⟨opened v p,a,w.ha,rfl⟩ w.hb w.tie
  have := (w.base.opening w.hp).1
  unfold stem
  omega

def sign (v : List 𝔽) (p a : 𝔽) := p+secondSign v-a

theorem Case.trigger_eq (w : Case v p a b) :
    trigger (stem v p a b) = sign v p a := by
  obtain ⟨hm,hn,hq⟩ := w.orders
  have hu : unitEnd (opened v p++[a]) := ⟨_,a,w.ha,rfl⟩
  have h := (hu.regular.reset w.hb (by omega)).2
  have ho : HasOrder (A (opened v p)) (depth (opened v p)) := d_eq_natTrailingDegree _
  rw [show 3*depth (opened v p++[a]) = 2*depth (stem v p a b) by omega,lowSign,
    show A (opened v p++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq w.ha)),
    show depth (opened v p++[a]) = 2*depth (opened v p) by rw [(w.base.opening w.hp).1]; omega,
    coeff_sub,coeff_C_mul,ho.coeff_sq,unit_sq ho.coeff_ne_zero,mul_one] at h
  rw [sign,← w.base.open_coeff w.hp]
  exact h

theorem Case.sign_ne (w : Case v p a b) : sign v p a ≠ 0 :=
  w.trigger_eq ▸ w.tie.trigger_ne

theorem Case.sign_prod (w : Case v p a b) : sign v p a * a = p*secondSign v :=
  (show ∀ p l a : 𝔽, p ≠ 0 → l ≠ 0 → a ≠ 0 → p+l-a ≠ 0 → (p+l-a)*a = p*l by decide)
    _ _ _ w.hp (second_first v).2.2 w.ha w.sign_ne

theorem Case.safe (w : Case v p a b) : Safe (stem v p a b) :=
  ((w.base.zero.1.unit w.hp).unit w.ha).unit w.hb

end WittCarryAtlas.High16.Thirds
