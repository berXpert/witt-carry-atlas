import WittCarryAtlas.Precision16.Growth
import WittCarryAtlas.Ternary.RowAgreement

/-! Derivation of the shift comparison from the first window alone. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

private theorem limit_eq (j : ℕ) : lim j = triplingLimit j := by
  match j with
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | j+3 => rw [lim, triplingLimit, limit_eq j]

theorem window_agreement (w : List (ZMod 3)) (j N : ℕ) (h : N < win w j) :
    rowAgree w j N := by
  induction w using List.reverseRecOn generalizing j with
  | nil =>
    change N < min (lim j) (3^(j+1)) at h
    rw [limit_eq] at h
    exact rowAgree.initial (lt_min_iff.mp h).1 (lt_min_iff.mp h).2
  | append_singleton w b ih =>
    rw [win_append] at h
    obtain ⟨h1,h2⟩ := lt_min_iff.mp h
    apply rowAgree.shift (ih _ h1)
    simpa only [cap, limit_eq, cutoff, Ternary.depth] using h2

private theorem triple {N : ℕ} {f : ℚ[X]} {x : P} (h : Through (N/3) f x) :
    Through N (Polynomial.expand ℚ 3 f) (x^3) := by
  rw [← expand_cube]
  intro i hi
  rw [coeff_expand (by decide : 0 < 3), coeff_expand (by decide : 0 < 3)]
  split
  · exact h _ (by omega)
  · exact ⟨0, by simp, by simp⟩

private theorem after_zero (w : List (ZMod 3)) {d N : ℕ} (ha : HasOrder (A w) d)
    (hN : N < 9*d) :
    AgreeThrough 3 N (wordGhost (w ++ [0]) 2) (wordGhost w 3) := by
  have hz : AgreeThrough 3 8 (scalarD 2 0) 0 := by
    intro i hi
    rw [scalarD_zero_digit, coeff_sub, coeff_C_mul_X_pow, coeff_C_mul_X_pow,
      if_neg (by omega), if_neg (by omega)]
    simp
  have hc := hz.comp_zeroLift (u := A w) (m := d) ha.ge (M := N) hN
  rw [zero_comp] at hc
  have he := (AgreeThrough.refl 3 N (wordGhost w 3)).sub hc
  rw [sub_zero] at he
  exact (wordGhost_append w 0 2 N).trans he

theorem shift_bound (w : List (ZMod 3)) (d : ℕ) (hw : Windows w d)
    (ha : HasOrder (A w) d) (hb : HasOrder (B w) (2*d)) :
    Van (8*d) (auxC (w ++ [0]) - B w^3) := by
  have va : Van d (A w) := ha.ge
  have vb : Van (2*d) (B w) := hb.ge
  have vx : Van d (A (w ++ [0])) := by
    rw [A, U_append_zero]
    exact va.add (vb.lower (by omega))
  let q := (8*d+2)/3
  have h1 := hw.1
  have h0 : win w 1 ≤ 3*win w 0 := win_next w 0
  have vc : Van q (auxC w) := by
    apply le_order_iff.mpr
    intro i hi
    unfold q at hi
    have ht := ghost_two_C_of_van w (N := i) (n := d) (m := 2*d) ha.ge hb.ge
      (by omega) (by omega)
    have hs := (triple (Through.start w (i/3)) (N := i)).transfer
      (window_agreement w 0 i (by omega))
    have he := le_order_iff.mp (ht.unique hs) i (by omega)
    rw [coeff_sub, le_order_iff.mp (va.pow 3) i (by omega), sub_zero] at he
    exact he
  have vy : Van q (B (w ++ [0])) := by
    rw [B_append_zero, ← U_append_zero]
    exact vc.sub (((va.mul vb).mul vx).lower (by unfold q; omega))
  apply le_order_iff.mpr
  intro i hi
  have ht := ghost_two_C_of_van (w ++ [0]) (N := i) (n := d) (m := q) vx vy
    (by omega) (by unfold q; omega)
  have hs := (triple (N := i) (ghost_one_B_of_van w (m := d) ha.ge (by omega))).transfer
    ((after_zero w (N := i) ha (by omega)).trans (window_agreement w 1 i (by omega)))
  exact le_order_iff.mp (ht.unique hs) i (by omega)


/-- Only the scalar residue comparison remains to obtain the bridge. -/
theorem GhostBridge.of_residue
    (hr : ∀ (w : List (ZMod 3)) (b : ZMod 3) (d : ℕ),
      IsSign b → Windows w d → HasOrder (A w) d → HasOrder (B w) (2*d) →
      HasOrder (A (w ++ [0,b])) (2*d) → HasOrder (B (w ++ [0,b])) (4*d) →
      Residue w b d) : GhostBridge :=
  ⟨shift_bound,hr⟩


/-- A short seed can discharge its corrected term using W₀. -/
theorem seed_correct (w : List (ZMod 3)) (d m : ℕ)
    (ha : HasOrder (A w) d) (hb : HasOrder (B w) (2*d))
    (hm : m < 3*d) (hw : 2*d+m < win w 0) : Correct w d m := by
  let i := 2*d+m
  have ht := ghost_two_C_of_van w (N := i) (n := d) (m := 2*d) ha.ge hb.ge
    (by unfold i; omega) (by unfold i; omega)
  have hs := (triple (Through.start w (i/3)) (N := i)).transfer
    (window_agreement w 0 i hw)
  have vc : Van (2*d+m+1) (auxC w - A w^3) := ht.unique hs
  have va : Van d (A w) := ha.ge
  exact vc.add ((va.pow 5).lower (by omega))

end WittCarryAtlas.Transport
