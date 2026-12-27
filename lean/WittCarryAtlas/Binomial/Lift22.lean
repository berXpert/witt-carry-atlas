import WittCarryAtlas.Binomial.Relative21

/-! # Fixed-width transport from scale 243 to 729

The source observes h below m = 729+r. The target observes h below m+1458.
All precisions are exclusive. We construct a truncated ratio by division
against the target polynomial rather than choosing power series inverses.
-/
noncomputable section
open Polynomial
set_option maxRecDepth 16384
namespace WittCarryAtlas.Binomial.Lift22
open Witt Ternary Lift18 Cohom20 Transport18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {g f d e p a h : 𝒫} {s t x : 𝔽} {m n : ℕ}

/-- d represents X^1458 times the ratio of the two unit parts. -/
def Ratio (g f d : 𝒫) := Van d 1458 ∧ Van (X^2430*g-f*d) 2946

private theorem mon (i : ℕ) : Van (X^i) i :=
  le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))

theorem ratio_exists (hg : HasOrder g 486) (hf : HasOrder f 1458) :
    ∃ d, Ratio g f d :=
  fill (m:=1458) hf ((mon 2430).mul (show Van g 486 from le_of_eq hg.symm)) 2946

theorem ratio_unique (hf : HasOrder f 1458) (hd : Ratio g f d) (he : Ratio g f e) :
    Van (d-e) 1488 := by
  have hv : Van (f*(d-e)) 2946 := by
    rw [mul_sub]
    have hz := he.2.sub hd.2
    rwa [sub_sub_sub_cancel_left] at hz
  unfold Van at hv ⊢
  rwa [trailingDegree_mul,hf,show (2946:ℕ) = 1458+1488 by decide,ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)] at hv

theorem ratio_coeff (hf : HasOrder f 1458) (hd : Ratio g f d) :
    d.coeff 1458 = g.coeff 486 / f.coeff 1458 := by
  have hh := hd.2.eq (1458+1458) (by decide)
  rw [coeff_mul_of_order_ge (show Van f 1458 from le_of_eq hf.symm) hd.1,
    show 1458+1458 = 486+2430 by decide,coeff_X_pow_mul] at hh
  rw [eq_div_iff hf.coeff_ne_zero,mul_comm]
  exact hh.symm

private def times (u : 𝒫) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun v := u*v
  map_add' := mul_add u
  map_smul' := by intro b v; exact mul_smul_comm b u v

def mapA (x s t : 𝔽) := times (C (x*s/t)*X^810)
def mapH (x : 𝔽) (d : 𝒫) := times (C x*d)
def mapP (x : 𝔽) := times (T x 810)

theorem mapP_apply (x : 𝔽) (p : 𝒫) : mapP x p = T x 810 * p := rfl

theorem mapP_van (hp : Van p n) (x : 𝔽) : Van (mapP x p) (2430+n) := by
  rw [mapP_apply,T]
  exact ((mon (3*810)).left (C x)).mul hp

theorem intervals (hd : Ratio g f d) (ha : Van a 405) (hh : Van h m) (hp : Van p 1215)
    (x s t : 𝔽) :
    Van (mapA x s t a) 1215 ∧ Van (mapH x d h) (1458+m) ∧ Van (mapP x p) 3645 :=
  ⟨((mon 810).left _).mul ha,(hd.1.left _).mul hh,mapP_van hp x⟩

theorem representatives {b k q : 𝒫} (hd : Ratio g f d) (ha : Van (a-b) 415)
    (hh : Van (h-k) 759) (hp : Van (p-q) 1245) (x s t : 𝔽) :
    Van (mapA x s t a-mapA x s t b) 1225 ∧ Van (mapH x d h-mapH x d k) 2217 ∧
      Van (mapP x p-mapP x q) 3675 := by
  rw [← map_sub,← map_sub,← map_sub]
  exact ⟨((mon 810).left _).mul ha,(hd.1.left _).mul hh,mapP_van hp x⟩

theorem ratio_independent (hf : HasOrder f 1458) (hd : Ratio g f d) (he : Ratio g f e)
    (hh : Van h m) (hm : 729 ≤ m) (x : 𝔽) :
    Van (mapH x d h-mapH x e h) 2217 := by
  change Van (C x*d*h-C x*e*h) 2217
  rw [← sub_mul,← mul_sub]
  exact ((ratio_unique hf hd he).left _).mul (hh.cut hm)

theorem slot_map (hf : HasOrder f 1458) (hd : Ratio g f d) (hh : Van h m) (x : 𝔽) :
    (mapH x d h).coeff (1458+m) = (x*g.coeff 486 / f.coeff 1458) * h.coeff m := by
  change (C x*d*h).coeff _ = _
  rw [coeff_mul_of_order_ge (hd.1.left (C x)) hh,coeff_C_mul,ratio_coeff hf hd,mul_div_assoc]

/-- The two summands commute separately. Only the h summand needs a cutoff. -/
theorem square (ht : t ≠ 0) (hd : Ratio g f d) (hm : 729 ≤ m) (hh : Van h m)
    (a : 𝒫) (x s : 𝔽) :
    Van (mapP x (δ s g a h)-δ t f (mapA x s t a) (mapH x d h)) 3675 := by
  have hc : C t * (mapA x s t a)^3 = T x 810 * (C s*a^3) := by
    change C t * (C (x*s/t)*X^810*a)^3 = _
    rw [chain,T,T]
    have he : (C t : 𝒫)*C (x*s/t) = C x*C s := by
      rw [← map_mul,← map_mul,mul_div_cancel₀ _ ht]
    calc
      _ = (C t*C (x*s/t)) * (X^(3*810)*a^3) := by ring
      _ = _ := by rw [he]; ring
  rw [mapP_apply]
  change Van (T x 810 * (C s*a^3 + g*h) -
    (C t * (mapA x s t a)^3 + f*(C x*d*h))) 3675
  rw [hc,mul_add,add_sub_add_left_eq_sub]
  change Van (C x*X^2430*(g*h)-f*(C x*d*h)) 3675
  convert (hd.2.mul (hh.cut hm)).left (C x) using 1
  ring

def TargetImage (t : 𝔽) (f : 𝒫) (m : ℕ) (p : 𝒫) :=
  ∃ a h : 𝒫, Van a 1215 ∧ Van h (1458+m) ∧ Van (p-δ t f a h) 3675

theorem mapped_solution (ht : t ≠ 0) (hd : Ratio g f d) (hm : 729 ≤ m)
    (ha : Van a 405) (hh : Van h m) (hp : Van (p-δ s g a h) 1245) (x : 𝔽) :
    Van (mapA x s t a) 1215 ∧ Van (mapH x d h) (1458+m) ∧
      Van (mapP x p-δ t f (mapA x s t a) (mapH x d h)) 3675 := by
  refine ⟨((mon 810).left _).mul ha,(hd.1.left _).mul hh,?_⟩
  apply Van.trans _ (square ht hd hm hh a x s)
  rw [← map_sub]
  exact mapP_van hp x

private theorem shifted_cut (hm : 729 ≤ m) : 3645 ≤ 486+m+2430 := by omega
abbrev Target (hm : 729 ≤ m) := LinearMap.ker (cut (shifted_cut hm))

/-- Restrict the full-precision move to relative classes. -/
def push (hm : 729 ≤ m) (x : 𝔽) : Relative21.Relative hm →ₗ[𝔽] Target hm :=
  ((move x 810 (le_refl (486+m+2430))).comp (Relative21.Relative hm).subtype).codRestrict _
    (by
      intro v
      have he := LinearMap.congr_fun
        (Cohom20.natural (show 1215 ≤ 486+m by omega) x 810) v.val
      rw [LinearMap.comp_apply,LinearMap.comp_apply,show cut _ v.val = 0 from v.property,
        map_zero] at he
      exact he)

theorem push_bijective (hm : 729 ≤ m) (hx : x ≠ 0) : Function.Bijective (push hm x) := by
  constructor
  · intro u v h
    exact Subtype.ext (Cohom20.injective (j:=810) (n:=486+m) hx (congrArg Subtype.val h))
  · rintro ⟨v,hv⟩
    have he : v ∈ LinearMap.range (move x 810 (le_refl (486+m+2430))) := by
      rw [exact_shift hx,LinearMap.mem_ker]
      have h0 := congrArg (cut (show 2430 ≤ 3645 by decide)) (LinearMap.mem_ker.mp hv)
      rw [map_zero,← LinearMap.comp_apply,cut_comp] at h0
      exact h0
    obtain ⟨u,rfl⟩ := he
    have hu := LinearMap.congr_fun
      (Cohom20.natural (show 1215 ≤ 486+m by omega) x 810) u
    rw [LinearMap.comp_apply,LinearMap.comp_apply] at hu
    have hz : cut (show 1215 ≤ 486+m by omega) u = 0 := by
      apply Cohom20.injective (j:=810) hx
      rw [map_zero,← hu]
      exact hv
    exact ⟨⟨u,hz⟩,rfl⟩

theorem push_zero (hm : 729 ≤ m) : push hm 0 = 0 := by
  apply LinearMap.ext
  rintro ⟨v,hv⟩
  apply Subtype.ext
  change move 0 810 (le_refl (486+m+2430)) v = 0
  exact (move_kernel _).mpr (Or.inl rfl)

def dropOne (hm : 729 ≤ m) : Target (m:=m+1) (by omega) →ₗ[𝔽] Target hm :=
  ((cut (show 486+m+2430 ≤ 486+(m+1)+2430 by omega)).comp
    (Target (m:=m+1) (by omega)).subtype).codRestrict _
    (by
      intro v
      rw [LinearMap.mem_ker,LinearMap.comp_apply,← LinearMap.comp_apply,cut_comp]
      exact v.property)

theorem natural (hm : 729 ≤ m) (x : 𝔽) :
    (dropOne hm).comp (push (m:=m+1) (by omega) x) =
      (push hm x).comp (Relative21.restrictOne hm) := by
  apply LinearMap.ext
  intro v
  exact Subtype.ext (LinearMap.congr_fun
    (Cohom20.natural (show 486+m ≤ 486+(m+1) by omega) x 810) v.val)

def induced (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486)
    (x : 𝔽) : Relative21.Cok s g m →ₗ[𝔽] Target hm :=
  (push hm x).comp (Relative21.comparison hm hn hs hg).toLinearMap

theorem induced_rep (hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486)
    (x : 𝔽) (p : Relative21.targets) :
    (induced hm hn hs hg x (Relative21.rep s g m p)).val =
      cls (486+m+2430) (mapP x p.val) := by rw [mapP_apply]; rfl

theorem forget (hm : 729 ≤ m) (hn : m < 759) (hs : s ≠ 0) (hg : HasOrder g 486)
    (x : 𝔽) :
    (dropOne hm).comp (induced (m:=m+1) (by omega) hn hs hg x) =
      (induced hm hn.le hs hg x).comp (Relative21.forgetOne s g m) := by
  unfold induced
  rw [← LinearMap.comp_assoc,natural,LinearMap.comp_assoc,Relative21.natural,
    LinearMap.comp_assoc]

/-- At the larger scale, division removes exactly the tail starting at 3645+r. -/
theorem target_iff (ht : t ≠ 0) (hf : HasOrder f 1458) (hn : m ≤ 759)
    (hp : Van p 3645) :
    TargetImage t f m p ↔ cls (486+m+2430) p = 0 := by
  rw [zero_iff,List18.criterion]
  constructor
  · rintro ⟨a,h,_,hh,he⟩ i hi hd
    have hv : Van f 1458 := le_of_eq hf.symm
    rw [he.eq i (by omega),δ,coeff_add,le_order_iff.mp (hv.mul hh) i (by omega),
      coeff_C_mul,← expand_cube,coeff_expand (by decide : 0 < 3),if_neg hd,mul_zero,zero_add]
  · intro hh
    let b := C t * contract 3 p
    have hb : Van b 1215 := by
      apply Van.left
      apply le_order_iff.mpr
      intro i hi
      rw [coeff_contract (by decide : 3 ≠ 0)]
      exact le_order_iff.mp hp _ (by omega)
    have hs : C t * b^3 = (contract 3 p)^3 := by
      unfold b
      rw [mul_pow,cube_const,← mul_assoc,← map_mul,← sq,unit_sq ht,map_one,one_mul]
    have he : Van (p-C t*b^3) (1458+(1458+m)) := by
      apply Van.of_eq
      intro i hi
      rw [hs,← expand_cube,coeff_expand (by decide : 0 < 3)]
      split
      · rename_i hd
        rw [coeff_contract (by decide : 3 ≠ 0),Nat.div_mul_cancel hd]
      · exact hh i (by omega) (by assumption)
    obtain ⟨h,hv,hk⟩ := fill hf he 3675
    exact ⟨b,h,hb,hv,by rwa [show p-δ t f b h = p-C t*b^3-f*h by unfold δ; ring]⟩

theorem target_representative (hm : 729 ≤ m) (v : Target hm) :
    ∃ p, Van p 3645 ∧ cls (486+m+2430) p = v.val := by
  obtain ⟨v,hv⟩ := v
  obtain ⟨p,rfl⟩ := onto (486+m+2430) v
  rw [LinearMap.mem_ker,cut_cls,zero_iff,Rel,sub_zero] at hv
  obtain ⟨u,hu⟩ := hv
  refine ⟨p-u^3,hu,?_⟩
  symm
  exact eq_iff.mpr ⟨u,by simpa using Van.zero (486+m+2430)⟩

/-- On a connecting class one may replace the transported h by its first slot. -/
theorem connecting (hm : 729 ≤ m) (hn : m < 759) (hs : s ≠ 0) (hg : HasOrder g 486)
    (hf : HasOrder f 1458) (x c : 𝔽) :
    (induced (m:=m+1) (by omega) hn hs hg x (Relative21.boundary hm hg s c)).val =
      cls (486+(m+1)+2430) (f*slot (1458+m) (x*g.coeff 486/f.coeff 1458*c)) := by
  change cls (486+(m+1)+2430) (T x 810*(g*slot m c)) = _
  have hv : Van g 486 := le_of_eq hg.symm
  have hw : Van f 1458 := le_of_eq hf.symm
  have ht := (mon (3*810)).left (C x)
  apply eq_iff.mpr
  refine ⟨0,?_⟩
  rw [zero_pow (by decide : 3 ≠ 0),sub_zero,T]
  apply Van.of_eq
  intro i hi
  by_cases he : i = 1458+(1458+m)
  · subst i
    rw [coeff_mul_of_order_ge hw (slot_van _ _),slot_read,
      show 1458+(1458+m) = 3*810+(486+m) by omega,
      coeff_mul_of_order_ge ht (hv.mul (slot_van _ _)),
      coeff_mul_of_order_ge hv (slot_van _ _),slot_read,coeff_C_mul_X_pow,if_pos rfl,
      ← mul_assoc,← mul_assoc,mul_div_cancel₀ _ hf.coeff_ne_zero]
  · rw [le_order_iff.mp (ht.mul (hv.mul (slot_van m c))) i (by omega),
      le_order_iff.mp (hw.mul (slot_van _ _)) i (by omega)]

theorem solvability (_hm : 729 ≤ m) (hn : m ≤ 759) (hs : s ≠ 0) (hg : HasOrder g 486)
    (ht : t ≠ 0) (hf : HasOrder f 1458) (hp : Van p 1215) (x : 𝔽) :
    TargetImage t f m (mapP x p) ↔ x = 0 ∨ Image s g m p := by
  rw [target_iff (p:=mapP x p) ht hf hn (mapP_van hp x)]
  have h0 : cls (486+m) p = 0 ↔ Image s g m p := by
    rw [zero_iff,List18.criterion,image_iff hs hg hn hp]
  rw [← h0]
  exact move_kernel (x:=x) (j:=810) (cls (486+m) p)

end WittCarryAtlas.Binomial.Lift22
