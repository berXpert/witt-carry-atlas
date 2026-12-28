import WittCarryAtlas.Algebra.Order
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Ring

/-! # Propagation at the terminal sparse slot and one inverse step -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Reverse40
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial 𝔽

variable {n : ℕ} {A B R Y R' Y' : 𝒫} {p z w : 𝔽}

def e (w : 𝔽) : 𝔽 := if w = 0 then 0 else 1
def r (w : 𝔽) : 𝔽 := if w = 0 then 1 else -1
def mult (p a : 𝔽) := p*(1+a)

def stepX (p a c : 𝔽) (A B : 𝒫) :=
  A + X * (C (mult p a) * A + C a * B + C c)

def stepY (p d : 𝔽) (A B : 𝒫) := B + C p * A + C d

def Terminal (n : ℕ) (l u v : 𝔽) (A B : 𝒫) :=
  (∀ j > n, A.coeff j = 0) ∧ (∀ j ≥ n, B.coeff j = 0) ∧ A.coeff n = l*(v-u)

theorem propagate {l u v : 𝔽} (hn : 0 < n) (h : Terminal n l u v A B) (p a c d : 𝔽) :
    Terminal (n+1) l (mult p a*u) (mult p a*v) (stepX p a c A B) (stepY p d A B) ∧
      (stepY p d A B).coeff n = p*A.coeff n := by
  obtain ⟨hA,hB,ht⟩ := h
  refine ⟨⟨?_,?_,?_⟩,?_⟩
  · rintro (_ | j) hj
    · omega
    rw [stepX,coeff_add,coeff_X_mul,coeff_add,coeff_add,coeff_C_mul,coeff_C_mul,
      hA _ (by omega),hA _ (by omega),hB _ (by omega),coeff_C_of_ne_zero (by omega)]
    ring
  · intro j hj
    rw [stepY,coeff_add,coeff_add,coeff_C_mul,hB _ (by omega),hA _ (by omega),
      coeff_C_of_ne_zero (by omega)]
    ring
  · rw [stepX,coeff_add,coeff_X_mul,coeff_add,coeff_add,coeff_C_mul,coeff_C_mul,
      hA _ (by omega),ht,hB _ le_rfl,coeff_C_of_ne_zero (by omega)]
    ring
  · rw [stepY,coeff_add,coeff_add,coeff_C_mul,hB _ le_rfl,coeff_C_of_ne_zero (by omega)]
    ring

theorem adjacent {l u v : 𝔽} (hn : 0 < n) (h : Terminal n l u v A B) (p w c d : 𝔽) :
    (stepY p d A B).coeff n = r w * (stepX p (e w) c A B).coeff (n+1) := by
  obtain ⟨⟨_,_,hx⟩,hy⟩ := propagate hn h p (e w) c d
  rw [hy,hx,h.2.2,mult]
  have eq : r w * (1+e w) = 1 := (show ∀ a : 𝔽, r a * (1+e a) = 1 by decide) w
  calc
    _ = p*(l*(v-u))*(r w*(1+e w)) := by rw [eq,mul_one]
    _ = _ := by ring

/-- Cancellation by a polynomial with nonzero constant in any finite window. -/
theorem cancel (ha : A.coeff 0 ≠ 0) : X^n ∣ A*B ↔ X^n ∣ B := by
  refine ⟨?_,fun h => dvd_mul_of_dvd_right h _⟩
  induction n generalizing B with
  | zero => simp
  | succ n ih =>
    intro h
    have h0 := X_pow_dvd_iff.mp h 0 (by omega)
    rw [mul_coeff_zero] at h0
    obtain ⟨P,rfl⟩ := X_dvd_iff.mpr ((mul_eq_zero.mp h0).resolve_left ha)
    rw [pow_succ',mul_left_comm A,(mul_dvd_mul_iff_left X_ne_zero)] at h
    rw [pow_succ',(mul_dvd_mul_iff_left X_ne_zero)]
    exact ih h

def den (p w : 𝔽) (R : 𝒫) := X+C (mult p (e w))+C (e w)*R
def back (w : 𝔽) (Y : 𝒫) := X-C (e w)*Y
def residual (p w : 𝔽) (R Y : 𝒫) := den p w R * Y - X*(C p+R)
def Step (n : ℕ) (p w : 𝔽) (R Y : 𝒫) := X^n ∣ residual p w R Y

theorem inverse : Step n p w R Y ↔
    X^n ∣ (X+C (mult p (e w)))*Y-X*C p-back w Y*R := by
  rw [Step,show residual p w R Y = (X+C (mult p (e w)))*Y-X*C p-back w Y*R by
    unfold residual den back; ring]

theorem den_unit (hp : p ≠ 0) (hr : R.coeff 0 = 0) : (den p w R).coeff 0 ≠ 0 := by
  simp [den,hr,mult,hp]
  exact (show ∀ a : 𝔽, 1+e a ≠ 0 by decide) w

theorem loss (hy : Y.coeff 0 = 0) (hy1 : Y.coeff 1 = r w) :
    HasOrder (back w Y) 1 := by
  rw [hasOrder_iff]
  constructor
  · intro i hi
    have : i = 0 := by omega
    simp [this,back,hy]
  · rw [back,coeff_sub,coeff_X_one,coeff_C_mul,hy1]
    exact (show ∀ a : 𝔽, 1-e a*r a ≠ 0 by decide) w

theorem precision (hp : p ≠ 0) (hr : R.coeff 0 = 0)
    (hy : Y'.coeff 0 = 0) (hy1 : Y'.coeff 1 = r w)
    (h : Step (n+1) p w R Y) (h' : Step (n+1) p w R' Y') :
    X^(n+1) ∣ Y-Y' ↔ X^n ∣ R-R' := by
  have he : X^(n+1) ∣ den p w R*(Y-Y') - back w Y'*(R-R') := by
    rw [show den p w R*(Y-Y') - back w Y'*(R-R') =
      residual p w R Y - residual p w R' Y' by unfold residual den back; ring]
    exact dvd_sub h h'
  have hb := loss hy hy1
  obtain ⟨Q,hQ⟩ := X_dvd_iff.mpr ((hasOrder_iff.mp hb).1 0 (by decide))
  have h0 := hb.coeff_ne_zero
  rw [hQ,show 1 = 0+1 by rfl,coeff_X_mul] at h0
  rw [← cancel (den_unit (w := w) hp hr),← cancel (B := R-R') h0]
  rw [hQ,mul_assoc X,pow_succ'] at he
  rw [pow_succ']
  constructor
  · intro hx
    have hh := dvd_sub hx he
    rw [sub_sub_cancel,mul_dvd_mul_iff_left X_ne_zero] at hh
    exact hh
  · intro hx
    have hh := dvd_add he (mul_dvd_mul_left X hx)
    rwa [sub_add_cancel] at hh

def decode (w c : 𝔽) := if c = 0 then -w else c

theorem read (hn : 3 ≤ n) (hp : p ≠ 0) (hw : w = z-p)
    (hr : R.coeff 0 = 0) (hs : R.coeff 1 = r z) (h : Step n p w R Y) :
    Y.coeff 0 = 0 ∧ Y.coeff 1 = r w ∧ Y.coeff 2 = p*(r z-1) ∧
      decode w (Y.coeff 2) = p := by
  have h0 := X_pow_dvd_iff.mp h 0 (by omega)
  rw [residual,coeff_sub,mul_coeff_zero,coeff_X_mul_zero,sub_zero] at h0
  have hy := (mul_eq_zero.mp h0).resolve_left (den_unit hp hr)
  have h1 := X_pow_dvd_iff.mp h 1 (by omega)
  have h2 := X_pow_dvd_iff.mp h 2 (by omega)
  have f0 : (den p w R).coeff 0 = mult p (e w) := by simp [den,hr]
  have f1 : (den p w R).coeff 1 = 1+e w*r z := by simp [den,hs]
  rw [residual,coeff_sub,coeff_X_mul,coeff_add,coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => (den p w R).coeff i * Y.coeff j] at h1 h2
  simp [Finset.sum_range_succ,hy,hr,hs,f0,f1] at h1 h2
  have hy1 : Y.coeff 1 = r w := by
    exact (show ∀ a b c : 𝔽, a ≠ 0 → mult a (e b)*c-a=0 → c=r b by decide)
      p w _ hp h1
  rw [hy1] at h2
  have ht : Y.coeff 2 = p*(r z-1) := by
    subst w
    exact (show ∀ a b c : 𝔽, a ≠ 0 →
      mult a (e (b-a))*c+(1+e (b-a)*r b)*r (b-a)-r b=0 → c=a*(r b-1) by decide)
      p z _ hp h2
  refine ⟨hy,hy1,ht,?_⟩
  rw [ht,hw]
  exact (show ∀ a b : 𝔽, a ≠ 0 → decode (b-a) (a*(r b-1))=a by decide) p z hp

/-- Convert the affine truncation and cross-multiplied ratio readings into Step. -/
theorem of_windows {A' B' : 𝒫} (ha : A.coeff 0 ≠ 0)
    (hx : X^n ∣ A' - ((X+C (mult p (e w)))*A + C (e w)*B))
    (hy : X^n ∣ B' - X*(C p*A+B))
    (hr : X^n ∣ B-R*A) (hs : X^n ∣ A'*Y-B') : Step n p w R Y := by
  rw [Step,← cancel ha]
  have h := dvd_add (dvd_add (dvd_sub hs (dvd_mul_of_dvd_left hx Y)) hy)
    (dvd_mul_of_dvd_left hr (back w Y))
  convert h using 1
  unfold residual den back
  ring

theorem ratio_head (hn : 2 ≤ n) (ha : A.coeff 0 ≠ 0)
    (hb : B.coeff 0 = 0) (hb1 : B.coeff 1 = r z*A.coeff 0)
    (hr : X^n ∣ B-R*A) : R.coeff 0 = 0 ∧ R.coeff 1 = r z := by
  have h := X_pow_dvd_iff.mp hr 0 (by omega)
  rw [coeff_sub,hb,mul_coeff_zero,zero_sub,neg_eq_zero] at h
  have h0 := (mul_eq_zero.mp h).resolve_right ha
  refine ⟨h0,?_⟩
  have h1 := X_pow_dvd_iff.mp hr 1 (by omega)
  rw [coeff_sub,hb1,coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => R.coeff i * A.coeff j] at h1
  apply mul_right_cancel₀ ha
  symm
  apply sub_eq_zero.mp
  simpa [Finset.sum_range_succ,h0] using h1

/-- With a common destination and at least three coefficients,
the output comparison recovers the last digit, the predecessor
constant and exactly one fewer coefficient of the predecessor ratio. -/
theorem single_reverse {p' z' : 𝔽} (hn : 2 ≤ n)
    (hp : p ≠ 0) (hw : w = z-p) (hr : R.coeff 0 = 0) (hs : R.coeff 1 = r z)
    (h : Step (n+1) p w R Y)
    (hp' : p' ≠ 0) (hw' : w = z'-p') (hr' : R'.coeff 0 = 0) (hs' : R'.coeff 1 = r z')
    (h' : Step (n+1) p' w R' Y') :
    X^(n+1) ∣ Y-Y' ↔ p=p' ∧ z=z' ∧ X^n ∣ R-R' := by
  obtain ⟨_,_,_,d⟩ := read (by omega) hp hw hr hs h
  obtain ⟨h0,h1,_,d'⟩ := read (by omega) hp' hw' hr' hs' h'
  constructor
  · intro hy
    have hc := X_pow_dvd_iff.mp hy 2 (by omega)
    rw [coeff_sub,sub_eq_zero] at hc
    rw [hc,d'] at d
    subst p'
    have he := hw.symm.trans hw'
    exact ⟨rfl,sub_left_inj.mp he,(precision hp hr h0 h1 h h').mp hy⟩
  · rintro ⟨rfl,rfl,he⟩
    exact (precision hp hr h0 h1 h h').mpr he

def Rev (n : ℕ) (A U : 𝒫) := ∀ j ≤ n, U.coeff j = A.coeff (n-j)

/-- Affine corrections occur at ordinary slots 0 and 1 only. -/
theorem windows {U V U' V' : 𝒫} (p a c d : 𝔽)
    (hA : A.coeff (n+1) = 0) (hB : B.coeff (n+1) = 0)
    (hu : Rev n A U) (hv : Rev n B V)
    (hu' : Rev (n+1) (stepX p a c A B) U') (hv' : Rev (n+1) (stepY p d A B) V') :
    X^n ∣ U' - ((X+C (mult p a))*U + C a*V) ∧
    X^n ∣ V' - X*(C p*U+V) := by
  constructor
  · rw [X_pow_dvd_iff]
    intro j hj
    rw [coeff_sub,sub_eq_zero,hu' _ (by omega),stepX,coeff_add,
      show n+1-j = n-j+1 by omega,coeff_X_mul,coeff_add,coeff_add,
      coeff_C_of_ne_zero (by omega),coeff_C_mul,coeff_C_mul,add_zero,
      add_mul,coeff_add,coeff_add,coeff_C_mul,coeff_C_mul,hu _ hj.le,hv _ hj.le]
    have h : (X*U).coeff j = A.coeff (n-j+1) := by
      cases j with
      | zero => simp [hA]
      | succ k => rw [coeff_X_mul,hu _ (by omega),show n-(k+1)+1 = n-k by omega]
    rw [h,add_assoc]
  · rw [X_pow_dvd_iff]
    intro j hj
    rw [coeff_sub,sub_eq_zero,hv' _ (by omega),stepY,coeff_add,coeff_add,
      coeff_C_of_ne_zero (by omega),coeff_C_mul,add_zero]
    cases j with
    | zero => simp [hA,hB]
    | succ k =>
      rw [coeff_X_mul,coeff_add,coeff_C_mul,hu _ (by omega),hv _ (by omega),
        show n+1-(k+1) = n-k by omega,add_comm]

end WittCarryAtlas.Binomial.Reverse40
