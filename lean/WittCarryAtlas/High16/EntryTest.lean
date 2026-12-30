import WittCarryAtlas.High16.EntryGrid
import WittCarryAtlas.High16.EntryOpposite

/-! Prefix restrictions on the contracted short-window test. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

/-- A short tie alone forces the weak 4/3 bound, including at a zero-ending prefix. -/
theorem weak_ratio (hs : Safe (stem v p a b)) (hp : p ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) : 4*depth v ≤ 3*secondDepth v := by
  have hy : Safe (v++[0]) := hs.prefix.prefix.prefix
  have hd := (depth_high hy.high_zero hp).1
  have hz : unitEnd (v++[0]++[p]) := ⟨_,p,hp,rfl⟩
  have he := (two_before hz ha hb ht).2
  have hq := (hy.scale_unit hp).2
  have hv := hz.scales.2
  have hw := (zero_scales v).1
  have h := zero_min v
  have hn := depth_pos (v++[0])
  omega

def equalTest (v : List 𝔽) : Prop :=
  3*secondDepth v = 5*depth v ∧ secondSign v = -lowSign v ∧
  supported (A v) 3 (2*depth v) ∧ Van (6*depth v) (A v^5+B v^3)

def oppositeTest (v : List 𝔽) (p : 𝔽) : Prop :=
  9*secondDepth v = 14*depth v ∧ secondSign v = -p ∧
  supported (A v) 9 (secondDepth v) ∧
  Van (15*depth v+1) (oppositePoly (A v) (B v) (C p))

def prefixTest (v : List 𝔽) (p a b : 𝔽) : Prop :=
  a = -p ∧ Van (16*depth v) (entryPoly (A v) (B v) (C p) (C b)) ∧
    ((b = -p ∧ equalTest v) ∨ (b = p ∧ oppositeTest v p))

theorem necessary (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) (hh : highStem (stem v p a b)) :
    prefixTest v p a b := by
  refine ⟨(e.forced_signs ha hb ht).1,e.prefix_match ha hb ht hh,?_⟩
  rcases (show ∀ p b : 𝔽, p ≠ 0 → b ≠ 0 → b = -p ∨ b = p by decide) p b e.ne hb with rfl|rfl
  · have hr := e.same_ratio ha ht hh
    have hc := e.equal_prefix ha ht hh
    obtain ⟨hs,hg⟩ := equal_grid hr hc
    exact .inl ⟨rfl,hr,hs,hg,hc⟩
  · have hr := e.opposite_ratio ha ht hh
    obtain ⟨hs,hg⟩ := opposite_grid e.ne hr (e.opposite_wide ha ht hh)
    exact .inr ⟨rfl,hr,hs,hg,e.opposite_prefix ha ht hh⟩

/-- Under safety and a unit-ending predecessor only three ratios remain. -/
theorem alternatives (hs : Safe (stem v p a b)) (hu : unitEnd v)
    (hp : p ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) (hh : highStem (stem v p a b)) :
    4*depth v = 3*secondDepth v ∨ prefixTest v p a b := by
  rcases (weak_ratio hs hp ha hb ht).eq_or_lt with he|he
  · exact .inl he
  · have e : Entry v p := ⟨hs.prefix.prefix.prefix.prefix,hu,he,hp⟩
    exact .inr (e.necessary ha hb ht hh)

theorem contracted_restriction (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) :
    let s := stem v p a b
    let r := contractedTest s (v++[0])
    let n := 10*depth v
    shortSupport s → Van n r → (r.coeff n = 0 ∨ r.coeff n = lowSign s) →
      prefixTest v p a b := by
  have hs : Safe (stem v p a b) := ((e.zero_safe.unit e.ne).unit ha).unit hb
  have h := contracted_high_iff hs (no_unit_zero v) e.ne ha hb ht
  dsimp only at h
  rw [e.zero_depth.1] at h
  exact fun hu hv hc => e.necessary ha hb ht (h.mpr ⟨hu,hv,hc⟩)

/-- Pair extension preserves the initial sign obstruction, however long the run. -/
theorem equal_sign_exclusion (hr : 3*secondDepth v = 5*depth v)
    (hu : unitEnd v) (he : secondSign v = lowSign v)
    {l : List 𝔽} {k : ℕ} (hl : l.length = 2*k) (hz : 0 ∉ l)
    (hs : Safe (stem (v++l) p a b)) (hp : p ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem (v++l) p a b)) : ¬highStem (stem (v++l) p a b) := by
  intro hh
  have hd := depth_pos v
  have tr : trapped v := ⟨hu,by constructor <;> omega⟩
  obtain ⟨hw,hd',he',hs₁,hs₂⟩ := tr.even_run hl hz
  have hx : 3*secondDepth (v++l) = 5*depth (v++l) := by
    rw [hd',he',← mul_assoc,mul_comm 3,mul_assoc,hr]
    ring
  have hv := depth_pos (v++l)
  rcases alternatives hs hw.1 hp ha hb ht hh with h|⟨_,_,⟨_,h⟩|⟨_,h⟩⟩
  · omega
  · have hs' := h.2.1
    rw [hs₁,hs₂,he] at hs'
    exact (show ∀ c : 𝔽, c ≠ 0 → c = -c → False by decide) _ (depth_first v).2.2 hs'
  · have := h.1
    omega

end WittCarryAtlas.High16.Entry
