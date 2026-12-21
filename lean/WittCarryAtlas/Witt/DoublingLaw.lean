import WittCarryAtlas.Witt.DoublingRows
import WittCarryAtlas.Witt.Nonvanishing

/-! # First nonzero term of the genuine response to an arbitrary digit prefix -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

variable {a b : ZMod p} {w : List (ZMod p)}

def nonzeroDigits (w : List (ZMod p)) := (w.filter (· != 0)).length
def firstValue (w : List (ZMod p)) := w.foldl nextLow (-1)

theorem digits_snoc (w : List (ZMod p)) (b : ZMod p) :
    nonzeroDigits (w++[b]) = nonzeroDigits w + if b = 0 then 0 else 1 := by
  by_cases hb : b = 0 <;> simp [nonzeroDigits,hb]

theorem firstValue_snoc (w : List (ZMod p)) (b : ZMod p) :
    firstValue (w++[b]) = nextLow (firstValue w) b := by simp [firstValue]

private theorem prefix_law (h : 5 ≤ p) (x : WittVector p ℤ[X]) (ha : a ≠ 0)
    (hx : x.coeff 0 = C (a.val : ℤ))
    (hw : ∀ i < w.length, x.coeff (i+1) = C ((w[i]?.getD 0).val : ℤ)) :
    HasOrder (reducedResponse x (w.length+1)) (2^nonzeroDigits w) ∧
    (reducedResponse x (w.length+1)).coeff (2^nonzeroDigits w) = firstValue w ∧
    HighRows x (w.length+1) (2^nonzeroDigits w) := by
  induction w using List.reverseRec with
  | nil =>
    obtain ⟨ho,hc⟩ := initial_response h hx (by simpa using ha)
    simpa [firstValue,nonzeroDigits] using And.intro ho (And.intro hc (HighRows.initial h hx))
  | append_singleton w b ih =>
    have hb : x.coeff (w.length+1) = C (b.val : ℤ) := by
      simpa using hw w.length (by simp)
    obtain ⟨ho,hc,ht⟩ := ih (fun i hi => by
      simpa only [List.getElem?_append_left hi] using hw i (by simp; omega))
    have hh := ht.propagate h hb ho (by positivity)
    simp only [Int.cast_natCast,ZMod.natCast_zmod_val,hc] at hh
    rw [digits_snoc,pow_add,firstValue_snoc,List.length_append,List.length_singleton]
    by_cases he : b = 0 <;> simpa [he,digitFactor] using hh

/-- Neither the terminal digit nor any later digit needs a restriction. -/
theorem response_doubling (h : 5 ≤ p) (x : WittVector p (ZMod p)[X]) (ha : a ≠ 0)
    (hx : x.coeff 0 = C a)
    (hw : ∀ i < w.length, x.coeff (i+1) = C (w[i]?.getD 0)) :
    HasOrder (response x X (w.length+1)) (2^nonzeroDigits w) ∧
    (response x X (w.length+1)).coeff (2^nonzeroDigits w) = firstValue w := by
  let y : WittVector p ℤ[X] := WittVector.mk p fun
    | 0 => C (a.val : ℤ)
    | i+1 => C ((w[i]?.getD 0).val : ℤ)
  have he : response x X (w.length+1) = reducedResponse y (w.length+1) := by
    rw [reducedResponse,map_response,show reducePoly p X = X by simp [reducePoly]]
    apply response_congr
    rintro (_|i) hi
    · rw [hx,WittVector.map_coeff]
      change C a = reducePoly p (C (a.val : ℤ))
      simp only [reducePoly,coe_mapRingHom,map_C,Int.coe_castRingHom,Int.cast_natCast,ZMod.natCast_zmod_val]
    · rw [hw i (by omega),WittVector.map_coeff]
      change C (w[i]?.getD 0) = reducePoly p (C ((w[i]?.getD 0).val : ℤ))
      simp only [reducePoly,coe_mapRingHom,map_C,Int.coe_castRingHom,Int.cast_natCast,ZMod.natCast_zmod_val]
  obtain ⟨ho,hc,_⟩ := prefix_law (w := w) h y ha rfl (fun _ _ => rfl)
  rw [he]; exact ⟨ho,hc⟩

theorem response_silent {R : Type*} [CommRing R] (x : WittVector p R)
    (hx : x.coeff 0 = 0) (t : R) (hn : 0 < n) : response x t n = 0 := by
  rw [response,coeff_add_of_disjoint,teichmuller_coeff_pos _ _ _ hn,add_zero,sub_self]
  rintro (_|i)
  · exact Or.inl hx
  · exact Or.inr (teichmuller_coeff_pos _ _ _ (by omega))

theorem doubling (h : 5 ≤ p) (w : List (ZMod p)) :
    d w = ↑(2^nonzeroDigits w : ℕ) ∧ (A w).trailingCoeff = firstValue w := by
  obtain ⟨ho,hc⟩ := response_doubling (w := w) h (input w) (a := 1) one_ne_zero
    (by simp) (fun i _ => rfl)
  exact ⟨ho,by rw [trailingCoeff,natTrailingDegree_eq_of_trailingDegree_eq_some
    (show HasOrder (A w) (2^nonzeroDigits w) from ho)]; exact hc⟩

theorem firstValue_ne (h : 5 ≤ p) (w : List (ZMod p)) : firstValue w ≠ 0 :=
  (doubling h w).2 ▸ trailingCoeff_nonzero_iff_nonzero.mpr (A_ne_zero w)

theorem doubling_zero (h : 5 ≤ p) (w : List (ZMod p)) :
    d (w++[0]) = d w ∧ (A (w++[0])).trailingCoeff = (A w).trailingCoeff := by
  rw [(doubling h _).1,(doubling h w).1,(doubling h _).2,(doubling h w).2,
    digits_snoc,firstValue_snoc]
  simp [nextLow]

theorem doubling_nonzero (h : 5 ≤ p) (w : List (ZMod p)) (hb : b ≠ 0) :
    d (w++[b]) = 2*d w ∧
    (A (w++[b])).trailingCoeff = (A w).trailingCoeff^2/(2*b) := by
  rw [(doubling h _).1,(doubling h w).1,(doubling h _).2,(doubling h w).2,
    digits_snoc,firstValue_snoc]
  simp [nextLow,hb,pow_succ']

end WittCarryAtlas.Witt
