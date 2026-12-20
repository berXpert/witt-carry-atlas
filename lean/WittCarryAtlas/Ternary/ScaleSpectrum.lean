import WittCarryAtlas.Ternary.ScaleSource

/-! # Exact open-band spectra and constructive sign choice -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {m : ℕ}

/-- All three source constructions work with either repeated unit.
This direction does not require any residue condition on m. -/
theorem scaleSource.realize (hx : scaleSource m n) (hb : b ≠ 0) :
    4*m < n ∧ n < 6*m ∧
      ∃ w, Safe w ∧ depth w = n ∧ secondDepth w = 6*m ∧ secondSign w = -b := by
  have finish (z : List 𝔽) (hz : Safe z) : Safe (z++[b,b]) := by
    rw [show z++[b,b] = z++[b]++[b] by simp]
    exact (hz.unit hb).unit hb
  rcases hx with ⟨r,hr,hd,hl,hu,rfl⟩|⟨v,hv,hd,he,rfl⟩|⟨v,hv,hm,hl,rfl⟩
  · have hw := hr.low_end (by omega)
    have hn : depth r ≠ secondDepth r := by omega
    have hm : depth (r++[0]) = m := by rw [zero_unequal hn]; omega
    obtain ⟨he,hs,hf,_⟩ := hr.single_repeat hw hm hl hb
    exact ⟨hl,by omega,_,finish _ (hr.zero_of_ne hn),(hf hu).1,he,hs⟩
  · have hp := depth_pos v
    have hn : depth v ≠ secondDepth v := by omega
    have hm : depth (v++[0]) = m := by rw [zero_unequal hn]; omega
    have hz := hv.zero_of_ne hn
    obtain ⟨he',hs,hf,_⟩ := hz.double_repeat hm hd hb
    exact ⟨by omega,by omega,_,finish _ hz.zero_again,
      (hf (by omega)).1.trans (by omega),he',hs⟩
  · have hh := hv.zero_limit
    obtain ⟨he,hs,hf,_⟩ := hv.double_repeat hm rfl hb
    exact ⟨by omega,by omega,_,finish _ hv.zero_again,(hf (by omega)).1,he,hs⟩

theorem safe_scale_spectrum (hn : ¬3 ∣ m) :
    (4*m < n ∧ n < 6*m ∧ ∃ w, Safe w ∧ depth w = n ∧ secondDepth w = 6*m) ↔
      scaleSource m n := by
  constructor
  · rintro ⟨hl,hu,w,hw,rfl,he⟩
    exact hw.scale_source he hl hu hn
  · intro hx
    obtain ⟨hl,hu,w,hw,hd,he,_⟩ := hx.realize (b := 1) (by decide)
    exact ⟨hl,hu,w,hw,hd,he⟩

private theorem classify_three {U V W X Y Z : Prop} (hu : U → X) (hv : V → Y) (hw : W → Z)
    (h : U ∨ V ∨ W) (hxy : X → ¬Y) (hxz : X → ¬Z) (hyz : Y → ¬Z) :
    (U ↔ X) ∧ (V ↔ Y) ∧ (W ↔ Z) := by
  refine ⟨⟨hu,fun x => ?_⟩,⟨hv,fun y => ?_⟩,⟨hw,fun z => ?_⟩⟩
  · exact h.resolve_right (fun h' => h'.elim (fun v => hxy x (hv v)) (fun w => hxz x (hw w)))
  · exact (h.resolve_left (fun u => hxy (hu u) y)).resolve_right (fun w => hyz y (hw w))
  · exact (h.resolve_left (fun u => hxz (hu u) z)).resolve_left (fun v => hyz (hv v) z)

/-- The three source predicates are distinguished by the output alone. -/
theorem scaleSource.classify (hx : scaleSource m n) (hn : ¬3 ∣ m) :
    ((∃ r, Safe r ∧ depth r = m ∧ 4*m < 3*secondDepth r ∧ secondDepth r < 2*m ∧
      n = 3*secondDepth r) ↔ 18 ∣ n) ∧
    ((∃ v, Safe v ∧ depth v = m ∧ m < secondDepth v ∧ n = 5*m) ↔ n = 5*m) ∧
    ((∃ v, Safe (v++[0]) ∧ depth (v++[0]) = m ∧ depth v < m ∧ n = 2*m+3*depth v) ↔
      ¬18 ∣ n ∧ n < 5*m) := by
  refine classify_three ?_ ?_ ?_ hx (by omega) (by omega) (by omega)
  · rintro ⟨r,hr,hd,_,hu,he⟩
    have := hr.six (by omega)
    omega
  · rintro ⟨_,_,_,_,he⟩
    exact he
  · rintro ⟨v,hv,hm,hl,he⟩
    have := hv.rise_six (by omega)
    omega

end WittCarryAtlas.Ternary
