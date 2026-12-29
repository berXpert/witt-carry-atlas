import WittCarryAtlas.Binomial.Reverse42

/-! # One or three signed predecessors for every accepted label string -/
namespace WittCarryAtlas.Binomial.Reverse44
open Reverse40 Reverse42
local notation "𝔽" => ZMod 3

/-- Labels are in forward application order. -/
def Pred (t : Signed) : List 𝔽 → Signed → Prop
  | [], s => s = t
  | p::ps, s => ∃ w, Edge s w ∧ label s w = p ∧ Pred t ps w

def line (z a c d : 𝔽) (s : Signed) : Prop :=
  s.z = z ∧ s.a = a ∧ c*s.u + d*s.v = 1

def Triple (P : Signed → Prop) : Prop :=
  ∃ f : 𝔽 → Signed, Function.Injective f ∧ ∀ s, P s ↔ ∃ i, f i = s

private theorem ext {s t : Signed} (hz : s.z=t.z) (hu : s.u=t.u)
    (hv : s.v=t.v) (ha : s.a=t.a) : s=t := by
  cases s; cases t; simp_all

private def point (c d i : 𝔽) : 𝔽 × 𝔽 :=
  if c = 0 then (i,d) else (c*(1-d*i),i)

theorem line_triple {z a c d : 𝔽} (ha : a ≠ 0) (hc : c ≠ 0 ∨ d ≠ 0) :
    Triple (line z a c d) := by
  have eq := (show ∀ b e : 𝔽, (b ≠ 0 ∨ e ≠ 0) → ∀ i : 𝔽,
    b*(point b e i).1 + e*(point b e i).2 = 1 by decide +kernel) c d hc
  have mid (i : 𝔽) : (point c d i).1 ≠ 0 ∨ (point c d i).2 ≠ 0 := by
    by_contra! h
    have hh := eq i
    simp [h.1,h.2] at hh
  let f (i : 𝔽) : Signed := ⟨z,(point c d i).1,(point c d i).2,a,mid i,ha⟩
  refine ⟨f,?_,?_⟩
  · intro i j h
    by_cases h0 : c = 0
    · simpa [f,point,h0] using congrArg Signed.u h
    · simpa [f,point,h0] using congrArg Signed.v h
  · intro s
    constructor
    · rintro ⟨hz,hs,h⟩
      obtain ⟨i,h1,h2⟩ := (show ∀ b e u v : 𝔽, b*u+e*v=1 →
        ∃ i, (point b e i).1=u ∧ (point b e i).2=v by decide +kernel) c d _ _ h
      exact ⟨i,ext hz.symm h1 h2 hs.symm⟩
    · rintro ⟨i,rfl⟩
      exact ⟨rfl,rfl,eq i⟩

private theorem scale {p : 𝔽} (hp : p ≠ 0) (z : 𝔽) :
    mult p (e z) * mult p (e z) = 1 :=
  (show ∀ b : 𝔽, b ≠ 0 → ∀ w, mult b (e w)*mult b (e w)=1 by decide) p hp z

private theorem back_line {p : 𝔽} (hp : p ≠ 0) (z a c d : 𝔽) (s : Signed) :
    (∃ w, Edge s w ∧ label s w = p ∧ line z a c d w) ↔
      line (z+p) (mult p (e z)*a) (c*(1+p)+(c*e z+d)*p) (c*e z+d) s := by
  let u := (1+p)*s.u + e z*(s.v+p*s.u)
  let v := s.v+p*s.u
  have eq : c*u+d*v = (c*(1+p)+(c*e z+d)*p)*s.u + (c*e z+d)*s.v := by
    dsimp [u,v]; ring
  constructor
  · rintro ⟨w,h,hl,hz,ha,he⟩
    have h1 := h.second
    have h2 := h.first
    have h3 := h.offset
    rw [hl] at h1
    rw [hl,hz,h1] at h2
    rw [hl,hz,ha] at h3
    rw [h2,h1] at he
    refine ⟨?_,?_,eq ▸ he⟩
    · rw [label,hz] at hl
      exact (sub_eq_iff_eq_add.mp hl).trans (add_comm _ _)
    · rw [h3,← mul_assoc,scale hp,one_mul]
  · rintro ⟨hz,ha,he⟩
    rw [← eq] at he
    have hm : u ≠ 0 ∨ v ≠ 0 := by
      by_contra! h
      simp [h.1,h.2] at he
    have hl : a ≠ 0 := fun h => s.live (by rw [ha,h,mul_zero])
    let w : Signed := ⟨z,u,v,a,hm,hl⟩
    have h : label s w = p := by change s.z-z=p; rw [hz,add_sub_cancel_left]
    refine ⟨w,⟨by rw [h]; exact hp,by rw [h],by rw [h],?_⟩,h,rfl,rfl,he⟩
    rw [h,ha]
    change a = mult p (e z)*(mult p (e z)*a)
    rw [← mul_assoc,scale hp,one_mul]

private theorem single (s t : Signed) (p : 𝔽) (hp : p ≠ 0) :
    (Edge s t ∧ label s t = p) ↔
      s.z=t.z+p ∧ s.a=mult p (e t.z)*t.a ∧
      s.v+p*s.u=t.v ∧ (1+p)*s.u+e t.z*t.v=t.u := by
  constructor
  · rintro ⟨h,hl⟩
    have h1 := h.first
    have h2 := h.second
    have h3 := h.offset
    rw [hl] at h1 h2 h3
    refine ⟨(sub_eq_iff_eq_add.mp hl).trans (add_comm _ _),?_,h2.symm,h1.symm⟩
    rw [h3,← mul_assoc,scale hp,one_mul]
  · rintro ⟨hz,ha,hv,hu⟩
    have h : label s t = p := by rw [label,hz,add_sub_cancel_left]
    refine ⟨⟨by rw [h]; exact hp,by rw [h,hv],by rw [h,hu],?_⟩,h⟩
    rw [h,ha,← mul_assoc,scale hp,one_mul]

theorem back_one (t : Signed) : ∃ w, ∀ s : Signed,
    (Edge s t ∧ label s t = 1) ↔ s = w := by
  obtain ⟨u,v,hm,h⟩ := (show ∀ z a b : 𝔽, (a ≠ 0 ∨ b ≠ 0) →
    ∃ u v : 𝔽, (u ≠ 0 ∨ v ≠ 0) ∧ ∀ x y : 𝔽,
    (y+1*x=b ∧ (1+1)*x+e z*b=a) ↔ x=u ∧ y=v by decide +kernel) t.z t.u t.v t.mid
  have hl : mult 1 (e t.z)*t.a ≠ 0 := mul_ne_zero
    ((show ∀ z : 𝔽, mult 1 (e z) ≠ 0 by decide) _) t.live
  refine ⟨⟨t.z+1,u,v,mult 1 (e t.z)*t.a,hm,hl⟩,fun s => ?_⟩
  rw [single _ _ _ one_ne_zero,h]
  constructor
  · exact fun ⟨hz,ha,hu,hv⟩ => ext hz hu hv ha
  · rintro rfl; exact ⟨rfl,rfl,rfl,rfl⟩

theorem back_two (t : Signed) : ∃ z a c d : 𝔽, ∀ s : Signed,
    (Edge s t ∧ label s t = -1) ↔ line z a c d s := by
  let b := if t.u = e t.z*t.v then t.v else 0
  refine ⟨t.z+(-1),mult (-1) (e t.z)*t.a,-b,b,fun s => ?_⟩
  rw [single _ _ _ (by decide),line]
  have h := (show ∀ z u v : 𝔽, (u ≠ 0 ∨ v ≠ 0) → ∀ x y : 𝔽,
    let a := if u=e z*v then v else 0
    (y+(-1)*x=v ∧ (1+(-1))*x+e z*v=u) ↔ -a*x+a*y=1 by decide +kernel)
      t.z t.u t.v t.mid s.u s.v
  exact and_congr_right fun _ => and_congr_right fun _ => h

theorem ones {ps : List 𝔽} (t : Signed) (h : ∀ p ∈ ps, p=1) :
    ∃ w, ∀ s, Pred t ps s ↔ s=w := by
  induction ps with
  | nil => exact ⟨t, fun _ => Iff.rfl⟩
  | cons p ps ih =>
    obtain ⟨w,hw⟩ := ih (fun a ha => h a (List.mem_cons_of_mem p ha))
    rw [h p (by simp)]
    obtain ⟨u,hu⟩ := back_one w
    exact ⟨u,fun s => by simp only [Pred,hw,← and_assoc,exists_eq_right,hu]⟩

theorem other {ps : List 𝔽} (t : Signed) (hn : ¬∀ p ∈ ps, p=1) :
    ∃ z a c d : 𝔽, ∀ s, Pred t ps s ↔ line z a c d s := by
  induction ps with
  | nil => simp at hn
  | cons p ps ih =>
    by_cases hp : p = 0
    · refine ⟨0,0,0,0,fun s => ?_⟩
      simp only [Pred,line,zero_mul,add_zero,zero_ne_one,and_false,iff_false]
      exact fun ⟨_,he,hl,_⟩ => he.unit (hl.trans hp)
    by_cases h : ∀ p ∈ ps, p=1
    · have hp1 : p ≠ 1 := by intro he; apply hn; simp [he]; exact h
      have hp2 := (show ∀ a : 𝔽, a ≠ 0 → a ≠ 1 → a = -1 by decide) p hp hp1
      obtain ⟨w,hw⟩ := ones t h
      obtain ⟨z,a,c,d,he⟩ := back_two w
      refine ⟨z,a,c,d,fun s => ?_⟩
      simp only [Pred,hw,← and_assoc,exists_eq_right,hp2,he]
    · obtain ⟨z,a,c,d,he⟩ := ih h
      refine ⟨z+p,mult p (e z)*a,c*(1+p)+(c*e z+d)*p,c*e z+d,fun s => ?_⟩
      simp only [Pred,he]
      exact back_line hp z a c d s

theorem one_or_three {ps : List 𝔽} {t : Signed} (live : ∃ s, Pred t ps s) :
    (if ∀ p ∈ ps, p=1 then ∃! s, Pred t ps s else Triple (Pred t ps)) := by
  split
  next h =>
    obtain ⟨w,hw⟩ := ones t h
    exact ⟨w,(hw w).mpr rfl,fun s hs => (hw s).mp hs⟩
  next h =>
    obtain ⟨z,a,c,d,he⟩ := other t h
    obtain ⟨s,hs⟩ := live
    obtain ⟨_,ha,hcd⟩ := (he s).mp hs
    have hd : c ≠ 0 ∨ d ≠ 0 := by
      by_contra! h0
      simp [h0.1,h0.2] at hcd
    rw [show Pred t ps = line z a c d by funext w; exact propext (he w)]
    exact line_triple (by rw [← ha]; exact s.live) hd

theorem unique_iff (t : Signed) (ps : List 𝔽) :
    (∃! s, Pred t ps s) ↔ ∀ p ∈ ps, p=1 := by
  constructor
  · intro h
    by_contra hn
    have ht := one_or_three h.exists
    rw [if_neg hn] at ht
    obtain ⟨f,hf,hs⟩ := ht
    exact zero_ne_one (hf (h.unique ((hs _).mpr ⟨0,rfl⟩) ((hs _).mpr ⟨1,rfl⟩)))
  · intro h
    obtain ⟨w,hw⟩ := ones t h
    exact ⟨w,(hw w).mpr rfl,fun s hs => (hw s).mp hs⟩

end WittCarryAtlas.Binomial.Reverse44
