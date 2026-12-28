import Dual3

noncomputable section
namespace WittCarryAtlas.Binomial.Tail4
open Polynomial Witt Ternary Transport18 Cohom20 List18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {n d j : ℕ} {f g : 𝒫}

private def raw (f : 𝒫) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun p := p.comp f
  map_add' := by intro p q; rw [add_comp]
  map_smul' := by
    intro a p
    change (a • p).comp f = a • p.comp f
    rw [← C_mul', ← C_mul', mul_comp, C_comp]

def act (hf : X ∣ f) (n : ℕ) : H n →ₗ[𝔽] H n :=
  (cubes n).mapQ (cubes n) (raw f) (by
    intro p hp
    change p.comp f ∈ cubes n
    obtain ⟨r,hr⟩ := mem_cubes.mp hp
    refine mem_cubes.mpr ⟨r.comp f, ?_⟩
    rw [← pow_comp, ← sub_comp]
    have hh : X^n ∣ p-r^3 := X_pow_dvd_iff.mpr ((le_order_iff (f:=p-r^3)).mp hr)
    obtain ⟨q,hq⟩ := hh
    rw [hq, mul_comp, pow_comp, X_comp]
    apply le_order_iff.mpr
    exact X_pow_dvd_iff.mp (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd hf n) _))

theorem actCls (hf : X ∣ f) (p : 𝒫) :
    act hf n (cls n p) = cls n (p.comp f) := rfl

theorem stable (hf : X ∣ f) (hg : X ∣ g) : X ∣ f.comp g := by
  obtain ⟨r,hr⟩ := hf
  rw [hr, mul_comp, X_comp]
  exact dvd_mul_of_dvd_left hg _

theorem natural (h : d ≤ n) (hf : X ∣ f) (v : H n) :
    cut h (act hf n v) = act hf d (cut h v) := by
  obtain ⟨p,rfl⟩ := onto n v
  rfl

def tail (h : d ≤ n) := LinearMap.ker (cut h)

def substTail (h : d ≤ n) (hf : X ∣ f) : tail h →ₗ[𝔽] tail h :=
  (act hf n).restrict (by
    intro v hv
    change cut h (act hf n v) = 0
    rw [natural, show cut h v = 0 from hv, map_zero])

theorem identity (h : d ≤ n) (v : tail h) :
    substTail h (dvd_refl X) v = v := by
  apply Subtype.ext
  change act (dvd_refl X) n v.val = v.val
  obtain ⟨p,hp⟩ := onto n v.val
  rw [← hp, actCls, comp_X]

theorem composition (h : d ≤ n) (hf : X ∣ f) (hg : X ∣ g) (v : tail h) :
    substTail h hg (substTail h hf v) = substTail h (stable hf hg) v := by
  apply Subtype.ext
  change act hg n (act hf n v.val) = act (stable hf hg) n v.val
  obtain ⟨p,hp⟩ := onto n v.val
  rw [← hp, actCls, actCls, actCls, comp_assoc]

def slot (h : d ≤ n) (hj : d ≤ j) : tail h := by
  refine ⟨cls n (X^j), ?_⟩
  change cut h (cls n (X^j)) = 0
  rw [cut_cls, zero_iff, criterion]
  intro i hi _
  rw [coeff_X_pow, if_neg (by omega)]

theorem line (h : d ≤ n+1) (gap : ∀ i, d ≤ i → i < n → 3 ∣ i) (v : tail h) :
    ∃ a : 𝔽, v.val = a • cls (n+1) (X^n) := by
  have hv : cut h v.val = 0 := v.property
  have hz : cut (Nat.le_succ n) v.val = 0 := by
    obtain ⟨p,hp⟩ := onto _ v.val
    rw [← hp, cut_cls, zero_iff, criterion] at hv ⊢
    intro i hi hu
    exact hv i (by by_contra hn; exact hu (gap i (by omega) hi)) hu
  obtain ⟨a,ha⟩ := (cut_kernel _).mp hz
  exact ⟨a, by rw [ha, C_mul', map_smul]⟩

def Eigen (h : d ≤ n+1) (L : H (n+1) →ₗ[𝔽] 𝔽) : Prop :=
  ∀ (v : tail h) (a : 𝔽), a ≠ 0 → ∀ p : 𝒫,
    L (substTail h (dvd_mul_right X (C a + X*p)) v).val = a^n * L v.val

theorem extension (hd : d ≤ n) (hn : ¬3 ∣ n) :
    (∃ L : H (n+1) →ₗ[𝔽] 𝔽, Eigen (Nat.le.step hd) L ∧ L (cls (n+1) (X^n)) = 1) ↔
    ∀ i, d ≤ i → i < n → 3 ∣ i := by
  let h := Nat.le.step hd
  constructor
  · rintro ⟨L,hL,h1⟩
    apply (Dual3.extension d hn).mp
    refine ⟨L, ?_, h1⟩
    intro j hj _ _ a ha p
    have e := hL (slot h hj) a ha p
    change L (cls (n+1) ((X^j).comp (X*(C a+X*p)))) = a^n * L (cls (n+1) (X^j)) at e
    rw [X_pow_comp] at e
    exact e
  · intro gap
    obtain ⟨L,hL,h1⟩ := (Dual3.extension d hn).mpr gap
    refine ⟨L, ?_, h1⟩
    intro v a ha p
    obtain ⟨c,hc⟩ := line h gap v
    change L (act (dvd_mul_right X (C a+X*p)) (n+1) v.val) = _
    rw [hc, map_smul, actCls, X_pow_comp, map_smul, hL n hd le_rfl hn a ha p,
        map_smul, smul_eq_mul, smul_eq_mul, mul_left_comm]

/-- The same test for a functional defined only on the bundled tail. -/
theorem intrinsic (hd : d ≤ n) (hn : ¬3 ∣ n) :
    (∃ L : tail (Nat.le.step hd) →ₗ[𝔽] 𝔽,
      (∀ v (a : 𝔽), a ≠ 0 → ∀ p : 𝒫,
        L (substTail (Nat.le.step hd) (dvd_mul_right X (C a+X*p)) v) = a^n * L v) ∧
      L (slot (Nat.le.step hd) hd) = 1) ↔
    ∀ i, d ≤ i → i < n → 3 ∣ i := by
  let h := Nat.le.step hd
  constructor
  · rintro ⟨L,hL,u⟩ j hj hjn
    let p : 𝒫 := X^(n-j-1)
    have hs : substTail h (dvd_mul_right X (C (1:𝔽)+X*p)) (slot h hj) =
        slot h hj + (j : 𝔽) • slot h hd := by
      apply Subtype.ext
      change cls (n+1) ((X^j).comp (X*(C (1:𝔽)+X*p))) =
        cls (n+1) (X^j) + (j : 𝔽) • cls (n+1) (X^n)
      rw [X_pow_comp, map_one, show X*p = X^(n-j) by
        unfold p
        rw [← pow_succ', show n-j-1+1 = n-j by omega],
        Dual3.shear hjn, map_add, C_mul', map_smul]
    have he := hL (slot h hj) 1 one_ne_zero p
    rw [hs, one_pow, one_mul, map_add, map_smul, u, smul_eq_mul, mul_one] at he
    exact (ZMod.natCast_eq_zero_iff _ _).mp (add_left_cancel (he.trans (add_zero _).symm))
  · intro gap
    obtain ⟨L,hL,u⟩ := (extension hd hn).mpr gap
    exact ⟨L.comp (tail h).subtype, hL, u⟩

end WittCarryAtlas.Binomial.Tail4

open WittCarryAtlas.Binomial
#print axioms Tail4.actCls
#print axioms Tail4.natural
#print axioms Tail4.identity
#print axioms Tail4.composition
#print axioms Tail4.line
#print axioms Tail4.extension
#print axioms Tail4.intrinsic
