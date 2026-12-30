import WittCarryAtlas.Residue16.Defect

/-! The signed and zero scalar defects cancel their two fractional parts. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

theorem block_defect_at (w : List (ZMod 3)) (b : ZMod 3) {d h N : ℕ}
    (hb : IsSign b) (hw : N < win w 2) (ha : HasOrder (A w) d)
    (ht : Van h (B w)) (hord : d ≤ h) (hp : N < 6*d+3*h) (hn : N < 12*d) :
    let x := A (w ++ [0])
    Through N (defect (w++[0,b]) 0) (C b*x^10+x^11) := by
  let x := A (w ++ [0])
  have hx : x = A w + B w := U_append_zero w
  have va : Van d (A w) := ha.ge
  have vb : Van h (B w) := ht
  have vx : Van d x := by rw [hx]; exact va.add (vb.lower (by omega))
  have h0 : AgreeThrough 3 N (defect w 2) 0 := by
    intro i hi
    rw [defect, coeff_sub, coeff_zero, sub_zero]
    exact window_agreement w 2 N hw i hi
  have hv := (zero_delta.comp_zeroLift (u := A w) (m := d) ha.ge (M := N) hn)
  have hh := (defect_append w 0 1 N).trans (h0.sub hv)
  have hq := ninth_change_at va vb hord hp
  rw [← hx] at hq
  have he := (defect_append (w++[0]) b 0 N).trans
    ((hh.trans ((AgreeThrough.refl 3 N 0).sub hq.symm)).sub (AgreeThrough.refl 3 N _))
  have hne : b ≠ 0 := by rcases hb with h | h <;> simp [h]
  have hu := ((unit_delta (digitLift_sign hne)).comp_zeroLift (u := x) (m := d) vx
    (M := N) hn).neg
  rw [add_comp, neg_comp, neg_neg, add_comm, neg_add] at hu
  let z := C (digitLift b) * zeroLift x ^ 10 + zeroLift x ^ 11
  have hz : Through N (rational z) (C b*x^10+x^11) := by
    have hp := through_int z N
    have heq : reducePoly 3 z = C b*x^10+x^11 := by
      rw [show z = C (digitLift b) * zeroLift x ^ 10 + zeroLift x ^ 11 from rfl,
        map_add, map_mul, map_pow, map_pow, reduce_zeroLift, reducePoly, coe_mapRingHom,
        map_C, Int.coe_castRingHom]
      simp only [cast_digitLift]
    rwa [heq] at hp
  apply hz.transfer
  rw [show w ++ [0,b] = (w ++ [0]) ++ [b] by simp]
  apply he.trans
  simpa [z, rep, rational, add_comp, mul_comp, C_comp, pow_comp, X_comp,
    sub_eq_add_neg] using hu

theorem block_defect (w : List (ZMod 3)) (b : ZMod 3) {d N : ℕ}
    (hb : IsSign b) (hw : Windows w d) (ha : HasOrder (A w) d)
    (ht : HasOrder (B w) (2*d)) (hn : N < 12*d) :
    let x := A (w ++ [0])
    Through N (defect (w++[0,b]) 0) (C b*x^10+x^11) :=
  block_defect_at w b hb (hn.trans_le hw.2) ha (h := 2*d) ht.ge (by omega) (by omega) hn

private theorem cube_repr (w : List (ZMod 3)) (N : ℕ) :
    Through N (Polynomial.expand ℚ 3 (wordGhost w 0)) (A w^3) := by
  rw [← expand_cube]
  intro i hi
  rw [coeff_expand (by decide : 0 < 3), coeff_expand (by decide : 0 < 3)]
  split
  · exact Through.start w N _ (by omega)
  · exact ⟨0, by simp, by simp⟩

theorem ghost_bridge : GhostBridge := by
  apply GhostBridge.of_residue
  intro w b d hb hw ha ht hv hu
  apply le_order_iff.mpr
  intro i hi
  have hc := ghost_two_C_of_van (w++[0,b]) (N := i) (n := 2*d) (m := 4*d)
    hv.ge hu.ge (by omega) (by omega)
  have hh := hc.sub (cube_repr (w++[0,b]) i)
  have he := hh.unique (block_defect w b hb hw ha ht hi)
  exact le_order_iff.mp he i (by omega)

theorem conserved_from_seeds {w v : List (ZMod 3)} {b c : ZMod 3} {d m n : ℕ}
    (h : Seed w b d m) (k : Seed v c d n) (N : ℕ) :
    ((A (child v c N)).natTrailingDegree : ℤ) - (A (child w b N)).natTrailingDegree =
      (n : ℤ) - m :=
  seed_gap ghost_bridge h k N

end WittCarryAtlas.Transport
