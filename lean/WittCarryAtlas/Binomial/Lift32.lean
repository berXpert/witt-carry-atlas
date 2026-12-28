import WittCarryAtlas.Binomial.Lift31
import Mathlib.Algebra.Polynomial.Derivative

/-! # Substitution on the canonical mixed jets

All inputs are polynomials over the ternary field. The child is read at
multiples of three. The arithmetic realization of the orbits is external.
-/
noncomputable section
set_option maxRecDepth 4096
open Polynomial
namespace WittCarryAtlas.Binomial.Lift32
open Witt Ternary Lift27 Lift29 Lift30
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "J" => jet 432
variable {f G : 𝒫} {s : 𝔽}

def root (f : 𝒫) := f^378 - f^402 - f^406 + f^408
def child (f : 𝒫) := f^(378*3) - f^(402*3) - f^(406*3) + f^(408*3)
def H (f : 𝒫) (i : ℕ) := (child f).coeff (3*i)
def origin (f : 𝒫) := f^324 - f^402 - f^406 - f^408 - f^422 - f^424 - f^426

private theorem cube (p : 𝒫) (a b c d : ℕ) :
    p^(a*3) - p^(b*3) - p^(c*3) + p^(d*3) = (p^a - p^b - p^c + p^d)^3 := by
  simp only [add_pow_char,sub_pow_char,← pow_mul]

theorem compressed (f : 𝒫) (i : ℕ) : H f i = (root f).coeff i := by
  have h : child f = root f ^ 3 := by
    unfold child root
    exact cube f 378 402 406 408
  rw [H,h,← expand_cube,coeff_expand_mul' (by decide : 0 < 3)]

private theorem shifted (G : 𝒫) (i j : ℕ) :
    ((X*G)^i).coeff j = if i ≤ j then (G^i).coeff (j-i) else 0 := by
  rw [mul_pow,coeff_X_pow_mul']

private theorem frob (p : 𝒫) (r : ℕ) : p^(3^r) = expand 𝔽 (3^r) p := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ,pow_mul,← expand_cube,ih,← expand_mul,Nat.mul_comm 3]

private theorem sparse (G : 𝒫) (i m r j : ℕ) (hi : i = m*3^r) (hj : ¬3^r ∣ j) :
    (G^i).coeff j = 0 := by
  rw [hi,pow_mul,frob,coeff_expand (by positivity),if_neg hj]

private theorem linear (h : G.coeff 0 = 1) (n : ℕ) :
    (G^n).coeff 1 = (n : 𝔽) * G.coeff 1 := by
  have e := congrArg (eval 0) (derivative_pow G n)
  simpa only [eval_mul,eval_pow,eval_C,← coeff_zero_eq_eval_zero,coeff_derivative,
    Nat.cast_zero,zero_add,mul_one,h,one_pow] using e

private theorem zero (h : G.coeff 0 = 1) (n : ℕ) : (G^n).coeff 0 = 1 := by
  rw [coeff_zero_eq_eval_zero,eval_pow,← coeff_zero_eq_eval_zero,h,one_pow]

private theorem mul3 (a b : 𝒫) :
    (a*b).coeff 3 = a.coeff 0*b.coeff 3 + a.coeff 1*b.coeff 2 +
      a.coeff 2*b.coeff 1 + a.coeff 3*b.coeff 0 := by
  rw [coeff_mul,Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j =>
    a.coeff i * b.coeff j]
  simp [Finset.sum_range_succ]

private theorem at9 (h : G.coeff 0 = 1) :
    (G^402).coeff 9 = -G.coeff 3 - G.coeff 1 * G.coeff 2 - G.coeff 1 := by
  have e : G^402 = (G^2 * (G^44)^3)^3 := by rw [← pow_mul,← pow_add,← pow_mul]
  have a : ((G^44)^3).coeff 3 = -G.coeff 1 := by
    rw [← expand_cube,coeff_expand (by decide : 0 < 3),if_pos (by decide),show 3/3 = 1 by decide,
      linear h,show ((44 : ℕ) : 𝔽) = -1 by decide,neg_one_mul]
  have b := sparse G 132 44 1 1 (by decide) (by decide)
  have d := sparse G 132 44 1 2 (by decide) (by decide)
  have k : (G^44)^3 = G^132 := (pow_mul G 44 3).symm
  rw [k] at a
  rw [e,← expand_cube,show 9 = 3*3 by decide,coeff_expand_mul (by decide : 0 < 3),
    k,mul3,a,b,d,zero h,zero h,sq,mul3,h]
  have sum (x : 𝔽) : x+x = -x := (show ∀ x : 𝔽, x+x = -x by decide) x
  calc
    _ = (G.coeff 3 + G.coeff 3) + (G.coeff 1*G.coeff 2 + G.coeff 1*G.coeff 2)
      - G.coeff 1 := by ring
    _ = _ := by rw [sum,sum]; ring

private theorem drop405 (h : G.coeff 0 = 1) (i j : ℕ) (hj : j < 81) :
    (G^(405+i)).coeff j = (G^i).coeff j := by
  have hv : Van (G^5-1) 1 := le_order_iff.mpr fun a ha => by
    rw [show a = 0 by omega,coeff_sub,zero h,coeff_one_zero,sub_self]
  have he := hv.pow (3^4)
  rw [sub_pow_char_pow,← pow_mul,one_pow] at he
  have hx : Van (G^405-1) 81 := he
  have hh := le_order_iff.mp (hx.right (G^i)) j hj
  rwa [sub_mul,one_mul,← pow_add,coeff_sub,sub_eq_zero] at hh

private theorem low406 (h : G.coeff 0 = 1) (j : ℕ) (hj : j < 81) :
    (G^406).coeff j = G.coeff j := by
  simpa using drop405 h 1 j hj

private theorem low408 (h : G.coeff 0 = 1) (j : ℕ) (hj : j < 81) (hd : 3 ∣ j) :
    (G^408).coeff j = G.coeff (j/3) := by
  have he : (G^408).coeff j = (G^3).coeff j := drop405 h 3 j hj
  rw [he,← expand_cube,coeff_expand (by decide : 0 < 3),if_pos hd]

theorem child_slots (h : G.coeff 0 = 1) :
    H (X*G) 407 = -G.coeff 1 ∧ H (X*G) 409 = -G.coeff 3 ∧
      H (X*G) 411 = G.coeff 3 + G.coeff 1*G.coeff 2 - G.coeff 1 - G.coeff 5 := by
  simp (disch := decide) only [compressed,root,coeff_sub,coeff_add,shifted,Nat.reduceSub,if_pos,if_neg]
  rw [sparse G 378 14 3 29 (by decide) (by decide),
      sparse G 378 14 3 31 (by decide) (by decide),
      sparse G 378 14 3 33 (by decide) (by decide),
      sparse G 402 134 1 5 (by decide) (by decide),
      sparse G 402 134 1 7 (by decide) (by decide),
      sparse G 408 136 1 1 (by decide) (by decide),
      low406 h 1 (by decide),low406 h 3 (by decide),low406 h 5 (by decide),
      low408 h 3 (by decide) (by decide),at9 h]
  have e : G.coeff 1+G.coeff 1 = -G.coeff 1 :=
    (show ∀ x : 𝔽, x+x = -x by decide) _
  simp only [zero_sub,sub_zero,add_zero,neg_sub,true_and,Nat.reduceDiv]
  calc
    _ = G.coeff 3 + G.coeff 1*G.coeff 2 + (G.coeff 1+G.coeff 1) - G.coeff 5 := by ring
    _ = _ := by rw [e]; ring

theorem parent_slots (h : G.coeff 0 = 1) :
    (origin (X*G)).coeff 405 = -G.coeff 1 ∧ (origin (X*G)).coeff 407 = -G.coeff 1 ∧
    (origin (X*G)).coeff 414 = H (X*G) 414 + G.coeff 2 ∧
    (origin (X*G)).coeff 423 = H (X*G) 423 + (G.coeff 5 + G.coeff 1) := by
  have a : (G^324).coeff 81 = G.coeff 1 := by
    rw [show 324 = 4*3^4 by decide,pow_mul,frob,show 81 = 1*3^4 by decide,
      coeff_expand_mul (by decide : 0 < 3^4),linear h,show ((4 : ℕ) : 𝔽) = 1 by decide,one_mul]
  have b : (G^402).coeff 3 = -G.coeff 1 := by
    rw [show 402 = 134*3 by decide,pow_mul,← expand_cube,
      coeff_expand (by decide : 0 < 3),if_pos (by decide),show 3/3 = 1 by decide,
      linear h,show ((134 : ℕ) : 𝔽) = -1 by decide,neg_one_mul]
  simp (disch := decide) only [compressed,root,origin,coeff_sub,coeff_add,shifted,Nat.reduceSub,if_pos,if_neg]
  rw [a,b,sparse G 324 4 4 83 (by decide) (by decide),
      sparse G 324 4 4 90 (by decide) (by decide),
      sparse G 324 4 4 99 (by decide) (by decide),
      sparse G 378 14 3 36 (by decide) (by decide),
      sparse G 378 14 3 45 (by decide) (by decide),
      sparse G 402 134 1 5 (by decide) (by decide),low406 h 1 (by decide),
      low408 h 6 (by decide) (by decide),low408 h 15 (by decide) (by decide),
      linear h 422,show ((422 : ℕ) : 𝔽) = -1 by decide,neg_one_mul]
  have e (x : 𝔽) : x+x = -x := (show ∀ y : 𝔽, y+y = -y by decide) x
  simp only [Nat.reduceDiv,sub_zero,sub_neg_eq_add,e,zero_sub,true_and]
  simp only [sub_eq_add_neg]
  constructor
  · rw [show -G.coeff 2 = G.coeff 2 + G.coeff 2 from (e _).symm]
    ring
  · rw [show -G.coeff 5 = G.coeff 5 + G.coeff 5 from (e _).symm]
    ring

theorem orbit_unit (hs : s ≠ 0) (h : G.coeff 0 = 1) :
    Labels (Lift31.reading s (H (X*G))) (J (C s*origin (X*G))) (J (X^405))
      (P X + G.coeff 1 • Q X) (Q X) s 0 1 := by
  obtain ⟨h7,h9,h11⟩ := child_slots h
  obtain ⟨hx,hz,hp,hq⟩ := parent_slots h
  apply Lift31.orbit hs h7 h9 h11
  · rw [slot_jet,coeff_C_mul,hx,mul_neg]
  · rw [slot_jet,coeff_C_mul,hz,mul_neg]
  · rw [slot_jet,coeff_C_mul,hp]
  · rw [slot_jet,coeff_C_mul,hq]

theorem orbit (hs : s ≠ 0) (hf : Tangent f) :
    Labels (Lift31.reading s (H f)) (J (C s*origin f)) (J (f^405))
      (P f) (Q f) s 0 1 := by
  have h : Van (f-X) 2 := hf
  have h0 : f.coeff 0 = 0 := by
    simpa using le_order_iff.mp h 0 (by decide)
  have h1 : f.coeff 1 = 1 := by
    simpa [sub_eq_zero] using le_order_iff.mp h 1 (by decide)
  obtain ⟨G,hG⟩ := X_pow_dvd_iff.mpr (show ∀ i < 1, f.coeff i = 0 from
    fun i hi => by rwa [show i = 0 by omega])
  rw [pow_one] at hG
  have hg : G.coeff 0 = 1 := by rwa [hG,coeff_X_mul] at h1
  have hc : (f-X).coeff 2 = G.coeff 1 := by rw [hG,coeff_sub,coeff_X_mul]; simp [coeff_X]
  rw [fixedA hf,moveP hf.step,hc,fixedQ hf,hG]
  exact orbit_unit hs hg

end WittCarryAtlas.Binomial.Lift32
