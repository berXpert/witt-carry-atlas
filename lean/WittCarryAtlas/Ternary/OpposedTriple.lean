import WittCarryAtlas.Ternary.OpposedRight
import WittCarryAtlas.Ternary.RunPowers

/-! # Signed first term of the opposed triple -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

variable {u z : 𝒫} {a b s x : 𝔽} {p k t r j : ℕ}

/-- The other terms are strictly later whenever the correction is later. -/
theorem fourth_first (hz : First z p s) (hu : First (u-z) k x) (hk : p < k) (t : ℕ) :
    First (u^(4*3^t)-z^(4*3^t)) (3^t*(3*p+k)) (s*x) := by
  have he : First (u^4-z^4) (3*p+k) (s*x) := by
    have hm := (hz.pow 3).mul hu
    rw [show s^3 = s by exact (show ∀ i : 𝔽, i^3 = i by decide) s] at hm
    have hv : Van u p := by simpa using (hu.1.cut hk.le).add hz.1
    apply hm.congr (m := 3*k+p)
    · rw [show u^4-z^4-z^3*(u-z) = (u-z)^3*u by rw [sub_pow_char]; ring]
      exact (hu.1.pow 3).mul hv
    · omega
  have ht := he.pow (3^t)
  rw [sub_pow_char_pow, ← pow_mul, ← pow_mul, field_frob] at ht
  exact ht

variable {l : List (List 𝔽)} {S R : List 𝔽} {digs : Steps}

theorem middle_even (a b : 𝔽) (digs : Steps) : posEven (middle a b digs).length := by
  rw [(middle_spec _ _ _).1]; unfold posEven; omega

theorem middle_cancel (hc : balance a b digs = 0) (l : List (List 𝔽)) :
    blockSign (middle a b digs :: l) = 0 := by
  have hn := List.ne_nil_of_length_pos (middle_even a b digs).1
  simp [blockSign,hn,middle_mu,hc]

theorem triple_first (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hx : blockSign l ≠ 0) (ht : blockSign (S::l) ≠ 0)
    (hw : W (baseWord l ++ S) = 2*p)
    (ha : a ≠ 0) (hb : b ≠ 0) (hd : validSteps digs) (hc : balance a b digs = 0)
    (h : survivor a b digs r j x)
    (hr : R.length = 2*t+2) (hvR : 0 ∉ R) (hm : mu R = a) :
    let w := baseWord (R::middle a b digs::S::l)
    W w = 32*3^digs.length*(p*3^t) ∧
    First (A w) ((27*3^digs.length + correctionSize digs.length r j)*(p*3^t))
      (a*((-S.headD 0)*(if r = 1 then x else x*(-S.headD 0)))) := by
  let M := middle a b digs
  let L := M::S::l
  let Y := A (baseWord (S::l))
  let n := digs.length
  let z := incoming l S ^ (3^n)
  let U := A (baseWord L)
  let N := 38*3^n*p*3^t
  have hp : 0 < p := by have := W_pos (baseWord l ++ S); omega
  have hM : 0 ∉ M := (middle_spec a b digs).2.2.1.mpr ⟨ha,hb,hd⟩
  have hvL : validBlocks L := by simp [validBlocks,L,hM,hu]; exact hv
  have he : W (baseWord L) = 8*3^n*p := by
    rw [base_weight _ hM,baseWord,W_zero,hw,(middle_spec a b digs).1,H_even]
    unfold n; ring
  have hwR : W (baseWord (R::L)) = 32*3^n*(p*3^t) := by
    rw [base_weight _ hvR,he,hr,H_even]; ring
  refine ⟨hwR,?_⟩
  have hpair : paired R L := ⟨middle_even _ _ _,by unfold posEven; omega⟩
  have hcr : crossing R L = C (-a)*Y^(18*3^n*3^t) := by
    rw [crossing,if_pos hpair]
    rw [show L.headD [] = middle a b digs by rfl, show L.tail = S::l by rfl,(middle_spec a b digs).2.1,
      (middle_spec a b digs).1,hr]
    rw [show 2*digs.length+2+(2*t+2)+1 = 2*(2+n+t)+1 by unfold n; omega,
      H_odd, pow_add, pow_add, show 2*(3^2*3^n*3^t) = 18*3^n*3^t by ring]
  have hwin := raised_window hvL (middle_cancel hc _) (by
    rw [he]; have : 0 < 3^n*p := by positivity
    rw [mul_assoc]; omega) (List.ne_nil_of_length_pos hpair.2.1) hvR (N := N)
    (by rw [hwR]; unfold N; have : 0 < 3^n*p*3^t := by positivity
        ring_nf at this ⊢; omega)
  rw [hcr,hm,hr,H_even] at hwin
  have hmu := ((blockSign_ne_iff _).mp ht S (by simp)).resolve_left
    (List.ne_nil_of_length_pos hs.1)
  have hi : Van (Y^(18*3^n*3^t)-z^(4*3^t)) (N+1) := incoming_match hv hu hs hmu hw n t
  have herr : Van (A (baseWord (R::L))-C a*(U^(4*3^t)-z^(4*3^t))) (N+1) := by
    apply hwin.trans
    rw [map_neg,show -C a * Y^(18*3^n*3^t) + C a * A (baseWord L)^(4*3^t) -
      C a*(U^(4*3^t)-z^(4*3^t)) = -C a*(Y^(18*3^n*3^t)-z^(4*3^t)) by unfold U; ring]
    exact hi.left _
  have hz := (left_terms hv hu hs hx hw).2.1.pow (3^n)
  rw [field_frob] at hz
  have hl := Nat.mul_lt_mul_of_pos_right (survivor_size h).1 hp
  have hh := Nat.mul_le_mul_right (p*3^t) (survivor_size h).2.1
  have hf := (fourth_first hz (center_first hv hu hs hx ht hw ha hb hd hc h)
    (by unfold n; ring_nf at hl ⊢; exact hl) t).scale ha
  rw [show 3^t*(3*(3^n*(9*p))+correctionSize digs.length r j*p) =
    (27*3^n + correctionSize digs.length r j)*(p*3^t) by ring] at hf
  apply hf.congr herr
  unfold N n
  ring_nf at hh ⊢
  omega

end WittCarryAtlas.Ternary
