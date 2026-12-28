import Tail4
import Tower4

noncomputable section
namespace WittCarryAtlas.Binomial.Graph5
open Polynomial Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {n d b c : ℕ} {p q f g : 𝒫}

def powers (b n : ℕ) : Submodule 𝔽 𝒫 where
  carrier := {p | ∀ i < n, ¬3^b ∣ i → p.coeff i = 0}
  zero_mem' := by intro i _ _; simp
  add_mem' := by
    intro p q hp hq i hi hd
    rw [coeff_add,hp i hi hd,hq i hi hd,add_zero]
  smul_mem' := by
    intro a p hp i hi hd
    rw [coeff_smul,hp i hi hd,smul_zero]

abbrev Q (b n : ℕ) := 𝒫 ⧸ powers b n
def cls (b n : ℕ) : 𝒫 →ₗ[𝔽] Q b n := (powers b n).mkQ
theorem onto (b n : ℕ) : Function.Surjective (cls b n) := (powers b n).mkQ_surjective

theorem expanded (b : ℕ) (p : 𝒫) : expand 𝔽 (3^b) p = p^(3^b) := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [pow_succ', expand_mul, expand_cube, ih, Nat.mul_comm 3, pow_mul]

theorem description : p ∈ powers b n ↔ ∃ r : 𝒫, X^n ∣ p-r^(3^b) := by
  have hp : 0 < 3^b := Nat.pow_pos (by decide)
  constructor
  · intro h
    refine ⟨contract (3^b) p, X_pow_dvd_iff.mpr ?_⟩
    intro i hi
    rw [coeff_sub, sub_eq_zero, ← expanded, coeff_expand hp]
    split
    · rename_i hd
      rw [coeff_contract hp.ne', Nat.div_mul_cancel hd]
    · exact h i hi (by assumption)
  · rintro ⟨r,hr⟩ i hi hd
    have e := X_pow_dvd_iff.mp hr i hi
    rwa [coeff_sub, ← expanded, coeff_expand hp, if_neg hd, sub_zero] at e

def graph (b n : ℕ) (u v : 𝒫) := cls b n (v+u^3)

theorem graphEq (u v s t : 𝒫) : graph b n u v = graph b n s t ↔
    ∃ r : 𝒫, X^n ∣ v-t+(u-s)^3-r^(3^b) := by
  unfold graph
  rw [show cls b n (v+u^3) = cls b n (t+s^3) ↔ v+u^3-(t+s^3) ∈ powers b n
    from Submodule.Quotient.eq _, description, sub_pow_char,
    show v+u^3-(t+s^3) = v-t+(u^3-s^3) by ring]

def project (h : c ≤ b) (k : d ≤ n) : Q b n →ₗ[𝔽] Q c d :=
  Submodule.factor (show powers b n ≤ powers c d from
    fun _ hp i hi hd => hp i (lt_of_lt_of_le hi k)
      (fun e => hd (dvd_trans (pow_dvd_pow 3 h) e)))

theorem projectOnto (h : c ≤ b) (k : d ≤ n) : Function.Surjective (project h k) := by
  intro v
  obtain ⟨p,rfl⟩ := onto c d v
  exact ⟨cls b n p,rfl⟩

private def raw (f : 𝒫) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun p := p.comp f
  map_add' := by intro p q; rw [add_comp]
  map_smul' := by
    intro a p
    change (a • p).comp f = a • p.comp f
    rw [← C_mul', ← C_mul', mul_comp, C_comp]

def act (hf : X ∣ f) (b n : ℕ) : Q b n →ₗ[𝔽] Q b n :=
  (powers b n).mapQ (powers b n) (raw f) (by
    intro p hp
    change p.comp f ∈ powers b n
    obtain ⟨r,q,hq⟩ := description.mp hp
    refine description.mpr ⟨r.comp f, ?_⟩
    rw [← pow_comp, ← sub_comp, hq, mul_comp, pow_comp, X_comp]
    exact dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd hf n) _)

theorem actCls (hf : X ∣ f) (p : 𝒫) :
    act hf b n (cls b n p) = cls b n (p.comp f) := rfl

theorem graphAction (hf : X ∣ f) (u v : 𝒫) :
    act hf b n (graph b n u v) = graph b n (u.comp f) (v.comp f) := by
  rw [graph, actCls, add_comp, pow_comp, graph]

theorem natural (h : c ≤ b) (k : d ≤ n) (hf : X ∣ f) (v : Q b n) :
    project h k (act hf b n v) = act hf c d (project h k v) := by
  obtain ⟨p,rfl⟩ := onto b n v
  rfl

def tail (b : ℕ) (k : d ≤ n) := LinearMap.ker (project (le_refl b) k)

def substTail (b : ℕ) (k : d ≤ n) (hf : X ∣ f) : tail b k →ₗ[𝔽] tail b k :=
  (act hf b n).restrict (by
    intro v hv
    change project (le_refl b) k (act hf b n v) = 0
    rw [natural, show project (le_refl b) k v = 0 from hv, map_zero])

theorem identity (k : d ≤ n) (v : tail b k) :
    substTail b k (dvd_refl X) v = v := by
  apply Subtype.ext
  change act (dvd_refl X) b n v.val = v.val
  obtain ⟨p,hp⟩ := onto b n v.val
  rw [← hp, actCls, comp_X]

theorem stable (hf : X ∣ f) (hg : X ∣ g) : X ∣ f.comp g := by
  obtain ⟨r,hr⟩ := hf
  rw [hr, mul_comp, X_comp]
  exact dvd_mul_of_dvd_left hg _

theorem composition (k : d ≤ n) (hf : X ∣ f) (hg : X ∣ g) (v : tail b k) :
    substTail b k hg (substTail b k hf v) = substTail b k (stable hf hg) v := by
  apply Subtype.ext
  change act hg b n (act hf b n v.val) = act (stable hf hg) b n v.val
  obtain ⟨p,hp⟩ := onto b n v.val
  rw [← hp, actCls, actCls, actCls, comp_assoc]

theorem square (h : c ≤ b) (k : d ≤ n) (v : Q b n) :
    project (le_refl c) k (project h (le_refl n) v) =
      project h (le_refl d) (project (le_refl b) k v) := by
  obtain ⟨p,rfl⟩ := onto b n v
  rfl

def lower (h : c ≤ b) (k : d ≤ n) : tail b k →ₗ[𝔽] tail c k :=
  (project h (le_refl n)).restrict (by
    intro v hv
    change project (le_refl c) k (project h (le_refl n) v) = 0
    rw [square, show project (le_refl b) k v = 0 from hv, map_zero])

theorem lowerAction (h : c ≤ b) (k : d ≤ n) (hf : X ∣ f) (v : tail b k) :
    lower h k (substTail b k hf v) = substTail c k hf (lower h k v) :=
  Subtype.ext (natural h (le_refl n) hf v.val)

open Dual2 Dual3 Tower4

theorem jetCube (p : 𝒫) : jet n (p^3) = cube (jet ((n+2)/3) p) := by
  funext i
  unfold jet cube
  rw [← expand_cube, coeff_expand (by decide : 0 < 3)]
  simp only [Nat.dvd_iff_mod_eq_zero]
  split <;> rfl

theorem jetRise (b : ℕ) (p : 𝒫) :
    jet n (p^(3^b)) = rise b (jet (Tower4.width b n) p) := by
  induction b generalizing n with
  | zero => simp [rise, Tower4.width]
  | succ b ih =>
    rw [pow_succ, pow_mul, jetCube, ih, rise]
    rfl

def reading (w : Jet n) (p : 𝒫) : 𝔽 := pair (jet n p) w

theorem readAdd (w : Jet n) (p q : 𝒫) :
    reading w (p+q) = reading w p + reading w q := by
  have e : jet n (p+q) = fun i => jet n p i + jet n q i := by
    funext i; exact coeff_add p q i.val
  unfold reading
  rw [e]
  exact additive w _ _

theorem readZero (w : Jet n) : reading w 0 = 0 := by
  unfold reading
  rw [show jet n 0 = (fun _ => 0) by funext i; simp [jet], zeroPair]
  rfl

theorem descent (b : ℕ) (w : Jet n) :
    (∀ p q, cls b n p = cls b n q → reading w p = reading w q) ↔
    ∀ i : Fin n, 3^b ∣ i.val → w i = 0 := by
  rw [← killed]
  constructor
  · intro h v
    have e := h ((poly v)^(3^b)) 0 (by
      rw [← sub_eq_zero, ← map_sub]
      apply (Submodule.Quotient.mk_eq_zero (powers b n)).mpr
      exact description.mpr ⟨poly v, by simp⟩)
    rw [readZero, reading, jetRise, sectionJet] at e
    exact e
  · intro h p q he
    have hp : p-q ∈ powers b n := (Submodule.Quotient.eq _).mp he
    obtain ⟨r,hr⟩ := description.mp hp
    have eq : jet n (p-q) = jet n (r^(3^b)) := by
      funext i
      have heq := X_pow_dvd_iff.mp hr _ i.isLt
      rw [coeff_sub] at heq
      exact sub_eq_zero.mp heq
    have hz : reading w (p-q) = 0 := by
      unfold reading
      rw [eq, jetRise]
      exact h _
    rw [← sub_add_cancel p q, readAdd, hz, zero_add]

theorem readCube (w : Jet n) (p : 𝒫) :
    reading w (p^3) = reading (cartier w) p := by
  unfold reading
  rw [jetCube, adjoint]

theorem graphDescent (b : ℕ) (a : Jet ((n+2)/3)) (w : Jet n) :
    (∀ u v s t, graph b n u v = graph b n s t →
      reading w v + reading a u = reading w t + reading a s) ↔
    (a = cartier w ∧ ∀ i : Fin n, 3^b ∣ i.val → w i = 0) := by
  rw [← descent]
  constructor
  · intro h
    constructor
    · apply Dual2.unique
      intro v
      have e := h (poly v) 0 0 ((poly v)^3) (by simp [graph])
      rw [readZero, readZero, zero_add, add_zero, readCube, reading, reading,
        sectionJet] at e
      exact e
    · intro p q hp
      have e := h 0 p 0 q (by simpa [graph] using hp)
      exact add_right_cancel e
  · rintro ⟨rfl,h⟩ u v s t he
    rw [← readCube, ← readCube, ← readAdd, ← readAdd]
    exact h _ _ he

theorem annihilator (b : ℕ) (a : Jet ((n+2)/3)) (w : Jet n) :
    (∀ u v s t, graph b n u v = graph b n s t →
      reading w v + reading a u = reading w t + reading a s) ↔
    ((∀ v, pair v a - pair (cube v) w = 0) ∧ (∀ u, pair (rise b u) w = 0)) := by
  rw [graphDescent, graphDual]

theorem first (n : ℕ) : Q 1 n = Cohom20.H n := rfl

theorem lowerOnto (h : c ≤ b) (k : d ≤ n) : Function.Surjective (lower h k) := by
  intro v
  obtain ⟨p,hp⟩ := onto c n v.val
  have e : cls c d p = 0 := by
    change project (le_refl c) k (cls c n p) = 0
    rw [hp]; exact v.property
  obtain ⟨r,hr⟩ := description.mp ((Submodule.Quotient.mk_eq_zero _).mp e)
  have ez : cls b d (p-r^(3^c)) = 0 := by
    apply (Submodule.Quotient.mk_eq_zero _).mpr
    intro i hi _
    exact X_pow_dvd_iff.mp hr i hi
  refine ⟨⟨cls b n (p-r^(3^c)), ez⟩, Subtype.ext ?_⟩
  change cls c n (p-r^(3^c)) = v.val
  rw [← hp, map_sub, sub_eq_self]
  exact (Submodule.Quotient.mk_eq_zero _).mpr (description.mpr ⟨r, by simp⟩)

theorem jetEq (p q : 𝒫) (e : jet n p = jet n q) : cls b n p = cls b n q := by
  apply (Submodule.Quotient.eq _).mpr
  intro i hi _
  rw [coeff_sub, sub_eq_zero]
  exact congrFun e ⟨i,hi⟩

theorem representation (L : Q b n →ₗ[𝔽] 𝔽) :
    ∃! w : Jet n, (∀ i : Fin n, 3^b ∣ i.val → w i = 0) ∧
      ∀ p, L (cls b n p) = reading w p := by
  let M := fun v : Jet n => L (cls b n (poly v))
  have hm : Dual2.Additive M := by
    intro v u
    unfold M
    change L (cls b n (poly (fun i => v i + u i))) =
      L (cls b n (poly v)) + L (cls b n (poly u))
    rw [← map_add, ← map_add]
    apply congrArg L
    apply jetEq
    rw [sectionJet]
    funext i
    exact (congrArg₂ (· + ·) (congrFun (sectionJet v) i).symm
      (congrFun (sectionJet u) i).symm).trans (coeff_add (poly v) (poly u) i.val).symm
  let w := fun i => M (basis i)
  have e (p : 𝒫) : L (cls b n p) = reading w p := by
    have hv : cls b n p = cls b n (poly (jet n p)) := jetEq _ _ (sectionJet _).symm
    rw [hv]
    exact rep M hm (jet n p)
  refine ⟨w, ⟨(descent b w).mp ?_,e⟩, ?_⟩
  · intro p q he
    rw [← e, ← e, he]
  · intro a ha
    apply Dual2.unique
    intro v
    have ht := (ha.2 (poly v)).symm.trans (e (poly v))
    rw [reading, reading, sectionJet] at ht
    exact ht

theorem projectionDual (h : c ≤ b) (k : d ≤ n)
    (L : Q c d →ₗ[𝔽] 𝔽) (w : Jet d)
    (e : ∀ p, L (cls c d p) = reading w p) :
    (∀ i : Fin n, 3^b ∣ i.val → Dual2.extend k w i = 0) ∧
    ∀ p, L (project h k (cls b n p)) = reading (Dual2.extend k w) p := by
  have r (p : 𝒫) : L (project h k (cls b n p)) = reading (Dual2.extend k w) p := by
    change L (cls c d p) = _
    rw [e]
    exact forgetAdjoint k (jet n p) w
  refine ⟨(descent _ _).mp ?_, r⟩
  intro p q he
  rw [← r, ← r, he]

theorem graphRead (L : Q b n →ₗ[𝔽] 𝔽) :
    ∃! w : Jet n, (∀ i : Fin n, 3^b ∣ i.val → w i = 0) ∧
      ∀ u v, L (graph b n u v) = reading w v + reading (cartier w) u := by
  obtain ⟨w, hw, hu⟩ := representation L
  refine ⟨w, ⟨hw.1, ?_⟩, ?_⟩
  · intro u v
    rw [graph, hw.2, readAdd, readCube]
  · intro a ha
    apply hu
    refine ⟨ha.1, ?_⟩
    intro p
    simpa [graph, readZero] using ha.2 0 p

theorem firstTail (k : d ≤ n) : tail 1 k = Tail4.tail k := rfl

theorem firstAction (hf : X ∣ f) (k : d ≤ n) (v : tail 1 k) :
    substTail 1 k hf v = Tail4.substTail k hf v := by
  apply Subtype.ext
  change act hf 1 n v.val = Tail4.act hf n v.val
  obtain ⟨p,hp⟩ := onto 1 n v.val
  rw [← hp]
  rfl

end WittCarryAtlas.Binomial.Graph5

open WittCarryAtlas.Binomial
#print axioms Graph5.description
#print axioms Graph5.graphEq
#print axioms Graph5.projectOnto
#print axioms Graph5.graphAction
#print axioms Graph5.natural
#print axioms Graph5.identity
#print axioms Graph5.composition
#print axioms Graph5.square
#print axioms Graph5.lowerAction
#print axioms Graph5.lowerOnto
#print axioms Graph5.jetRise
#print axioms Graph5.descent
#print axioms Graph5.annihilator
#print axioms Graph5.representation
#print axioms Graph5.projectionDual
#print axioms Graph5.graphRead
#print axioms Graph5.first
#print axioms Graph5.firstTail
#print axioms Graph5.firstAction
