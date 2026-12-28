import WittCarryAtlas.Binomial.Reverse40
import Mathlib.Algebra.Polynomial.Reverse

/-! # Iterated suffix comparison from an arbitrary stable degree -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Reverse41
open Reverse40
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial 𝔽

variable {d d' j k : ℕ} {z p z' p' : ℕ → 𝔽} {R R' : ℕ → 𝒫}

/-- Index i is measured from the start of the compared suffix.
The i-th transfer is available strictly below degree d+i. -/
structure Track (d j : ℕ) (z p : ℕ → 𝔽) (R : ℕ → 𝒫) : Prop where
  digit : ∀ i < j, p i ≠ 0
  dest : ∀ i < j, z (i+1) = z i - p i
  head : ∀ i ≤ j, (R i).coeff 0 = 0 ∧ (R i).coeff 1 = r (z i)
  step : ∀ i < j, Step (d+i) (p i) (z (i+1)) (R i) (R (i+1))

theorem Track.init (h : Track d (j+1) z p R) : Track d j z p R where
  digit := fun i hi => h.digit i (by omega)
  dest := fun i hi => h.dest i (by omega)
  head := fun i hi => h.head i (by omega)
  step := fun i hi => h.step i (by omega)

private theorem cut {f : 𝒫} (h : X^d ∣ f) (hk : k ≤ d) : X^k ∣ f :=
  dvd_trans (pow_dvd_pow X hk) h

/-- Each backward edge costs one coefficient. The two starting degrees
may differ as long as both support the requested precision. -/
theorem iterated (hk : 2 ≤ k) (hd : k+1 ≤ d) (hd' : k+1 ≤ d')
    (h : Track d j z p R) (g : Track d' j z' p' R') (hz : z j = z' j) :
    X^(k+j) ∣ R j - R' j ↔ (∀ i < j, p i = p' i) ∧ X^k ∣ R 0 - R' 0 := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hs : Step (k+j+1) (p j) (z (j+1)) (R j) (R (j+1)) :=
      cut (h.step j (by omega)) (by omega)
    have hs' : Step (k+j+1) (p' j) (z (j+1)) (R' j) (R' (j+1)) := by
      rw [hz]
      exact cut (g.step j (by omega)) (by omega)
    obtain ⟨a,b⟩ := h.head j (by omega)
    obtain ⟨c,e'⟩ := g.head j (by omega)
    have last := single_reverse (by omega : 2 ≤ k+j)
      (h.digit j (by omega)) (h.dest j (by omega)) a b hs
      (g.digit j (by omega)) (hz.trans (g.dest j (by omega))) c e' hs'
    rw [Nat.add_succ,last]
    constructor
    · rintro ⟨hj,hzj,hprev⟩
      obtain ⟨ha,hb⟩ := (ih h.init g.init hzj).mp hprev
      refine ⟨fun i hi => ?_,hb⟩
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
      · exact ha i hlt
      · exact hj
    · rintro ⟨ha,hb⟩
      have hj := ha j (by omega)
      have hzj : z j = z' j := by
        rw [h.dest j (by omega),g.dest j (by omega),hj] at hz
        exact sub_left_inj.mp hz
      exact ⟨hj,hzj,(ih h.init g.init hzj).mpr ⟨fun i hi => ha i (by omega),hb⟩⟩

theorem constants (h : Track d j z p R) (g : Track d' j z' p' R') (hz : z j = z' j)
    (hp : ∀ i < j, p i = p' i) : ∀ i ≤ j, z i = z' i := by
  induction j with
  | zero => simpa using hz
  | succ j ih =>
    intro i hi
    rcases hi.eq_or_lt with rfl | hi
    · exact hz
    rw [h.dest j (by omega),g.dest j (by omega),hp j (by omega)] at hz
    exact ih h.init g.init (sub_left_inj.mp hz) (fun i hi => hp i (by omega)) i (by omega)

/-- Through degree j+1 the surviving ratio records exactly the j letters,
for two tracks with the same destination. -/
theorem suffix (hd : 3 ≤ d) (hd' : 3 ≤ d')
    (h : Track d j z p R) (g : Track d' j z' p' R') (hz : z j = z' j) :
    X^(j+2) ∣ R j - R' j ↔ ∀ i < j, p i = p' i := by
  rw [Nat.add_comm j 2,iterated le_rfl hd hd' h g hz]
  refine ⟨And.left,fun hp => ⟨hp,?_⟩⟩
  obtain ⟨a,b⟩ := h.head 0 (by omega)
  obtain ⟨c,f⟩ := g.head 0 (by omega)
  rw [X_pow_dvd_iff]
  intro i hi
  rw [coeff_sub,sub_eq_zero]
  rcases (show i=0 ∨ i=1 by omega) with rfl | rfl
  · rw [a,c]
  · rw [b,f,constants h g hz hp 0 (by omega)]

section Arrays
variable {U V : 𝒫} {P w : 𝔽} {A B : ℕ → 𝒫}

/-- Entry requires a strictly leading first column and a positive degree. -/
structure Entry (d : ℕ) (U V : 𝒫) : Prop where
  pos : 0 < d
  high : ∀ i > d, U.coeff i = 0
  low : ∀ i ≥ d, V.coeff i = 0
  lead : U.coeff d ≠ 0

structure Stable (d : ℕ) (w : 𝔽) (U V : 𝒫) : Prop extends Entry d U V where
  adj : V.coeff (d-1) = r w * U.coeff d

theorem Entry.next (h : Entry d U V) (hp : P ≠ 0) (w c f : 𝔽) :
    Stable (d+1) w (stepX P (e w) c U V) (stepY P f U V) := by
  have ht : Terminal d 1 0 (U.coeff d) U V := ⟨h.high,h.low,by simp⟩
  obtain ⟨⟨ha,hb,hc⟩,_⟩ := propagate h.pos ht P (e w) c f
  refine ⟨⟨by omega, ha, hb, ?_⟩,?_⟩
  · rw [hc,mul_zero,sub_zero,one_mul,mult]
    exact mul_ne_zero (mul_ne_zero hp
      ((show ∀ a : 𝔽, 1 + e a ≠ 0 by decide) w)) h.lead
  · simpa using adjacent h.pos ht P w c f

theorem quotient_exists (h : U.coeff 0 ≠ 0) (V : 𝒫) (d : ℕ) :
    ∃ Q : 𝒫, X^d ∣ V-Q*U := by
  induction d with
  | zero => exact ⟨0,by simp⟩
  | succ d ih =>
    obtain ⟨Q,G,hG⟩ := ih
    let c := G.coeff 0 / U.coeff 0
    refine ⟨Q+X^d*C c,?_⟩
    rw [show V-(Q+X^d*C c)*U = X^d*(G-C c*U) by
      calc
        _ = V-Q*U-X^d*(C c*U) := by ring
        _ = _ := by rw [hG,mul_sub],pow_succ]
    apply mul_dvd_mul_left
    rw [X_dvd_iff,coeff_sub,coeff_C_mul,sub_eq_zero]
    exact (div_mul_cancel₀ _ h).symm

def ratio (d : ℕ) (U V : 𝒫) : 𝒫 :=
  if h : (reflect d U).coeff 0 ≠ 0 then
    (quotient_exists h (reflect d V) d).choose
  else 0

private theorem rev (d : ℕ) (U : 𝒫) : Rev d U (reflect d U) := by
  intro i hi
  rw [coeff_reflect,revAt_le hi]

theorem Entry.unit (h : Entry d U V) : (reflect d U).coeff 0 ≠ 0 := by
  rw [rev d U 0 (by omega),Nat.sub_zero]
  exact h.lead

theorem Entry.ratio_spec (h : Entry d U V) :
    X^d ∣ reflect d V-ratio d U V*reflect d U := by
  rw [ratio,dif_pos h.unit]
  exact (quotient_exists h.unit (reflect d V) d).choose_spec

/-- The two affine correction constants may depend on each step. -/
structure Run (j : ℕ) (z p : ℕ → 𝔽) (A B : ℕ → 𝒫) : Prop where
  digit : ∀ i < j, p i ≠ 0
  dest : ∀ i < j, z (i+1) = z i - p i
  update : ∀ i < j, ∃ c f : 𝔽,
    A (i+1) = stepX (p i) (e (z (i+1))) c (A i) (B i) ∧
    B (i+1) = stepY (p i) f (A i) (B i)

theorem Run.stable (h : Run j z p A B) (h0 : Stable d (z 0) (A 0) (B 0)) :
    ∀ i ≤ j, Stable (d+i) (z i) (A i) (B i) := by
  intro i hi
  induction i with
  | zero => exact h0
  | succ i ih =>
    obtain ⟨c,f,ha,hb⟩ := h.update i hi
    rw [Nat.add_succ,ha,hb]
    exact (ih (by omega)).toEntry.next (h.digit i hi) _ _ _

def ratios (d : ℕ) (A B : ℕ → 𝒫) (i : ℕ) := ratio (d+i) (A i) (B i)

theorem Run.track (h : Run j z p A B) (h0 : Stable d (z 0) (A 0) (B 0)) (hd : 3 ≤ d) :
    Track d j z p (ratios d A B) := by
  refine ⟨h.digit,h.dest,?_,?_⟩
  · intro i hi
    have hs := h.stable h0 i hi
    apply ratio_head (by omega : 2 ≤ d+i) hs.unit _ _ hs.ratio_spec
    · rw [rev _ _ 0 (by omega),Nat.sub_zero]
      exact hs.low _ le_rfl
    · rw [rev _ _ 1 (by omega),rev _ _ 0 (by omega),Nat.sub_zero]
      exact hs.adj
  · intro i hi
    have hs := h.stable h0 i hi.le
    have hn := (h.stable h0 (i+1) hi).ratio_spec
    obtain ⟨c,f,ha,hb⟩ := h.update i hi
    rw [Nat.add_succ] at hn
    obtain ⟨hx,hy⟩ := windows (p i) (e (z (i+1))) c f
      (hs.high (d+i+1) (by omega)) (hs.low (d+i+1) (by omega))
      (rev _ _) (rev _ _) (rev _ _) (rev _ _)
    rw [← ha] at hx
    rw [← hb] at hy
    unfold ratios
    rw [Nat.add_succ]
    apply of_windows hs.unit hx hy hs.ratio_spec
    rw [mul_comm,← neg_sub]
    exact dvd_neg.mpr (cut hn (by omega))

theorem array_suffix {A' B' : ℕ → 𝒫} (hd : 3 ≤ d) (hd' : 3 ≤ d')
    (h : Run j z p A B) (g : Run j z' p' A' B')
    (ha : Stable d (z 0) (A 0) (B 0)) (hb : Stable d' (z' 0) (A' 0) (B' 0))
    (hz : z j = z' j) :
    X^(j+2) ∣ ratios d A B j - ratios d' A' B' j ↔
      ∀ i < j, p i = p' i :=
  suffix hd hd' (h.track ha hd) (g.track hb hd') hz

end Arrays
end WittCarryAtlas.Binomial.Reverse41
