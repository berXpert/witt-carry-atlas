import WittCarryAtlas.Binomial.Cohom20
import Mathlib.Tactic.Ring
import Dual2
noncomputable section
namespace Dual3
open Polynomial WittCarryAtlas.Binomial.Cohom20 Dual2
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {n : ℕ}

def jet (n : ℕ) (p : 𝒫) : Jet n := fun i => p.coeff i.val
def poly (v : Jet n) : 𝒫 := ∑ i : Fin n, C (R:=𝔽) (v i) * X ^ i.val

theorem sectionJet (v : Jet n) : jet n (poly v) = v := by
  funext i
  unfold jet poly
  rw [finsetSum_coeff, Finset.sum_eq_single i]
  · simp
  · intro j _ h
    rw [coeff_C_mul_X_pow, if_neg (fun e => h (Fin.ext e.symm))]
  · simp

def project (v : Jet n) := cls n (poly v)

theorem eqClass (p q : 𝒫) : cls n p = cls n q ↔
    ∀ i : Fin n, ¬3 ∣ i.val → jet n p i = jet n q i := by
  rw [show cls n p = cls n q ↔ p-q ∈ cubes n from Submodule.Quotient.eq _]
  change (∀ i < n, ¬3 ∣ i → (p-q).coeff i = 0) ↔ _
  simp only [coeff_sub, sub_eq_zero]
  exact ⟨fun h i => h _ i.isLt, fun h i hi => h ⟨i,hi⟩⟩

theorem projectJet (p : 𝒫) : project (jet n p) = cls n p := by
  apply (eqClass _ _).mpr
  rw [sectionJet]
  exact fun _ _ => rfl

theorem projectAdd (v w : Jet n) :
    project (fun i => v i + w i) = project v + project w := by
  unfold project
  rw [← map_add]
  apply (eqClass _ _).mpr
  rw [sectionJet]
  intro i _
  exact (congrArg₂ (· + ·) (congrFun (sectionJet v) i).symm
    (congrFun (sectionJet w) i).symm).trans (coeff_add (poly v) (poly w) i.val).symm

theorem projectKer (v : Jet n) : project v = 0 ↔ ∃ u, v = cube (n:=n) u := by
  unfold project
  rw [← map_zero (cls n), eqClass, sectionJet]
  constructor
  · intro h
    refine ⟨fun i => v (liftIndex i), ?_⟩
    funext j
    unfold cube
    split
    · apply congrArg v
      apply Fin.ext
      simp only [liftIndex]
      omega
    · simpa [jet] using h j (by omega)
  · rintro ⟨u,rfl⟩ i hi
    simp [cube, jet, show i.val % 3 ≠ 0 by omega]

theorem representation (L : H n →ₗ[𝔽] 𝔽) :
    ∃! b : Jet n, (∀ i, cartier b i = 0) ∧
      ∀ p, L (cls n p) = pair (jet n p) b := by
  let b : Jet n := fun i => L (project (basis i))
  have ha : Additive (fun v : Jet n => L (project v)) := by
    intro v w
    dsimp only
    rw [projectAdd, map_add]
    rfl
  have r (v : Jet n) : L (project v) = pair v b := rep _ ha v
  refine ⟨b, ⟨(annihilator b).mp ?_, ?_⟩, ?_⟩
  · intro u
    rw [← r, (projectKer _).mpr ⟨u,rfl⟩, map_zero]
    rfl
  · intro p
    rw [← r, projectJet]
  · intro a h
    apply Dual2.unique
    intro v
    have e := h.2 (poly v)
    rw [sectionJet] at e
    exact e.symm.trans (r v)

theorem descent (b : Jet n) : (∀ i, cartier b i = 0) ↔
    ∀ p q, cls n p = cls n q → pair (jet n p) b = pair (jet n q) b := by
  rw [← annihilator]
  constructor
  · intro h p q he
    have hz : project (jet n (p-q)) = 0 := by
      rw [projectJet, map_sub, he, sub_self]
    obtain ⟨u,hu⟩ := (projectKer _).mp hz
    have e : jet n p = fun i => jet n (p-q) i + jet n q i := by
      funext i
      exact (by rw [coeff_sub, sub_add_cancel] : p.coeff i.val =
        (p-q).coeff i.val + q.coeff i.val)
    rw [e, hu]
    exact (additive b (cube u) (jet n q)).trans (by dsimp only; rw [h]; exact (laws.1 _).2.2.1)
  · intro h u
    have e := h (poly (cube (n:=n) u)) 0 (by
      rw [map_zero]; exact (projectKer _).mpr ⟨u,rfl⟩)
    rw [sectionJet, show jet n 0 = (fun _ => 0) by funext i; simp [jet], zeroPair] at e
    exact e

def top (hn : ¬3 ∣ n) : H (n+1) →ₗ[𝔽] 𝔽 :=
  (cubes (n+1)).liftQ (Polynomial.lcoeff 𝔽 n) (by
    intro p hp
    exact hp n (Nat.lt_succ_self n) hn)

theorem topCls (hn : ¬3 ∣ n) (p : 𝒫) : top hn (cls (n+1) p) = p.coeff n := rfl

theorem expansion (j : ℕ) (z : 𝒫) :
    ∃ Q : 𝒫, (1+z)^j = 1 + C (j : 𝔽) * z + z^2 * Q := by
  induction j with
  | zero => exact ⟨0, by simp⟩
  | succ j ih =>
    obtain ⟨Q,h⟩ := ih
    refine ⟨C (j : 𝔽) + Q*(1+z), ?_⟩
    rw [pow_succ, h, Nat.cast_succ, map_add, map_one]
    ring

theorem shear {j : ℕ} (hj : j < n) :
    cls (n+1) ((X * (1+X^(n-j)))^j) =
      cls (n+1) (X^j + C (j : 𝔽) * X^n) := by
  obtain ⟨Q,h⟩ := expansion j (X^(n-j))
  rw [mul_pow, h]
  have e : X^j * (1 + C (j : 𝔽) * X^(n-j) + (X^(n-j))^2 * Q) =
      X^j + C (j : 𝔽) * X^n + X^(j+(n-j)*2)*Q := by
    rw [pow_add, pow_mul, show (X : 𝒫)^n = X^j * X^(n-j) by rw [← pow_add, Nat.add_sub_of_le hj.le]]
    ring
  rw [e, eqClass]
  intro i _
  unfold jet
  rw [coeff_add, coeff_X_pow_mul', if_neg (by omega), add_zero]

def Fixed (d : ℕ) (L : H (n+1) →ₗ[𝔽] 𝔽) : Prop :=
  ∀ j, d ≤ j → j ≤ n → ¬3 ∣ j → ∀ f : 𝒫,
    L (cls (n+1) ((X * (1+X*f))^j)) = L (cls (n+1) (X^j))

theorem obstruction {d : ℕ} (L : H (n+1) →ₗ[𝔽] 𝔽)
    (fixed : Fixed d L) (unit : L (cls (n+1) (X^n)) = 1) :
    ∀ j, d ≤ j → j < n → 3 ∣ j := by
  intro j hd hj
  by_contra h
  have eq := fixed j hd hj.le h (X^(n-j-1))
  rw [show (X : 𝒫)*X^(n-j-1) = X^(n-j) by
        rw [← pow_succ', show n-j-1+1 = n-j by omega],
      shear hj, map_add, map_add, ← smul_eq_C_mul, map_smul, map_smul, unit,
      smul_eq_mul, mul_one] at eq
  exact h ((ZMod.natCast_eq_zero_iff _ _).mp (add_left_cancel (eq.trans (add_zero _).symm)))

def Character (d : ℕ) (L : H (n+1) →ₗ[𝔽] 𝔽) : Prop :=
  ∀ j, d ≤ j → j ≤ n → ¬3 ∣ j → ∀ (a : 𝔽), a ≠ 0 → ∀ f : 𝒫,
    L (cls (n+1) ((X * (C a+X*f))^j)) = a^n * L (cls (n+1) (X^j))

theorem characterFixed {d : ℕ} (L : H (n+1) →ₗ[𝔽] 𝔽) (hc : Character d L) :
    Fixed d L := by
  intro j hd hj hu f
  simpa using hc j hd hj hu 1 one_ne_zero f

theorem extension (d : ℕ) (hn : ¬3 ∣ n) :
    (∃ L : H (n+1) →ₗ[𝔽] 𝔽, Character d L ∧ L (cls (n+1) (X^n)) = 1) ↔
    (∀ j, d ≤ j → j < n → 3 ∣ j) := by
  constructor
  · rintro ⟨L,h,u⟩
    exact obstruction L (characterFixed L h) u
  · intro h
    refine ⟨top hn, ?_, by simp [topCls]⟩
    intro j hd hj hu a _ f
    have he : j = n := by
      by_contra hne
      exact hu (h j hd (by omega))
    subst j
    rw [topCls, topCls, mul_pow, coeff_X_pow_mul', if_pos le_rfl, Nat.sub_self]
    simp
    change constantCoeff ((C a + X * f)^n) = a^n
    rw [map_pow, map_add, map_mul]; simp

end Dual3

#print axioms Dual3.sectionJet
#print axioms Dual3.projectJet
#print axioms Dual3.projectKer
#print axioms Dual3.representation
#print axioms Dual3.descent
#print axioms Dual3.shear
#print axioms Dual3.obstruction
#print axioms Dual3.extension
