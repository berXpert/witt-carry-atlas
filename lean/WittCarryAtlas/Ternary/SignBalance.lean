import WittCarryAtlas.Ternary.GapScale
import WittCarryAtlas.Ternary.ZeroCrossing
import WittCarryAtlas.Ternary.Siblings

/-! # Exact sign balance in trapped fibers with prescribed zero positions -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}

open scoped Classical

def zeroMask (w : List 𝔽) := w.map fun b => b == 0

/-- Reverse the first sign of the last run. At a zero the run is empty. -/
def switchRun : List 𝔽 → List 𝔽 :=
  List.reverseRec (motive := fun _ => List 𝔽) [] fun z b l =>
    if b = 0 then z++[b] else if unitEnd z then l++[b] else z++[-b]

private theorem sw (w : List 𝔽) (hb : b ≠ 0) :
    switchRun (w++[b]) = if unitEnd w then switchRun w++[b] else w++[-b] := by
  rw [switchRun,List.reverseRec_concat,if_neg hb]

theorem switchRun_involutive : Function.Involutive switchRun := by
  intro w
  induction w using List.reverseRec with
  | nil => simp [switchRun,List.reverseRec_nil]
  | append_singleton w b ih =>
    by_cases hb : b = 0
    · have hz : switchRun (w++[b]) = w++[b] := by
        rw [switchRun,List.reverseRec_concat,if_pos hb]
      rw [hz,hz]
    rw [sw w hb]
    split
    · next h =>
      have hu : unitEnd (switchRun w) := by
        obtain ⟨z,a,ha,rfl⟩ := h
        rw [sw z ha]
        split
        · exact ⟨_,_,ha,rfl⟩
        · exact ⟨_,_,neg_ne_zero.mpr ha,rfl⟩
      rw [sw _ hb,if_pos hu,ih]
    · next h => rw [sw _ (neg_ne_zero.mpr hb),if_neg h,neg_neg]

theorem switchRun_mask (w : List 𝔽) : zeroMask (switchRun w) = zeroMask w := by
  induction w using List.reverseRec with
  | nil => simp [switchRun,List.reverseRec_nil]
  | append_singleton w b ih =>
    by_cases hb : b = 0
    · rw [switchRun,List.reverseRec_concat,if_pos hb]
    rw [sw w hb]
    unfold zeroMask at *
    split <;> simp [ih,hb]

private theorem switch_entry (hs : Safe w) (hn : ¬unitEnd w) (hb : b ≠ 0)
    (ht : trapped (w++[b])) :
    depth (w++[-b]) = depth (w++[b]) ∧ lowSign (w++[-b]) = -lowSign (w++[b]) ∧
    secondDepth (w++[-b]) = secondDepth (w++[b]) ∧ secondSign (w++[-b]) = secondSign (w++[b]) := by
  have hh := hs.high hn
  obtain ⟨hd,ha⟩ := depth_high hh hb
  obtain ⟨hd',ha'⟩ := depth_high hh (neg_ne_zero.mpr hb)
  have h : Van (B (w++[-b]) - B (w++[b])) (4*depth w) := by
    apply Van.of_eq
    intro t ht
    have hc := B_sibling_coeff (d_eq_natTrailingDegree w) (e_eq_natTrailingDegree w)
      ht (by change t < 2*depth w + 2*secondDepth w; omega)
    rcases (by decide : ∀ x : 𝔽, x ≠ 0 → x = 1 ∨ x = 2) b hb with rfl|rfl
    · rw [show -(1:𝔽) = 2 by decide]; exact hc.symm
    · rw [show -(2:𝔽) = 1 by decide]; exact hc
  have := ht.2.2
  exact ⟨hd'.trans hd.symm,by rw [ha',ha],((second_first _).congr h (by omega)).second_sign⟩

def signProduct (w : List 𝔽) := lowSign w * secondSign w

theorem Safe.switch_trap (hs : Safe w) (ht : trapped w) :
    Safe (switchRun w) ∧ trapped (switchRun w) ∧ depth (switchRun w) = depth w ∧
    secondDepth (switchRun w) = secondDepth w ∧ signProduct (switchRun w) = -signProduct w := by
  induction w using List.reverseRec with
  | nil => obtain ⟨z,b,_,h⟩ := ht.1; simp at h
  | append_singleton w b ih =>
    have hb : b ≠ 0 := by rintro rfl; exact no_unit_zero _ ht.1
    rw [sw w hb]
    split
    · next hw =>
      have hc := below_from_R hw.regular hb ht.2
      obtain ⟨hs',ht',hd,he,hp⟩ := ih hs.prefix ⟨hw,hc⟩
      obtain ⟨_,hx,hy,ha,hb'⟩ := hw.regular.band_step hc hb
      obtain ⟨hz,hx',hy',ha',hb''⟩ := ht'.1.regular.band_step ht'.2 hb
      refine ⟨hs'.unit hb,hz,by rw [hx',hx,he],by rw [hy',hy,hd],?_⟩
      unfold signProduct at *
      rw [ha,hb',ha',hb'',mul_comm (secondSign _),hp,mul_comm]
    · next hw =>
      obtain ⟨hd,ha,he,hb'⟩ := switch_entry hs.prefix hw hb ht
      have h := neg_ne_zero.mpr hb
      refine ⟨hs.prefix.unit h,⟨⟨_,_,h,rfl⟩,?_⟩,hd,he,?_⟩
      · rw [inBand,hd,he]; exact ht.2
      · rw [signProduct,ha,hb',neg_mul,signProduct]


def trapFiber (n d e : ℕ) (test : List Bool → Prop) : Finset (List 𝔽) :=
  (Finset.univ.image (fun f : Fin n → 𝔽 => List.ofFn f)).filter fun z =>
    Safe z ∧ trapped z ∧ depth z = d ∧ secondDepth z = e ∧ test (zeroMask z)

variable {d e : ℕ} {test : List Bool → Prop}

theorem mem_trapFiber :
    w ∈ trapFiber n d e test ↔ w.length = n ∧ Safe w ∧ trapped w ∧
      depth w = d ∧ secondDepth w = e ∧ test (zeroMask w) := by
  rw [trapFiber, Finset.mem_filter, Finset.mem_image]
  refine and_congr_left' ⟨?_,?_⟩
  · rintro ⟨f,_,rfl⟩; simp
  · rintro rfl; exact ⟨w.get,Finset.mem_univ _,List.ofFn_get w⟩

theorem switchRun_fiber (hw : w ∈ trapFiber n d e test) :
    switchRun w ∈ trapFiber n d e test ∧
    (secondSign (switchRun w) = lowSign (switchRun w) ↔ secondSign w ≠ lowSign w) := by
  obtain ⟨hl,hs,ht,hd,he,hm⟩ := mem_trapFiber.mp hw
  obtain ⟨hs',ht',hd',he',hp⟩ := hs.switch_trap ht
  have h := switchRun_mask w
  refine ⟨mem_trapFiber.mpr ⟨?_,hs',ht',hd'.trans hd,he'.trans he,h.symm ▸ hm⟩,?_⟩
  · simpa [zeroMask,hl] using congrArg List.length h
  · exact (by decide : ∀ x y z t : 𝔽, x ≠ 0 → y ≠ 0 → z*t = -(x*y) →
      (t = z ↔ y ≠ x)) _ _ _ _ (depth_first w).2.2 (second_first w).2.2 hp

theorem trap_balance (n d e : ℕ) (test : List Bool → Prop) :
    let F := trapFiber n d e test
    2 * (F.filter fun z => secondSign z = lowSign z).card = F.card := by
  intro F
  let p := fun z => secondSign z = lowSign z
  have h : (F.filter p).card = (F.filter fun z => ¬p z).card := by
    apply Finset.card_bij' (fun z _ => switchRun z) (fun z _ => switchRun z)
    · intro z hz
      obtain ⟨hw,hp⟩ := Finset.mem_filter.mp hz
      exact Finset.mem_filter.mpr ⟨(switchRun_fiber hw).1,
        fun hh => (switchRun_fiber hw).2.mp hh hp⟩
    · intro z hz
      obtain ⟨hw,hp⟩ := Finset.mem_filter.mp hz
      exact Finset.mem_filter.mpr ⟨(switchRun_fiber hw).1,(switchRun_fiber hw).2.mpr hp⟩
    · exact fun z _ => switchRun_involutive z
    · exact fun z _ => switchRun_involutive z
  rw [two_mul]
  exact (congrArg ((F.filter p).card + ·) h).trans (Finset.card_filter_add_card_filter_not p)

theorem rise_balance (n : ℕ) (hc : 3*e = 5*d) (test : List Bool → Prop) :
    let F := trapFiber n d e test
    2 * (F.filter fun z => 5*depth z < secondDepth (twoZeros z)).card = F.card := by
  intro F
  refine Eq.trans ?_ (trap_balance n d e test)
  congr 2
  apply Finset.filter_congr
  intro z hz
  obtain ⟨_,_,ht,hd,he,_⟩ := mem_trapFiber.mp hz
  rw [ht.1.regular.two_rise_iff ht.2.1.le,he,hd,and_iff_right hc]

end WittCarryAtlas.Ternary
