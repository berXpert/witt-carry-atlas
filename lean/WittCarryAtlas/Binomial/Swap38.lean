import WittCarryAtlas.Binomial.Offset37
import Mathlib.Data.Matrix.Basic
import Mathlib.Tactic.Abel

/-! # Swapping positive words with a common nonidentity baseline -/
noncomputable section
namespace WittCarryAtlas.Binomial.Swap38
open Offset37
local notation "𝔽" => ZMod 3

section Algebra
variable {A R : Type} [CommRing A] [Ring R] [Algebra A R]
variable {x : A} {k t : ℕ} {D E U V W : R}

/-- The coefficient at k may vanish. Higher terms are arbitrary. -/
def At (x : A) (k : ℕ) (D U : R) : Prop := ∃ F : R, U = x^k • (D+x • F)

theorem of_lift (h : Lift x k D U) : At x k D (U-1) := by
  obtain ⟨F,rfl⟩ := h
  exact ⟨F,add_sub_cancel_left _ _⟩

theorem At.add (hu : At x k D U) (hv : At x k E V) : At x k (D+E) (U+V) := by
  obtain ⟨F,rfl⟩ := hu
  obtain ⟨G,rfl⟩ := hv
  exact ⟨F+G, by rw [smul_add x,← smul_add,add_add_add_comm]⟩

theorem At.sub (hu : At x k D U) (hv : At x k E V) : At x k (D-E) (U-V) := by
  obtain ⟨F,rfl⟩ := hu
  obtain ⟨G,rfl⟩ := hv
  exact ⟨F-G, by rw [smul_sub x,← smul_sub]; congr 1; abel⟩

theorem At.mul (hu : At x k D U) (hv : At x t E V) : At x (k+t) (D*E) (U*V) := by
  obtain ⟨F,rfl⟩ := hu
  obtain ⟨G,rfl⟩ := hv
  refine ⟨F*(E+x • G)+D*G,?_⟩
  rw [smul_mul_smul_comm,← pow_add,add_mul,smul_mul_assoc,mul_add D,mul_smul_comm,
    smul_add x,add_comm (x • (F*_)),← add_assoc]

theorem At.lower (hu : At x k D U) (h : t < k) : At x t 0 U := by
  obtain ⟨F,rfl⟩ := hu
  refine ⟨x^(k-(t+1)) • (D+x • F),?_⟩
  rw [zero_add,smul_smul (x^t),← pow_succ,smul_smul,← pow_add,
    Nat.add_sub_of_le (by omega : t+1 ≤ k)]

theorem start (hu : Lift x k 0 U) (hw : Lift x k D W) :
    At x k 0 (U-1) ∧ At x k D (W-U) := by
  have h := (of_lift hw).sub (of_lift hu)
  rw [sub_zero,sub_sub_sub_cancel_right] at h
  exact ⟨of_lift hu,h⟩

theorem later (hv : At x 0 0 (V-1)) (hw : At x k D (W-U)) :
    At x k D (V*W-V*U) := by
  have aux := hv.mul hw
  rw [Nat.zero_add] at aux
  have h := aux.add hw
  rw [zero_mul,zero_add,
    show (V-1)*(W-U)+(W-U) = V*W-V*U by noncomm_ring] at h
  exact h

theorem product (hu : At x t D (U-1)) (hv : At x t E (V-1)) (ht : 0 < t) :
    At x t (D+E) (U*V-1) := by
  have h := (hu.add hv).add ((hu.mul hv).lower (by omega : t < t+t))
  rw [add_zero,show U-1+(V-1)+(U-1)*(V-1) = U*V-1 by noncomm_ring] at h
  exact h

/-- U is the baseline, W the alternative, V the inserted word.
The output hypotheses are ready for any strictly smaller insertion. -/
theorem swap (ht : 0 < t) (hk : t < k) (hu : At x t 0 (U-1))
    (hw : At x k D (W-U)) (hv : Lift x t E V) :
    At x (k+t) (D*E-E*D) (W*V*U-U*V*W) ∧
      At x t E (U*V*W-1) ∧ At x t E (W*V*U-1) := by
  have vu := product (of_lift hv) hu ht
  have uv := product hu (of_lift hv) ht
  rw [add_zero] at vu
  rw [zero_add] at uv
  have w := (hw.lower hk).add hu
  rw [zero_add,sub_add_sub_cancel] at w
  have aux := uv.mul hw
  rw [Nat.add_comm t k] at aux
  have h := (hw.mul vu).sub aux
  rw [show (W-U)*(V*U-1)-(U*V-1)*(W-U) = W*V*U-U*V*W by
    noncomm_ring] at h
  refine ⟨h,?_,?_⟩
  · simpa using product uv w ht
  · simpa [mul_assoc] using product w vu ht

theorem copies (hk : 0 < k) (hu : At x 0 0 (U-1)) (hw : At x k D (W-U)) :
    At x k D (W*U-U*U) ∧ At x k (D+D) (W*W-U*U) := by
  have w := (hw.lower hk).add hu
  rw [zero_add,sub_add_sub_cancel] at w
  have h := (hw.mul hu).add hw
  rw [Nat.add_zero,mul_zero,zero_add,
    show (W-U)*(U-1)+(W-U) = W*U-U*U by noncomm_ring] at h
  have aux := w.mul hw
  rw [Nat.zero_add] at aux
  have g := aux.add hw
  rw [zero_mul,zero_add,
    show (W-1)*(W-U)+(W-U) = W*W-W*U by noncomm_ring] at g
  exact ⟨h,by simpa only [sub_add_sub_cancel] using g.add h⟩
end Algebra

section Slots
open Matrix Polynomial
abbrev M := Matrix (Fin 2) (Fin 2) (Polynomial 𝔽)
def constant : Mat →+* M := C.mapMatrix
abbrev Column := Fin 2 → Polynomial 𝔽
variable {U W : M} {D : Mat} {k : ℕ}

theorem slot (h : At (X : Polynomial 𝔽) k (constant D) (W-U)) (v : Column) (l : 𝔽)
    (h0 : (v 0).coeff 0 = l) (h1 : (v 1).coeff 0 = 0) (r : Fin 2) (j : ℕ) (hj : j ≤ k) :
    ((W *ᵥ v) r).coeff j - ((U *ᵥ v) r).coeff j =
      if j = k then D r 0 * l else 0 := by
  obtain ⟨F,hF⟩ := h
  rw [← coeff_sub,← Pi.sub_apply,← sub_mulVec,hF,smul_mulVec,Pi.smul_apply,
    smul_eq_mul,coeff_X_pow_mul']
  rcases hj.eq_or_lt with rfl | he
  · rw [if_pos le_rfl,if_pos rfl,Nat.sub_self,add_mulVec,smul_mulVec,
      Pi.add_apply,Pi.smul_apply,smul_eq_mul,coeff_add,coeff_X_mul_zero,add_zero]
    rw [mulVec,dotProduct,Fin.sum_univ_two]
    change (C (D r 0) * v 0 + C (D r 1) * v 1).coeff 0 = _
    rw [coeff_add,coeff_C_mul,coeff_C_mul,h0,h1,mul_zero,add_zero]
  · rw [if_neg (not_le.mpr he),if_neg he.ne]

theorem coordinate (hk : 0 < k) (hu : At (X : Polynomial 𝔽) 0 0 (U-1)) (hw : At (X : Polynomial 𝔽) k (constant D) (W-U))
    (v : Column) (l : 𝔽) (h0 : (v 0).coeff 0 = l) (h1 : (v 1).coeff 0 = 0)
    (r : Fin 2) (j : ℕ) (hj : j ≤ k) :
    (((W*U) *ᵥ v) r).coeff j - (((U*U) *ᵥ v) r).coeff j =
        (if j=k then D r 0*l else 0) ∧
    (((W*W) *ᵥ v) r).coeff j - (((U*U) *ᵥ v) r).coeff j =
        (if j=k then -(D r 0*l) else 0) := by
  obtain ⟨a,b⟩ := copies hk hu hw
  rw [← map_add] at b
  refine ⟨slot a v l h0 h1 r j hj,?_⟩
  rw [slot b v l h0 h1 r j hj,Matrix.add_apply,
    (show ∀ c : 𝔽, c+c = -c by decide) _,neg_mul]

theorem axes (l : 𝔽) : H 0 0*l = l ∧ H 1 0*l = 0 ∧ K 0 0*l = 0 ∧ K 1 0*l = l := by
  simp [H,K]

theorem toggle :
    constant H * constant S - constant S * constant H = constant K ∧
    constant K * constant S - constant S * constant K = constant H :=
  ⟨(directions_map constant).2.1,(directions_map constant).1⟩
end Slots

section Words
open Polynomial
local notation "x₀" => (X : Polynomial 𝔽)

/-- A certificate consists of a positive returning word and its matrix.
The intended predicate includes preservation of the arithmetic trits. -/
structure Model (α : Type) where
  good : List α → M → Prop
  append : ∀ {u v U V}, good u U → good v V → good (u++v) (V*U)

variable {α : Type} (L : Model α) {u v w : List α} {U V W D E : M} {t k : ℕ}

theorem insert_word (hu : L.good u U) (hv : L.good v V) (hw : L.good w W)
    (he : u.length = w.length)
    (ht : 0 < t) (hk : t < k) (hb : At x₀ t 0 (U-1))
    (hd : At x₀ k D (W-U)) (hs : Lift x₀ t E V) :
    L.good (w++v++u) (U*V*W) ∧ L.good (u++v++w) (W*V*U) ∧
      (w++v++u).length = 2*u.length + v.length ∧
      (u++v++w).length = 2*u.length + v.length ∧
      At x₀ (k+t) (D*E-E*D) (W*V*U-U*V*W) ∧
      At x₀ t E (U*V*W-1) ∧ At x₀ t E (W*V*U-1) := by
  refine ⟨?_,?_,?_,?_,swap ht hk hb hd hs⟩
  · rw [mul_assoc]
    exact L.append (L.append hw hv) hu
  · rw [mul_assoc]
    exact L.append (L.append hu hv) hw
  · simp only [List.length_append]; omega
  · simp only [List.length_append]; omega

theorem copies_word (hu : L.good u U) (hw : L.good w W) (he : u.length = w.length) :
    L.good (u++u) (U*U) ∧ L.good (u++w) (W*U) ∧ L.good (w++w) (W*W) ∧
      (u++u).length = 2*u.length ∧ (u++w).length = 2*u.length ∧
      (w++w).length = 2*u.length := by
  refine ⟨L.append hu hu,L.append hu hw,L.append hw hw,?_⟩
  simp only [List.length_append]
  omega
end Words
end WittCarryAtlas.Binomial.Swap38
