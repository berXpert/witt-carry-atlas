import WittCarryAtlas.Binomial.Cohom20
import WittCarryAtlas.Binomial.Lift18

/-! # Relative comparison for the depth-486 lifting sequence

The 31 local precisions are m = 729 + r, 0 ≤ r ≤ 30. All cuts are exclusive.
The target and image use polynomial representatives, with the unobservable
tail already included in the image.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Relative21
open Witt Ternary Lift18 Cohom20
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {g p q : 𝒫} {s c : 𝔽} {m : ℕ}

def targets : Submodule 𝔽 𝒫 where
  carrier := {p | Van p 1215}
  zero_mem' := Van.zero _
  add_mem' := fun hp hq => Van.add hp hq
  smul_mem' := by
    intro a p hp
    rw [← C_mul']
    exact Van.left hp _

theorem low (p : targets) : Van p.val 1215 := p.property

/-- The actual linearized lifting image, including all errors of order 1245. -/
def relations (s : 𝔽) (g : 𝒫) (m : ℕ) : Submodule 𝔽 targets where
  carrier := {p | Image s g m p.val}
  zero_mem' := ⟨0,0,Van.zero _,Van.zero _,by simpa [δ] using Van.zero 1245⟩
  add_mem' := by
    intro p q hp hq
    obtain ⟨a,h,ha,hh,he⟩ := hp
    obtain ⟨b,k,hb,hk,hf⟩ := hq
    refine ⟨a+b,h+k,ha.add hb,hh.add hk,?_⟩
    change Van (p.val + q.val - δ s g (a+b) (h+k)) 1245
    convert he.add hf using 1
    unfold δ
    rw [add_pow_char a b 3]
    ring
  smul_mem' := by
    intro x p hp
    obtain ⟨a,h,ha,hh,he⟩ := hp
    refine ⟨C x*a,C x*h,ha.left _,hh.left _,?_⟩
    change Van (x • p.val - δ s g (C x*a) (C x*h)) 1245
    convert he.left (C x) using 1
    unfold δ
    rw [← C_mul',mul_pow,cube_const]
    ring

abbrev Cok (s : 𝔽) (g : 𝒫) (m : ℕ) := targets ⧸ relations s g m
def rep (s : 𝔽) (g : 𝒫) (m : ℕ) := (relations s g m).mkQ

theorem rep_zero (p : targets) : rep s g m p = 0 ↔ Image s g m p.val := by
  rw [← map_zero (rep s g m)]
  change (Submodule.Quotient.mk p : Cok s g m) = Submodule.Quotient.mk 0 ↔ _
  rw [Submodule.Quotient.eq,sub_zero]
  rfl

abbrev Relative (hm : 729 ≤ m) :=
  LinearMap.ker (cut (show 1215 ≤ 486+m by omega))

def project (hm : 729 ≤ m) : targets →ₗ[𝔽] Relative hm :=
  ((cls (486+m)).comp targets.subtype).codRestrict _ (by
    intro p
    change cut _ (cls (486+m) p.val) = 0
    rw [cut_cls,zero_iff]
    exact ⟨0,by simpa using low p⟩)

theorem project_zero (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0)
    (hg : HasOrder g 486) (p : targets) :
    project hm p = 0 ↔ Image s g m p.val := by
  rw [← Subtype.val_inj]
  change cls (486+m) p.val = 0 ↔ _
  rw [zero_iff,List18.criterion,image_iff hs hg hn (low p)]

/-- Subtract a cube from any relative class to obtain an admissible target. -/
theorem project_onto (hm : 729 ≤ m) : Function.Surjective (project hm) := by
  rintro ⟨v,hv⟩
  obtain ⟨p,rfl⟩ := onto (486+m) v
  rw [LinearMap.mem_ker,cut_cls,zero_iff,Transport18.Rel,sub_zero] at hv
  obtain ⟨u,hu⟩ := hv
  refine ⟨⟨p-u^3,hu⟩,Subtype.ext ?_⟩
  change cls (486+m) (p-u^3) = cls (486+m) p
  symm
  exact eq_iff.mpr ⟨u,by simpa using Van.zero (486+m)⟩

def compareMap (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486) :
    Cok s g m →ₗ[𝔽] Relative hm :=
  (relations s g m).liftQ (project hm) (fun p hp => (project_zero hm hn hs hg p).mpr hp)

theorem bijective (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486) :
    Function.Bijective (compareMap hm hn hs hg) := by
  constructor
  · intro v w he
    apply sub_eq_zero.mp
    replace he := sub_eq_zero.mpr he
    rw [← map_sub] at he
    obtain ⟨p,hp⟩ := (relations s g m).mkQ_surjective (v-w)
    rw [← hp] at he ⊢
    change project hm p = 0 at he
    exact (rep_zero p).mpr ((project_zero hm hn hs hg p).mp he)
  · intro v
    obtain ⟨p,rfl⟩ := project_onto hm v
    exact ⟨rep s g m p,rfl⟩

def comparison (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486) :
    Cok s g m ≃ₗ[𝔽] Relative hm :=
  LinearEquiv.ofBijective _ (bijective hm hn hs hg)

theorem comparison_rep (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0)
    (hg : HasOrder g 486) (p : targets) :
    (comparison hm hn hs hg (rep s g m p)).val = cls (486+m) p.val := rfl

/-- The known parent cube drops out even when the absolute class is nonzero. -/
theorem obstruction (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0)
    (hg : HasOrder g 486) (hp : Van (p+g^2-C s*q^3) 1215) :
    (comparison hm hn hs hg (rep s g m ⟨p+g^2-C s*q^3,hp⟩)).val =
      cls (486+m) (p+g^2) := by
  rw [comparison_rep]
  symm
  apply eq_iff.mpr
  refine ⟨C s*q,?_⟩
  rw [mul_pow,cube_const]
  simpa using Van.zero (486+m)

def forgetOne (s : 𝔽) (g : 𝒫) (m : ℕ) : Cok s g (m+1) →ₗ[𝔽] Cok s g m :=
  Submodule.factor (show relations s g (m+1) ≤ relations s g m from fun _ hp => forget hp)

theorem forget_onto (s : 𝔽) (g : 𝒫) (m : ℕ) : Function.Surjective (forgetOne s g m) := by
  intro v
  obtain ⟨p,rfl⟩ := (relations s g m).mkQ_surjective v
  exact ⟨rep s g (m+1) p,rfl⟩

def restrictOne (hm : 729 ≤ m) :
    Relative (show 729 ≤ m+1 by omega) →ₗ[𝔽] Relative hm :=
  ((cut (show 486+m ≤ 486+(m+1) by omega)).comp (Relative (m:=m+1) (by omega)).subtype).codRestrict _
    (by
      intro v
      rw [LinearMap.mem_ker,LinearMap.comp_apply,← LinearMap.comp_apply,cut_comp]
      exact v.property)

theorem natural (hm : 729 ≤ m) (hn : m < 759) (hs : s ≠ 0) (hg : HasOrder g 486) :
    (restrictOne hm).comp (comparison (m:=m+1) (by omega) hn hs hg).toLinearMap =
      (comparison hm hn.le hs hg).toLinearMap.comp (forgetOne s g m) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := (relations s g (m+1)).mkQ_surjective v
  rfl

/-- The connecting map lands in the finer cokernel. -/
def edge (hm : 729 ≤ m) (hg : HasOrder g 486) (c : 𝔽) : targets :=
  ⟨g * slot m c, ((show Van g 486 from le_of_eq hg.symm).mul (slot_van m c)).cut (show 1215 ≤ 486+m by omega)⟩

def boundary (hm : 729 ≤ m) (hg : HasOrder g 486) (s : 𝔽) : 𝔽 →ₗ[𝔽] Cok s g (m+1) :=
  (rep s g (m+1)).comp
   ({ toFun := edge hm hg
      map_add' := by
        intro a b
        apply Subtype.ext
        change g * slot m (a+b) = g * slot m a + g * slot m b
        rw [slot,slot,slot,map_add,add_mul,mul_add]
      map_smul' := by
        intro a b
        apply Subtype.ext
        change g * slot m (a*b) = a • (g * slot m b)
        rw [slot,slot,map_mul C a b,← C_mul']
        ring } : 𝔽 →ₗ[𝔽] targets)

theorem boundary_kernel (hm : 729 ≤ m) (hg : HasOrder g 486) :
    boundary hm hg s c = 0 ↔ ∃ a h, Kernel s g m a h ∧ h.coeff m = c := by
  change rep s g (m+1) (edge hm hg c) = 0 ↔ _
  rw [rep_zero,exact_slot]
  rfl

theorem exact_boundary (hm : 729 ≤ m) (hg : HasOrder g 486) :
    LinearMap.range (boundary hm hg s) = LinearMap.ker (forgetOne s g m) := by
  ext v
  obtain ⟨p,rfl⟩ := (relations s g (m+1)).mkQ_surjective v
  rw [LinearMap.mem_ker]
  change (∃ c, rep s g (m+1) (edge hm hg c) = rep s g (m+1) p) ↔ rep s g m p = 0
  rw [rep_zero,exact_image]
  apply exists_congr
  intro c
  rw [eq_comm,← sub_eq_zero,← map_sub,rep_zero]
  rfl

theorem boundary_slot (hm : 729 ≤ m) (hn : m < 759) (hs : s ≠ 0)
    (hg : HasOrder g 486) (c : 𝔽) :
    (comparison (m:=m+1) (by omega) hn hs hg (boundary hm hg s c)).val =
      cls (486+(m+1)) (slot (486+m) (g.coeff 486*c)) := by
  change cls (486+(m+1)) (g * slot m c) = _
  apply eq_iff.mpr
  refine ⟨0,?_⟩
  rw [zero_pow (by decide : 3 ≠ 0),sub_zero]
  apply Van.of_eq
  intro i hi
  have hv : Van g 486 := le_of_eq hg.symm
  by_cases he : i = 486+m
  · subst i
    rw [coeff_mul_of_order_ge hv (slot_van m c),slot_read,slot_read]
  · rw [le_order_iff.mp (hv.mul (slot_van m c)) i (by omega),
      le_order_iff.mp (slot_van (486+m) (g.coeff 486*c)) i (by omega)]

/-- A formal lift exists exactly when the observed obstruction vanishes. -/
theorem solvable (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0)
    (hg : HasOrder g 486) (hp : Van (p+g^2-C s*q^3) 1215) :
    (∃ a h : 𝒫, Van a 405 ∧ Van h m ∧ Van (p+(g+h)^2-C s*(q+a)^3) 1245) ↔
      cls (486+m) (p+g^2) = 0 := by
  rw [← obstruction hm hn hs hg hp]
  change _ ↔ (project hm ⟨p+g^2-C s*q^3,hp⟩).val = 0
  rw [show (0 : H (486+m)) = (0 : Relative hm).val from rfl,
    Subtype.val_inj,project_zero hm hn hs hg]
  apply exists_congr
  intro a
  apply exists_congr
  intro h
  apply and_congr_right
  intro _
  apply and_congr_right
  intro hh
  exact linearize hh hm s g a p q

end WittCarryAtlas.Binomial.Relative21
