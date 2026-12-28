import WittCarryAtlas.Binomial.Lift30

/-! # Joint measurement on the mixed fibers

The cubic uses raw child and parent readings. The obstruction only
requires a common bilinear second difference for the two parent slices.
-/
noncomputable section
namespace WittCarryAtlas.Binomial.Lift31
open Witt Ternary Lift27 Lift30
local notation "𝔽" => ZMod 3
local notation "Y" => V 432

/-- H i is the measured E coefficient at absolute degree 3*i. -/
def cubic (s : 𝔽) (H : ℕ → 𝔽) (x z p q : 𝔽) : 𝔽 :=
  (x-z)*(H 423-H 409-H 411-s*q-z*p-(-H 407)*H 414)

/-- The two coefficients of Z(f)/s − H needed for the center. -/
theorem center {H : ℕ → 𝔽} {c k g₃ g₅ d₁ d₂ : 𝔽}
    (h9 : H 409 = -g₃) (h11 : H 411 = g₃+c*k-c-g₅)
    (h14 : d₁ = k) (h23 : d₂ = g₅+c) :
    d₂ - c*d₁ = -H 409-H 411 := by
  rw [h9,h11,h14,h23]
  ring

/-- p,q include a common free displacement b along P+cQ.
The final correction in the second orbit is −s*u. -/
theorem label {H : ℕ → 𝔽} {s u b c d₁ d₂ x z p q ℓ : 𝔽}
    (hs : s ≠ 0) (hu : u ≠ 0)
    (h7 : H 407 = -c) (hd : d₂-c*d₁ = -H 409-H 411)
    (hx : x = u-s*c) (hz : z = -(s*c))
    (hp : p = s*(H 414+d₁)+b) (hq : q = s*(H 423+d₂)+c*b-ℓ*s*u) :
    cubic s H x z p q = ℓ := by
  have hh : H 423-H 409-H 411-s*q-z*p-(-H 407)*H 414 = ℓ*u := by
    rw [h7,hz,hp,hq,show H 423-H 409-H 411 = H 423+(d₂-c*d₁) by rw [hd]; ring]
    calc
      _ = ℓ*u + (ℓ*u+c*(H 414+d₁)-(H 423+d₂))*(s^2-1) := by ring
      _ = ℓ*u := by rw [unit_sq hs,sub_self,mul_zero,add_zero]
  rw [cubic,hh,hx,hz,sub_neg_eq_add,sub_add_cancel]
  calc
    u * (ℓ*u) = ℓ*u^2 := by ring
    _ = ℓ := by rw [unit_sq hu,mul_one]

variable {W W' A R P Q : Y} {c d s l r l' r' : 𝔽}
variable {F G : Y → 𝔽} {B : Y →ₗ[𝔽] Y →ₗ[𝔽] 𝔽}

/-- The second difference is independent of the base point. -/
def Polar (F : Y → 𝔽) (B : Y →ₗ[𝔽] Y →ₗ[𝔽] 𝔽) :=
  ∀ w x y, F (w+x+y) - F (w+x) - (F (w+y)-F w) = B x y

theorem Polar.symm (h : Polar F B) (x y : Y) : B x y = B y x := by
  rw [← h 0 x y,← h 0 y x,zero_add,zero_add,add_comm x y]
  ring

/-- Two parallel lines carrying one value force the cross term to vanish. -/
theorem cross (h : Polar F B)
    (hl : ∀ u : 𝔽, u ≠ 0 → ∀ b : 𝔽, F (W + u • A + b • R) = l) :
    B A R = 0 := by
  have ha := hl 1 one_ne_zero
  have hb := hl (-1) (neg_ne_zero.mpr one_ne_zero)
  simp only [one_smul,neg_one_smul] at ha hb
  have line (v : Y) (hv : ∀ b : 𝔽, F (W + v + b • R) = l) :
      B v R = 0 - (F (W+R)-F W) := by
    have a := hv 0
    have b := hv 1
    rw [zero_smul,add_zero] at a
    rw [one_smul] at b
    rw [← h W v R,b,a,sub_self]
  have he := (line _ ha).trans (line _ hb).symm
  rw [map_neg,LinearMap.neg_apply] at he
  exact (show ∀ t : 𝔽, t = -t → t = 0 by decide) _ he

theorem diagonal (h : Polar F B)
    (hl : ∀ u : 𝔽, u ≠ 0 → F (W + u • A) = l) :
    B A A = F W - l := by
  have ha := hl 1 one_ne_zero
  have hb := hl (-1) (neg_ne_zero.mpr one_ne_zero)
  rw [one_smul] at ha
  rw [show (-1 : 𝔽) = 1+1 by decide,add_smul,one_smul,← add_assoc] at hb
  rw [← h W A A,hb,ha]
  ring

private theorem isolate (hcd : c ≠ d)
    (hc : B A (P + c • Q) = 0) (hd : B A (P + d • Q) = 0) : B A Q = 0 := by
  simp only [map_add,map_smul,smul_eq_mul] at hc hd
  exact (mul_eq_zero.mp (show (c-d)*B A Q = 0 by
    rw [sub_mul,sub_eq_zero]
    exact add_left_cancel (hc.trans hd.symm))).resolve_left (sub_ne_zero.mpr hcd)

/-- The two slices may have unrelated centers and labels. -/
theorem polar_obstruction (hcd : c ≠ d) (hf : Polar F B) (hg : Polar G B)
    (hc : Labels F W A (P + c • Q) Q s l r)
    (hd : Labels G W' A (P + d • Q) Q s l' r') : l = r ∧ l' = r' := by
  have ha : B A Q = 0 := isolate hcd
    (cross hf (fun u hu b => (hc u hu b).1)) (cross hg (fun u hu b => (hd u hu b).1))
  have hb : B (A-s • Q) Q = 0 := isolate hcd
    (cross hf (fun u hu b => (hc u hu b).2)) (cross hg (fun u hu b => (hd u hu b).2))
  have he : B A A = B (A-s • Q) (A-s • Q) := by
    calc
      B A A = B A (A-s • Q) := by rw [map_sub,map_smul,ha,smul_zero,sub_zero]
      _ = B (A-s • Q) A := hf.symm _ _
      _ = B (A-s • Q) (A-s • Q) := by
        rw [map_sub (B (A-s • Q)),map_smul (B (A-s • Q)),hb,smul_zero,sub_zero]
  have collapse_one {f : Y → 𝔽} {w v : Y} {x y : 𝔽} (h : Polar f B)
      (hl : Labels f w A v Q s x y) : x = y := by
    have a : B A A = f w - x := diagonal h fun u hu => by
      simpa using (hl u hu 0).1
    have b : B (A-s • Q) (A-s • Q) = f w - y := diagonal h fun u hu => by
      simpa using (hl u hu 0).2
    simpa using a.symm.trans (he.trans b)
  exact ⟨collapse_one hf hc,collapse_one hg hd⟩

/-- The child can arbitrarily select the affine terms. Only the
parent bilinear term must be shared. -/
def slice (M : Y →ₗ[𝔽] Y →ₗ[𝔽] 𝔽) (L : Y →ₗ[𝔽] 𝔽) (a : 𝔽) (y : Y) : 𝔽 :=
  M y y + L y + a

theorem slice_polar (M : Y →ₗ[𝔽] Y →ₗ[𝔽] 𝔽) (L : Y →ₗ[𝔽] 𝔽) (a : 𝔽) :
    Polar (slice M L a) (M + M.flip) := by
  intro w x y
  simp only [slice,map_add,LinearMap.add_apply,LinearMap.flip_apply]
  ring

theorem quadratic_obstruction (hcd : c ≠ d)
    (M : Y →ₗ[𝔽] Y →ₗ[𝔽] 𝔽) (L L' : Y →ₗ[𝔽] 𝔽) (a a' : 𝔽)
    (hc : Labels (slice M L a) W A (P+c • Q) Q s l r)
    (hd : Labels (slice M L' a') W' A (P+d • Q) Q s l' r') :
    l = r ∧ l' = r' :=
  polar_obstruction hcd (slice_polar M L a) (slice_polar M L' a') hc hd

open Polynomial
local notation "J" => jet 432

def reading (s : 𝔽) (H : ℕ → 𝔽) (y : Y) : 𝔽 :=
  cubic s H (slot 405 (by decide) y) (slot 407 (by decide) y)
    (slot 414 (by decide) y) (slot 423 (by decide) y)

/-- The sign of the parameter has been absorbed in u. The assumptions
here are only on the transformed origin and child, independent of u,b. -/
theorem orbit {H : ℕ → 𝔽} {k g₃ g₅ : 𝔽}
    (hs : s ≠ 0) (h7 : H 407 = -c)
    (h9 : H 409 = -g₃) (h11 : H 411 = g₃+c*k-c-g₅)
    (hx : slot 405 (by decide) W = -(s*c))
    (hz : slot 407 (by decide) W = -(s*c))
    (hp : slot 414 (by decide) W = s*(H 414+k))
    (hq : slot 423 (by decide) W = s*(H 423+(g₅+c))) :
    Labels (reading s H) W (J (X^405)) (Lift29.P X + c • Lift29.Q X) (Lift29.Q X) s 0 1 := by
  have hd := center h9 h11 (rfl : k = k) (rfl : g₅+c = g₅+c)
  intro u hu b
  unfold reading
  constructor
  · apply label (b := b) hs hu h7 hd
    all_goals simp [Lift29.P,Lift29.Q,slot_jet,coeff_X_pow,hx,hz,hp,hq,smul_eq_mul] <;> ring
  · apply label (b := b) hs hu h7 hd
    all_goals simp [Lift29.P,Lift29.Q,slot_jet,coeff_X_pow,hx,hz,hp,hq,smul_eq_mul] <;> ring

end WittCarryAtlas.Binomial.Lift31
