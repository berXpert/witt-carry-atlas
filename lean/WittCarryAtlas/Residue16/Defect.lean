import WittCarryAtlas.Residue16.Lift

noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

def defect (w : List (ZMod 3)) (j : ℕ) :=
  wordGhost w (j+2) - Polynomial.expand ℚ 3 (wordGhost w j)

theorem defect_append (w : List (ZMod 3)) (b : ZMod 3) (j N : ℕ) :
    AgreeThrough 3 N (defect (w++[b]) j)
      (defect w (j+1) - (triplingDelta j (digitLift b)).comp (rep (A w))) := by
  let v := zeroLift (A w)
  have he : reducePoly 3 (v^3) = reducePoly 3 (Polynomial.expand ℤ 3 v) := by
    rw [map_pow,reducePoly,coe_mapRingHom,map_expand,expand_cube]
  have hr : rational (Polynomial.expand ℤ 3 v) =
      Polynomial.expand ℚ 3 (rational v) := map_expand
  have ht := ((carryF_congr (b := C (digitLift b)) rfl he (j+1)).sub
    (carryF_congr (b := C (digitLift b)) rfl he j)).agree N
  rw [← scalarD_comp,← scalarD_comp, map_pow,hr,expand_eq_comp_X_pow] at ht
  have hi := expand_agree (wordGhost_append w b j N)
  rw [map_sub, expand_eq_comp_X_pow (f := (scalarD j (digitLift b)).comp _),
      comp_assoc] at hi
  have hh := (wordGhost_append w b (j+2) N).sub hi
  unfold defect
  rw [triplingDelta, sub_comp, expand_eq_comp_X_pow (f := scalarD j (digitLift b)), comp_assoc, pow_comp, X_comp,
      ← sub_sub_sub_comm]
  exact hh.trans ((AgreeThrough.refl 3 N _).sub ((AgreeThrough.refl 3 N _).sub ht.symm))

end WittCarryAtlas.Transport
