import WittCarryAtlas.Binomial.Reverse42
import Mathlib.Data.Fintype.Pi

/-! # A low-slot permutation attached to a signed ratio reading -/
noncomputable section
namespace WittCarryAtlas.Binomial.Reverse45
open Reverse40 Reverse41 Reverse42 Polynomial
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial 𝔽

/-- Index i reads slot i+1 of the two normalized sparse arrays. -/
abbrev Low (m : ℕ) := Fin m → 𝔽 × 𝔽
variable {m j d d' : ℕ}

def shift (p w : 𝔽) (u : Low m) (i : Fin m) : 𝔽 :=
  if h : i.val = 0 then p - e w*w
  else
    let b := u ⟨i.val-1,by omega⟩
    mult p (e w)*b.1 + e w*b.2

def advance (p w : 𝔽) (u : Low m) : Low m := fun i =>
  ((u i).1 + shift p w u i, (u i).2 + p*(u i).1)

theorem advance_injective (p w : 𝔽) : Function.Injective (advance (m := m) p w) := by
  intro u v h
  have aux (n : ℕ) : ∀ i : Fin m, i.val < n → u i = v i := by
    induction n with
    | zero => intros; omega
    | succ n ih =>
      intro i hi
      have hs : shift p w u i = shift p w v i := by
        unfold shift
        split
        · rfl
        · rw [ih ⟨i.val-1,by omega⟩ (by simp; omega)]
      have ht := congrFun h i
      simp only [advance,Prod.mk.injEq,hs,add_left_inj] at ht
      refine Prod.ext ht.1 ?_
      have he := ht.2
      rw [ht.1] at he
      exact add_right_cancel he
  exact funext fun i => aux m i i.isLt

def perm (m : ℕ) (p w : 𝔽) : Equiv.Perm (Low m) :=
  Equiv.ofBijective (advance p w) (advance_injective p w).bijective_of_finite

theorem affine (p w : 𝔽) (u v y : Low m) :
    perm m p w (u+v-y) = perm m p w u + perm m p w v - perm m p w y := by
  change advance p w (u+v-y) = advance p w u + advance p w v - advance p w y
  funext i
  apply Prod.ext <;> simp only [advance,shift,Pi.add_apply,Pi.sub_apply,Prod.fst_add,
    Prod.snd_add,Prod.fst_sub,Prod.snd_sub] <;> (try split) <;> ring

def action (m : ℕ) (s : ℕ → Signed) : ℕ → Equiv.Perm (Low m)
  | 0 => Equiv.refl _
  | n+1 => (action m s n).trans (perm m (label (s n) (s (n+1))) (s (n+1)).z)

theorem action_affine (s : ℕ → Signed) (u v y : Low m) (j : ℕ) :
    action m s j (u+v-y) = action m s j u + action m s j v - action m s j y := by
  induction j with
  | zero => rfl
  | succ j ih => simp only [action,Equiv.trans_apply,ih,affine]

def low (m : ℕ) (A B : 𝒫) : Low m := fun i =>
  (A.coeff (i.val+1),B.coeff (i.val+1))

theorem step_low (m : ℕ) (p z w : 𝔽) (hw : w=z-p) (A B : 𝒫)
    (ha : A.coeff 0 = 1) (hb : B.coeff 0 = z) :
    low m (stepX p (e w) (e w*z) A B) (stepY p p A B) =
      perm m p w (low m A B) := by
  change _ = advance p w (low m A B)
  funext i
  apply Prod.ext
  · simp only [low,stepX,advance,coeff_add,coeff_X_mul,coeff_C_mul]
    congr 1
    unfold shift
    split
    next h =>
      rw [h,ha,hb,coeff_C_zero]
      subst w
      exact (show ∀ a b : 𝔽,
        mult a (e (b-a))*1 + e (b-a)*b + e (b-a)*b = a-e (b-a)*(b-a) by decide) p z
    next h =>
      simp only [low,coeff_C_of_ne_zero h,add_zero,Nat.sub_add_cancel (by omega : 1 ≤ i.val)]
  · simp [advance,low,stepY]

def z (s : ℕ → Signed) (i : ℕ) := (s i).z
def digit (s : ℕ → Signed) (i : ℕ) := label (s i) (s (i+1))

/-- Polynomials at the cut are normalized with A_0=1, B_0=z.
The affine terms in the update are fixed here, refining Reverse42.Update. -/
structure Path (d j : ℕ) (s : ℕ → Signed) (A B : ℕ → 𝒫) : Prop where
  degree : 3 ≤ d
  stable : Stable d (z s 0) (A 0) (B 0)
  first : (A 0).coeff 0 = 1
  second : (B 0).coeff 0 = z s 0
  edges : ∀ i < j, Edge (s i) (s (i+1))
  arrays : ∀ i < j,
    A (i+1) = stepX (digit s i) (e (z s (i+1))) (e (z s (i+1))*z s i) (A i) (B i) ∧
    B (i+1) = stepY (digit s i) (digit s i) (A i) (B i)

variable {s t : ℕ → Signed} {A B U V : ℕ → 𝒫}

theorem Path.track (h : Path d j s A B) : Track d j (z s) (digit s) (ratios d A B) := by
  apply Run.track _ h.stable h.degree
  exact ⟨fun i hi => (h.edges i hi).unit,fun i _ => dest _ _,
    fun i hi => ⟨_,_,h.arrays i hi⟩⟩

theorem Path.constants (h : Path d j s A B) (i : ℕ) (hi : i ≤ j) :
    (A i).coeff 0 = 1 ∧ (B i).coeff 0 = z s i := by
  induction i with
  | zero => exact ⟨h.first,h.second⟩
  | succ i ih =>
    obtain ⟨ha,hb⟩ := ih (by omega)
    obtain ⟨hx,hy⟩ := h.arrays i hi
    rw [hx,hy]
    simp only [stepX,stepY,coeff_add,coeff_X_mul_zero,add_zero,coeff_C_mul,
      coeff_C_zero,ha,hb,mul_one,true_and]
    rw [show z s (i+1) = z s i - digit s i from dest _ _]
    exact (show ∀ a b : 𝔽, a+b+b=a-b by decide) _ _

theorem Path.endpoints (h : Path d j s A B) (m : ℕ) :
    low m (A j) (B j) = action m s j (low m (A 0) (B 0)) := by
  suffices ∀ i ≤ j, low m (A i) (B i) = action m s i (low m (A 0) (B 0)) from this j le_rfl
  intro i hi
  induction i with
  | zero => rfl
  | succ i ih =>
    obtain ⟨ha,hb⟩ := h.constants i (by omega)
    obtain ⟨hx,hy⟩ := h.arrays i hi
    rw [hx,hy]
    exact (step_low m (digit s i) (z s i) (z s (i+1)) (dest (s i) (s (i+1))) _ _ ha hb).trans
      (congrArg (perm m (digit s i) (z s (i+1))) (ih (by omega)))

theorem action_congr (m : ℕ) (h : ∀ i ≤ j, z s i = z t i) :
    action m s j = action m t j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    unfold z at h
    rw [action,action,ih (fun i hi => h i (by omega)),label,label,h j (by omega),h (j+1) le_rfl]

theorem same_action (h : Path d j s A B) (g : Path d' j t U V)
    (hz : z s j = z t j) (hr : X^(j+2) ∣ ratios d A B j - ratios d' U V j) (m : ℕ) :
    action m s j = action m t j := by
  have hp := (suffix h.degree g.degree h.track g.track hz).mp hr
  exact action_congr m (Reverse41.constants h.track g.track hz hp)

theorem endpoint_iff (h : Path d j s A B) (g : Path d' j t U V)
    (hz : z s j = z t j) (hr : X^(j+2) ∣ ratios d A B j - ratios d' U V j) (m : ℕ) :
    low m (A j) (B j) = low m (U j) (V j) ↔ low m (A 0) (B 0) = low m (U 0) (V 0) := by
  rw [h.endpoints,g.endpoints,same_action h g hz hr m,Equiv.apply_eq_iff_eq]

end WittCarryAtlas.Binomial.Reverse45
