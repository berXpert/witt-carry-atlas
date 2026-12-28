import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Field.ZMod

namespace Step6
local notation "K" => ZMod 3
variable {G : Type} [Group G] {n : ℕ}


structure Filter (G : Type) [Group G] where
  c : ℕ → G → K
  one : ∀ k, c k 1 = 0
  add : ∀ k g h, (∀ i < k, c i g = 0) → (∀ i < k, c i h = 0) →
    c k (g*h) = c k g + c k h

variable (F : Filter G)
def Deep (d : ℕ) (g : G) := ∀ i < d, F.c i g = 0

def Lead (d : ℕ) (g : G) := Deep F d g ∧ F.c d g ≠ 0

def ordered : {n : ℕ} → (Fin n → G) → (Fin n → K) → G
  | 0, _, _ => 1
  | _+1, g, a => g 0 ^ (a 0).val * ordered (fun i => g i.succ) (fun i => a i.succ)

variable {F} {d e : ℕ} {g h : G}

theorem down (hg : Deep F d g) (he : e ≤ d) : Deep F e g :=
  fun i hi => hg i (lt_of_lt_of_le hi he)

theorem prod (hg : Deep F d g) (hh : Deep F d h) : Deep F d (g*h) := by
  intro i hi
  rw [F.add i g h (down hg hi.le) (down hh hi.le), hg i hi, hh i hi, add_zero]

theorem power (hg : Deep F d g) (r : ℕ) : Deep F d (g^r) := by
  induction r with
  | zero => rw [pow_zero]; exact fun i _ => F.one i
  | succ r ih => rw [pow_succ]; exact prod ih hg

theorem scalar (hg : Deep F d g) (r : ℕ) :
    F.c d (g^r) = r * F.c d g := by
  induction r with
  | zero => simp [F.one]
  | succ r ih => rw [pow_succ, F.add _ _ _ (power hg r) hg, ih, Nat.cast_succ, add_mul, one_mul]

theorem orderedDeep (g : Fin n → G) (a : Fin n → K) (hg : ∀ i, Deep F d (g i)) :
    Deep F d (ordered g a) := by
  induction n with
  | zero => exact fun i _ => F.one i
  | succ n ih =>
    rw [ordered]
    exact prod (power (hg 0) _) (ih _ _ (fun i => hg i.succ))

theorem recover (D : Fin (n+1) → ℕ) (g : Fin (n+1) → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) (a : Fin (n+1) → K) :
    F.c (D 0) (ordered g a) = a 0 * F.c (D 0) (g 0) := by
  have ht : Deep F (D 0 + 1) (ordered (fun i : Fin n => g i.succ) (fun i => a i.succ)) :=
    orderedDeep _ _ (fun i => down (hg i.succ).1 (hd (Fin.succ_pos i)))
  rw [ordered, F.add _ _ _ (power (hg 0).1 _) (down ht (Nat.le_succ _)),
    scalar (hg 0).1, ZMod.natCast_zmod_val, ht _ (Nat.lt_succ_self _), add_zero]

theorem injective (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) : Function.Injective (ordered g) := by
  induction n with
  | zero => intro a b _; funext i; exact Fin.elim0 i
  | succ n ih =>
    intro a b e
    have hh := congrArg (F.c (D 0)) e
    rw [recover D g hd hg, recover D g hd hg] at hh
    have h0 := mul_right_cancel₀ (hg 0).2 hh
    rw [ordered, ordered, h0] at e
    have ht := ih (fun i => D i.succ) (fun i => g i.succ)
      (fun _ _ h => hd (Fin.succ_lt_succ_iff.mpr h)) (fun i => hg i.succ)
      (a₁ := fun i => a i.succ) (a₂ := fun i => b i.succ) (mul_left_cancel e)
    funext i
    cases i using Fin.cases with
    | zero => exact h0
    | succ j => exact congrFun ht j

theorem normal [Fintype G] (card : Fintype.card G = 3^n)
    (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) : Function.Bijective (ordered g) := by
  rw [Fintype.bijective_iff_injective_and_card]
  exact ⟨injective D g hd hg, by rw [Fintype.card_fun, ZMod.card, Fintype.card_fin, card]⟩

structure Motion (G : Type) [Group G] where
  δ : G → K
  add : ∀ g h, δ (g*h) = δ g + δ h

variable (M : Motion G)

theorem step (g : G) (r : ℕ) : M.δ (g^r) = r * M.δ g := by
  induction r with
  | zero =>
    have h := M.add 1 1
    rw [one_mul] at h
    simpa using (add_left_cancel ((add_zero (M.δ 1)).trans h)).symm
  | succ r ih => rw [pow_succ, M.add, ih, Nat.cast_succ, add_mul, one_mul]

theorem value (g : Fin n → G) (a : Fin n → K) :
    M.δ (ordered g a) = ∑ i, a i * M.δ (g i) := by
  induction n with
  | zero =>
    have h := step M 1 0
    simpa [ordered] using h
  | succ n ih =>
    rw [ordered, M.add, step, ZMod.natCast_zmod_val, ih, Fin.sum_univ_succ]

def correct (g : Fin n → G) (p i : Fin n) : G :=
  if i = p then g p else g p ^ (-M.δ (g i) * M.δ (g p)).val * g i

theorem correctValue (g : Fin n → G) (p : Fin n) (hp : M.δ (g p) ≠ 0)
    (i : Fin n) (hi : i ≠ p) : M.δ (correct M g p i) = 0 := by
  rw [correct, if_neg hi, M.add, step, ZMod.natCast_zmod_val]
  exact (show ∀ x y : K, y ≠ 0 → -x*y*y+x = 0 by decide) _ _ hp

theorem leading (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) (p : Fin n)
    (last : ∀ i, p < i → M.δ (g i) = 0) (i : Fin n) :
    Lead F (D i) (correct M g p i) := by
  rcases lt_trichotomy i p with hi|hi|hi
  · rw [correct, if_neg hi.ne]
    have hp := (hg p).1
    have e := hd hi
    have h := power hp (-M.δ (g i) * M.δ (g p)).val
    refine ⟨prod (down h e.le) (hg i).1, ?_⟩
    rw [F.add _ _ _ (down h e.le) (hg i).1, h _ e, zero_add]
    exact (hg i).2
  · subst i
    simpa [correct] using hg p
  · rw [correct, if_neg hi.ne', last i hi]
    simp
    exact hg i

theorem pivotValue (g : Fin n → G) (p : Fin n) (hp : M.δ (g p) ≠ 0)
    (a : Fin n → K) : M.δ (ordered (correct M g p) a) = a p * M.δ (g p) := by
  rw [value, Finset.sum_eq_single p]
  · simp [correct]
  · intro i _ hi; rw [correctValue M g p hp i hi, mul_zero]
  · simp

theorem kernel [Fintype G] (card : Fintype.card G = 3^n)
    (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) (p : Fin n) (hp : M.δ (g p) ≠ 0)
    (last : ∀ i, p < i → M.δ (g i) = 0) (x : G) :
    M.δ x = 0 ↔ ∃! a : Fin n → K, a p = 0 ∧ ordered (correct M g p) a = x := by
  have bij := normal card D _ hd (leading M D g hd hg p last)
  constructor
  · intro hx
    obtain ⟨a,ha⟩ := bij.2 x
    have hz := pivotValue M g p hp a
    rw [ha,hx] at hz
    exact ⟨a,⟨(mul_eq_zero.mp hz.symm).resolve_right hp,ha⟩,
      fun _ hb => bij.1 (hb.2.trans ha.symm)⟩
  · rintro ⟨a,⟨ha,rfl⟩,_⟩
    rw [pivotValue M g p hp, ha, zero_mul]

theorem forced [Fintype G] (card : Fintype.card G = 3^n)
    (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead F (D i) (g i)) (still : ∀ i, M.δ (g i) = 0) (x : G) :
    M.δ x = 0 := by
  obtain ⟨a,rfl⟩ := (normal card D g hd hg).2 x
  simp [value, still]

theorem reach (p : G) (hp : M.δ p ≠ 0) (x y : K) :
    x + M.δ (p ^ ((y-x) * M.δ p).val) = y := by
  rw [step, ZMod.natCast_zmod_val]
  exact (show ∀ x y z : K, z ≠ 0 → x + (y-x)*z*z = y by decide) _ _ _ hp

abbrev Jet (m : ℕ) := Fin m → K

structure Triangular (G : Type) [Group G] (m : ℕ) where
  act : G → Jet m → Jet m
  mul : ∀ g h v, act (g*h) v = act g (act h v)
  lower : ∀ g (k : Fin m) v w, (∀ i < k, v i = w i) →
    act g v k - v k = act g w k - w k

variable {m : ℕ} (A : Triangular G m) (k : Fin m) (v : Jet m)

def Agrees (x y : Jet m) := ∀ i < k, x i = y i
def Stays := ∀ g : G, Agrees k (A.act g v) v

def displacement (hs : Stays A k v) : Motion G where
  δ g := A.act g v k - v k
  add g h := by
    rw [A.mul, ← sub_add_sub_cancel (A.act g (A.act h v) k) (A.act h v k) (v k),
      A.lower g k _ _ (hs h)]

theorem shift (hs : Stays A k v) (w : Jet m) (hw : Agrees k w v) (g : G) :
    A.act g w k = w k + (displacement A k v hs).δ g := by
  change A.act g w k = w k + (A.act g v k - v k)
  rw [← A.lower g k w v hw, add_comm, sub_add_cancel]

theorem extension (hs : Stays A k v) (w : Jet m) (hw : Agrees k w v) (g : G) :
    (∀ i ≤ k, A.act g w i = w i) ↔ (displacement A k v hs).δ g = 0 := by
  constructor
  · intro h
    have e := h k le_rfl
    rw [shift A k v hs w hw] at e
    exact add_left_cancel (e.trans (add_zero _).symm)
  · intro hz i hi
    rcases hi.eq_or_lt with rfl | hi
    · rw [shift A _ v hs w hw, hz, add_zero]
    · have e := A.lower g i w v (fun j hj => hw j (lt_trans hj hi))
      rw [hs g i hi, sub_self] at e
      exact sub_eq_zero.mp e

theorem attain (hs : Stays A k v) (p : G)
    (hp : (displacement A k v hs).δ p ≠ 0) (y : K) :
    ∃ g : G, Agrees k (A.act g v) v ∧ A.act g v k = y := by
  let D := displacement A k v hs
  let g := p ^ ((y-v k) * D.δ p).val
  refine ⟨g,hs g,?_⟩
  rw [shift A k v hs v (fun _ _ => rfl)]
  exact reach D p hp _ _

theorem continuation (hs : Stays A k v) (x y : G) :
    A.act x v k = A.act y v k ↔
      (displacement A k v hs).δ (x * y⁻¹) = 0 := by
  let D := displacement A k v hs
  have he : D.δ (x*y⁻¹) + D.δ y = D.δ x := by rw [← D.add, inv_mul_cancel_right]
  rw [shift A k v hs v (fun _ _ => rfl), shift A k v hs v (fun _ _ => rfl),
    add_right_inj]
  change D.δ x = D.δ y ↔ D.δ (x*y⁻¹) = 0
  rw [← he, add_eq_right]


theorem indexThree [Fintype G] (p : G) (hp : M.δ p ≠ 0) :
    Fintype.card G = 3 * Fintype.card {g : G // M.δ g = 0} := by
  let s := fun a : K => p ^ (a * M.δ p).val
  have hs (a : K) : M.δ (s a) = a := by simpa [s] using reach M p hp 0 a
  let T := {g : G // M.δ g = 0}
  let f := fun x : K × T => s x.1 * x.2.val
  have hf (x : K × T) : M.δ (f x) = x.1 := by
    unfold f
    rw [M.add, hs, x.2.property, add_zero]
  have bij : Function.Bijective f := by
    constructor
    · intro x y h
      have he := congrArg M.δ h
      rw [hf, hf] at he
      apply Prod.ext he
      apply Subtype.ext
      unfold f at h
      rw [he] at h
      exact mul_left_cancel h
    · intro g
      let x := (s (M.δ g))⁻¹ * g
      have hx : s (M.δ g) * x = g := mul_inv_cancel_left _ _
      have he := congrArg M.δ hx
      rw [M.add, hs] at he
      exact ⟨⟨M.δ g, ⟨x, add_left_cancel (he.trans (add_zero _).symm)⟩⟩, hx⟩
  have hc := (Fintype.bijective_iff_injective_and_card _).mp bij
  simpa [Fintype.card_prod,ZMod.card,T] using hc.2.symm

/-- The strict lower part of a unit triangular matrix supplies the prefix law. -/
def matrix (B : G → Fin m → Fin m → K) (g : G) (w : Jet m) : Jet m :=
  fun i => w i + ∑ j : Fin m, if j < i then B g i j * w j else 0

omit [Group G] in
theorem matrixLower (B : G → Fin m → Fin m → K) (g : G) (w : Jet m)
    (hw : Agrees k v w) :
    matrix B g v k - v k = matrix B g w k - w k := by
  unfold matrix
  rw [add_sub_cancel_left, add_sub_cancel_left]
  apply Finset.sum_congr rfl
  intro j _
  split
  · rename_i hj
    rw [hw j hj]
  · rfl

end Step6
#print axioms Step6.matrixLower
#print axioms Step6.displacement
#print axioms Step6.normal
#print axioms Step6.forced
#print axioms Step6.attain
#print axioms Step6.leading
#print axioms Step6.kernel
#print axioms Step6.extension
#print axioms Step6.continuation
#print axioms Step6.indexThree
