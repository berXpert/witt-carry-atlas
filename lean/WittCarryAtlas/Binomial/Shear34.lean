import Mathlib.RingTheory.Ideal.Quotient.Basic
import Mathlib.RingTheory.Nilpotent.Basic
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! # Sparse pair action and elementary shear words over ternary jets -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Shear34
local notation "𝔽" => ZMod 3

def trunc (m : ℕ) := Ideal.span ({X^(m+1)} : Set (Polynomial 𝔽))
abbrev R (m : ℕ) := Polynomial 𝔽 ⧸ trunc m
abbrev State (m : ℕ) := R m × R m

def x (m : ℕ) : R m := Ideal.Quotient.mk (trunc m) X
def scalar (m : ℕ) : 𝔽 →+* R m := (Ideal.Quotient.mk (trunc m)).comp C
def ct (m : ℕ) : R m →+* 𝔽 :=
  Ideal.Quotient.lift (trunc m) (evalRingHom 0) (by
    intro p hp
    obtain ⟨q,rfl⟩ := Ideal.mem_span_singleton.mp hp
    simp [evalRingHom])

variable {m : ℕ} {l p : 𝔽}

@[simp] theorem ct_scalar (m : ℕ) (v : 𝔽) : ct m (scalar m v) = v := by
  change eval 0 (C v) = v
  simp

@[simp] theorem ct_x (m : ℕ) : ct m (x m) = 0 := by
  change eval 0 (X : Polynomial 𝔽) = 0
  simp

theorem nil (m : ℕ) : x m^(m+1) = 0 := by
  rw [x,← map_pow,Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.mem_span_singleton.mpr (dvd_refl _)

def den (m : ℕ) (l p : 𝔽) := 1 + scalar m p * scalar m l * x m

theorem unit_den (m : ℕ) (l p : 𝔽) : IsUnit (den m l p) := by
  apply IsNilpotent.isUnit_one_add
  exact ⟨m+1, by rw [mul_pow,nil,mul_zero]⟩

def forward (l p : 𝔽) (w : State m) : State m :=
  (den m l p * w.1, w.2 + scalar m p * scalar m l * w.1 + scalar m p)

def backward (l p : 𝔽) (w : State m) : State m :=
  let a := Ring.inverse (den m l p) * w.1
  (a, w.2 - scalar m p - scalar m p * scalar m l * a)

def P (m : ℕ) (l p : 𝔽) : Equiv.Perm (State m) where
  toFun := forward l p
  invFun := backward l p
  left_inv := by
    intro w
    simp only [backward,forward,Ring.inverse_mul_cancel_left _ _ (unit_den m l p),
      add_sub_cancel_right,Prod.mk.eta]
  right_inv := by
    intro w
    simp only [backward,forward,← mul_assoc (den m l p),Ring.mul_inverse_cancel _ (unit_den m l p),
      one_mul,sub_add_cancel,Prod.mk.eta]

def shift (q : 𝔽) (w : State m) : State m :=
  let z := ct m w.2
  (w.1 + scalar m q * scalar m z * x m * (w.2 + scalar m z), w.2)

def Q (m : ℕ) (q : 𝔽) : Equiv.Perm (State m) where
  toFun := shift q
  invFun := shift (-q)
  left_inv := by
    intro w
    apply Prod.ext
    · simp only [shift,map_neg]; ring
    · rfl
  right_inv := by
    intro w
    apply Prod.ext
    · simp only [shift,map_neg]; ring
    · rfl

def T (m : ℕ) (l p q : 𝔽) := P m l p |>.trans (Q m q)

theorem constants (hl : l ≠ 0) (p q : 𝔽) (w : State m) (hw : ct m w.1 = l) :
    ct m (T m l p q w).1 = l ∧ ct m (T m l p q w).2 = ct m w.2 - p := by
  change ct m (shift q (forward l p w)).1 = l ∧ ct m (shift q (forward l p w)).2 = _
  simp [shift,forward,den,hw]
  have e : l*l = 1 := (show ∀ a : 𝔽, a ≠ 0 → a*a = 1 by decide) l hl
  rw [mul_assoc,e,mul_one,add_assoc,show p+p = -p from
    (show ∀ a : 𝔽, a+a = -a by decide) p,sub_eq_add_neg]

def L (m : ℕ) (l p : 𝔽) :=
  ((P m l p).trans (Q m 1)).trans (P m l p).symm

def y (l p : 𝔽) (w : State m) := w.2 + scalar m p * scalar m l * w.1

private theorem sq (m : ℕ) (hp : p ≠ 0) : scalar m p * scalar m p = 1 := by
  rw [← map_mul,show p*p = 1 from (show ∀ a : 𝔽, a ≠ 0 → a*a = 1 by decide) p hp,map_one]

private theorem other (l p : 𝔽) (w : State m) :
    y l (-p) w = y l p w + scalar m p * scalar m l * w.1 := by
  rw [y,y,add_assoc,← add_mul,← add_mul,← map_add,
    show p+p = -p from (show ∀ a : 𝔽, a+a = -a by decide) p]

theorem shear (hl : l ≠ 0) (hp : p ≠ 0) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    y l p (L m l p w) = y l p w ∧
    y l (-p) (L m l p w) =
      y l (-p) w - scalar m l * x m * Ring.inverse (den m l p) * y l p w := by
  let v := shift 1 (forward l p w)
  let u := backward l p v
  have hv : ct m (forward l p w).2 = -p := by
    have e := (constants hl p 1 w hw).2
    rw [hz,zero_sub] at e
    exact e
  have h1 : y l p u = y l p w := by
    change v.2 - scalar m p - scalar m p * scalar m l * u.1 + scalar m p * scalar m l * u.1 = _
    rw [sub_add_cancel]
    change y l p w + scalar m p - scalar m p = _
    rw [add_sub_cancel_right]
  have h2 : v.1 = den m l p * w.1 - scalar m p * x m * y l p w := by
    dsimp only [v,shift]
    rw [hv,map_one,map_neg,one_mul]
    change den m l p * w.1 + (-scalar m p) * x m * (y l p w + scalar m p + -scalar m p) = _
    ring
  have h3 : u.1 = w.1 - Ring.inverse (den m l p) * (scalar m p * x m * y l p w) := by
    change Ring.inverse (den m l p) * v.1 = _
    rw [h2,mul_sub,Ring.inverse_mul_cancel_left _ _ (unit_den m l p)]
  refine ⟨h1,?_⟩
  change y l (-p) u = _
  rw [other,other,h1,h3]
  calc
    _ = y l p w + scalar m p * scalar m l * w.1 -
        (scalar m p * scalar m p) * scalar m l * x m * Ring.inverse (den m l p) * y l p w := by ring
    _ = _ := by rw [sq m hp,one_mul]

theorem zero_fiber (hl : l ≠ 0) (hp : p ≠ 0) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    ct m (L m l p w).1 = l ∧ ct m (L m l p w).2 = 0 := by
  have h1 := congrArg (ct m) (shear hl hp w hw hz).1
  have h2 := congrArg (ct m) (shear hl hp w hw hz).2
  simp [y,hw,hz] at h1 h2
  exact (show ∀ a b c d : 𝔽, c ≠ 0 → d ≠ 0 →
    b + d*c*a = d*c*c → b + -(d*c*a) = -(d*c*c) → a = c ∧ b = 0 by decide)
    _ _ _ _ hl hp h1 h2

/-- The pair acting on an input whose second constant is zero. -/
private theorem first (hl : l ≠ 0) (p q : 𝔽) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    T m l p q w =
      (den m l p * w.1 + scalar m q * (-scalar m p) * x m * y l p w,
        y l p w + scalar m p) := by
  have hv : ct m (forward l p w).2 = -p := by
    have e := (constants hl p q w hw).2
    rw [hz,zero_sub] at e
    exact e
  change shift q (forward l p w) = _
  dsimp only [shift]
  rw [hv,map_neg]
  change (_, y l p w + scalar m p) = _
  simp only [forward,y,add_neg_cancel_right]

private theorem second (hl : l ≠ 0) (p q : 𝔽) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    T m l (-p) 1 (T m l p q w) = forward l (-p) (T m l p q w) := by
  obtain ⟨hx,hy⟩ := constants hl p q w hw
  have hv : ct m (forward l (-p) (T m l p q w)).2 = 0 := by
    have e := (constants hl (-p) 1 _ hx).2
    rw [hy,hz,zero_sub,sub_self] at e
    exact e
  change shift 1 (forward l (-p) (T m l p q w)) = _
  simp [shift,hv]

theorem two_pair (hl : l ≠ 0) (hp : p ≠ 0) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    T m l (-p) 1 (T m l p p w) =
      ((1 - scalar m p * scalar m l * x m) * (w.1 - x m * w.2),
        den m l p * w.2) := by
  rw [second hl p p w hw hz,first hl p p w hw hz]
  have h : scalar m p * (-scalar m p) = -1 := by
    calc
      _ = -(scalar m p * scalar m p) := by ring
      _ = _ := by rw [sq m hp]
  rw [h]
  simp only [forward,y,den,map_neg]
  apply Prod.ext <;> dsimp <;> ring

theorem opposite (hl : l ≠ 0) (w : State m)
    (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    T m l (-1) 1 (T m l 1 (-1) w) =
      ((1 - scalar m l * x m) * (den m l 1 * w.1 + x m * y l 1 w),
       (1 - scalar m l * x m) * w.2 + x m * w.1) := by
  rw [second hl 1 (-1) w hw hz,first hl 1 (-1) w hw hz]
  simp only [forward,y,den,map_neg,map_one]
  apply Prod.ext
  · dsimp; ring
  · dsimp
    have h : scalar m l + scalar m l = -scalar m l := by
      rw [← map_add,show l+l = -l from (show ∀ a : 𝔽, a+a = -a by decide) l,map_neg]
    calc
      _ = w.2 - scalar m l * x m * w.2 -
          (scalar m l + scalar m l) * scalar m l * x m * w.1 := by ring
      _ = _ := by rw [h,show (-scalar m l)*scalar m l = -1 by
                      rw [← sq m hl]; ring]; ring

theorem doubleP (hl : l ≠ 0) (w : State m) :
    P m l (-1) (P m l 1 w) = ((1 - x m^2) * w.1, w.2 - x m * w.1) := by
  change forward l (-1) (forward l 1 w) = _
  simp only [forward,den,map_neg,map_one]
  apply Prod.ext
  · dsimp
    calc
      _ = (1 - (scalar m l * scalar m l) * x m^2) * w.1 := by ring
      _ = _ := by rw [sq m hl,one_mul]
  · dsimp
    calc
      _ = w.2 - (scalar m l * scalar m l) * x m * w.1 := by ring
      _ = _ := by rw [sq m hl,one_mul]

/-- Signed expressions use chronological concatenation. -/
inductive Word where
  | pair (p q : 𝔽)
  | seq (a b : Word)
  | inv (a : Word)

namespace Word

def len : Word → ℕ
  | pair _ _ => 1
  | seq a b => a.len + b.len
  | inv a => a.len

def exponent : Word → ℤ
  | pair _ _ => 1
  | seq a b => a.exponent + b.exponent
  | inv a => -a.exponent

def legal : Word → Prop
  | pair p q => p ≠ 0 ∧ q ≠ 0
  | seq a b => a.legal ∧ b.legal
  | inv a => a.legal

def run (m : ℕ) (l : 𝔽) : Word → Equiv.Perm (State m)
  | pair p q => T m l p q
  | seq a b => (run m l a).trans (run m l b)
  | inv a => (run m l a).symm

def qStep := seq (inv (pair 1 1)) (pair 1 (-1))
def pStep (p : 𝔽) := seq (pair p 1) (inv qStep)
def loop (p : 𝔽) := seq (seq (pStep p) qStep) (inv (pStep p))
def third := seq (seq (loop 1) (inv (loop (-1)))) (seq (pStep 1) (pStep (-1)))

theorem accounting (hp : p ≠ 0) :
    qStep.legal ∧ qStep.len = 2 ∧ qStep.exponent = 0 ∧
    (pStep p).legal ∧ (pStep p).len = 3 ∧ (pStep p).exponent = 1 ∧
    (loop p).legal ∧ (loop p).len = 8 ∧ (loop p).exponent = 0 ∧
    third.legal ∧ third.len = 22 ∧ third.exponent = 2 := by
  simp [qStep,pStep,loop,third,legal,len,exponent,hp]

theorem run_qStep (m : ℕ) (l : 𝔽) : run m l qStep = Q m 1 := by
  apply Equiv.ext
  intro w
  change Q m (-1) (P m l 1 ((P m l 1).symm ((Q m 1).symm w))) = _
  rw [Equiv.apply_symm_apply]
  change shift (-1) (shift (-1) w) = shift 1 w
  have h : scalar m (-1) + scalar m (-1) = scalar m 1 := by
    rw [← map_add,show (-1 : 𝔽) + -1 = 1 by decide]
  conv => rhs; unfold shift; rw [← h]
  apply Prod.ext
  · dsimp [shift]; ring
  · rfl

theorem run_pStep (m : ℕ) (l p : 𝔽) : run m l (pStep p) = P m l p := by
  rw [pStep,run,run,run,run_qStep]
  apply Equiv.ext
  intro w
  exact Equiv.symm_apply_apply (Q m 1) (P m l p w)

theorem run_loop (m : ℕ) (l p : 𝔽) : run m l (loop p) = L m l p := by
  rw [loop,run,run,run,run_pStep,run_qStep]
  rfl

/-- Positive pair programs indexed by the exact number of digit pairs used. -/
inductive Path (m : ℕ) (l : 𝔽) : ℕ → Equiv.Perm (State m) → Prop where
  | pair {a b : 𝔽} (ha : a ≠ 0) (hb : b ≠ 0) : Path m l 1 (T m l a b)
  | seq {i j : ℕ} {U V : Equiv.Perm (State m)} (a : Path m l i U) (b : Path m l j V) :
      Path m l (i+j) (U.trans V)

/-- If each inverse costs M−1 positive letters, count positive and negative
occurrences separately, including when inversion reverses a product. -/
theorem expansion {M : ℕ}
    (hi : ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → Path m l (M-1) (T m l a b).symm)
    {w : Word} (hw : w.legal) :
    ∃ a b : ℕ, a+b = w.len ∧ (a : ℤ)-b = w.exponent ∧
      Path m l (a+(M-1)*b) (run m l w) ∧
      Path m l (b+(M-1)*a) (run m l w).symm := by
  induction w with
  | pair p q =>
    rw [legal] at hw
    refine ⟨1,0,rfl,by simp [exponent],?_,?_⟩
    · simpa [run] using Path.pair (m := m) (l := l) hw.1 hw.2
    · simpa [run] using hi p q hw.1 hw.2
  | seq u v ihu ihv =>
    rw [legal] at hw
    obtain ⟨a,b,hlen,hex,hf,hr⟩ := ihu hw.1
    obtain ⟨c,d,klen,kex,kf,kr⟩ := ihv hw.2
    refine ⟨a+c,b+d,?_,?_,?_,?_⟩
    · rw [len]; omega
    · rw [exponent]; omega
    · rw [show a+c+(M-1)*(b+d) = a+(M-1)*b+(c+(M-1)*d) by ring,run]
      exact hf.seq kf
    · rw [show b+d+(M-1)*(a+c) = d+(M-1)*c+(b+(M-1)*a) by ring,run]
      exact kr.seq hr
  | inv u ih =>
    rw [legal] at hw
    obtain ⟨a,b,hlen,hex,hf,hr⟩ := ih hw
    exact ⟨b,a,by rw [len]; omega,by rw [exponent]; omega,by rw [run]; exact hr,
      by rw [run]; exact hf⟩

theorem loop_length {M : ℕ} (hm : 0 < M)
    (hi : ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → Path m l (M-1) (T m l a b).symm)
    (hp : p ≠ 0) :
    Path m l (4*M) (L m l p) ∧ Path m l (4*M) (L m l p).symm := by
  obtain ⟨_,_,_,_,_,_,hw,h8,h0,_⟩ := accounting hp
  obtain ⟨a,b,hlen,hex,hf,hr⟩ := expansion hi hw
  rw [h8] at hlen
  rw [h0] at hex
  have ha : a = 4 := by omega
  have hb : b = 4 := by omega
  rw [ha,hb,show 4+(M-1)*4 = 4*M by omega,run_loop] at hf hr
  exact ⟨hf,hr⟩

/-- The length consequence of a common positive period. -/
theorem period_length {M : ℕ} (hm : 1 < M)
    (period : ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → (T m l a b)^M = 1)
    (hp : p ≠ 0) :
    Path m l (4*M) (L m l p) ∧ Path m l (4*M) (L m l p).symm := by
  refine loop_length (by omega) ?_ hp
  intro a b ha hb
  let U := T m l a b
  have pos : ∀ k : ℕ, Path m l (k+1) (U^(k+1)) := by
    intro k
    induction k with
    | zero => rw [zero_add,pow_one]; exact Path.pair ha hb
    | succ k ih =>
      rw [pow_succ']
      exact ih.seq (Path.pair ha hb)
  have he : U^(M-1) = U⁻¹ := by
    apply eq_inv_of_mul_eq_one_left
    rw [← pow_succ,Nat.sub_add_cancel (by omega : 1 ≤ M)]
    exact period a b ha hb
  have h := pos (M-2)
  rw [show M-2+1 = M-1 by omega,he] at h
  exact h

end Word
end WittCarryAtlas.Binomial.Shear34
