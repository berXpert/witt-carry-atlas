import WittCarryAtlas.Ternary.OpposedPrecision

/-! # A two-index shift through the wider windows -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

def width (n : ℕ) := if n%2 = 1 then 6 else 5

def scalarHead (b : 𝔽) (j : ℕ) (x : 𝒫) :=
  C (if j%2 = 0 then b else -b) * x^H (j+1)

def delta (w : List 𝔽) (b : 𝔽) (j : ℕ) :=
  (scalarD j (digitLift b)).comp (rational (zeroLift (A w)))

variable {N j : ℕ} {b : 𝔽} {w : List 𝔽}

theorem scalar_head_window (hb : b ≠ 0)
    (hN : 4*N < width (j+1)*(W w*H (j+1))) :
    Through N (delta w b j) (scalarHead b j (A w)) := by
  let z := if j%2 = 0 then digitLift b else -digitLift b
  have he : (z : 𝔽) = if j%2 = 0 then b else -b := by simp [z, apply_ite Int.cast, cast_digitLift]
  suffices ∃ t, N < (t+1)*W w ∧ AgreeThrough 3 t (scalarD j (digitLift b))
      (C (z : ℚ) * X^H (j+1)) by
    obtain ⟨t,ht,h⟩ := this
    have hc := h.comp_zeroLift (u := A w) (run_law w).1 ht
    rw [mul_comp, C_comp, pow_comp, X_comp, show C (z : ℚ) * rational (zeroLift (A w)) ^ H (j+1) =
      rational (C z * zeroLift (A w) ^ H (j+1)) by simp [rational]] at hc
    have hh := (through_int _ _).transfer hc
    rw [map_mul, map_pow, reduce_zeroLift, reducePoly, coe_mapRingHom, map_C,
      Int.coe_castRingHom] at hh
    simp only [he] at hh
    exact hh
  unfold width at hN
  unfold z
  obtain ⟨s,hs⟩ : ∃ s, j = 2*s ∨ j = 2*s+1 := ⟨j/2,by omega⟩
  have hq : 0 < 3^s := by positivity
  rcases hs with rfl|rfl
  · rw [if_pos (by omega), H_odd] at hN
    rw [if_pos (by omega), H_odd]
    refine ⟨_,?_,scalarD_even_window (digitLift_sign hb) s⟩
    rw [Nat.sub_add_cancel (by omega)]
    ring_nf at hN ⊢
    omega
  · rw [if_neg (by omega), H_even] at hN
    rw [if_neg (by omega), Int.cast_neg, H_even]
    refine ⟨_,?_,scalarD_odd_window (digitLift_sign hb) s⟩
    rw [Nat.sub_add_cancel (by omega)]
    ring_nf at hN ⊢
    omega

theorem width_split (r s : ℕ) (hs : 0 < s) :
    width (r+s)*H (r+s) ≤ width s*(H r*H s) := by
  have he := (H_split r s).1
  unfold width
  by_cases h : r = 0
  · simp [h,H]
  by_cases hh : r%2 = 1 ∧ s%2 = 1
  · rw [if_pos hh.2]; split <;> omega
  have ht := H_split_cost r s (by omega) hs hh
  split <;> split <;> omega

theorem H_shift {n : ℕ} (hn : 0 < n) : H (n+2) = 3 * H n := by
  cases n with
  | zero => contradiction
  | succ n => rw [H]

/-- No cubing of unrestricted rational representatives. -/
def CubeLink (N : ℕ) (f g : ℚ[X]) :=
  ∃ x : 𝒫, Through (N/3) f x ∧ Through N g (x^3)

theorem link_append (hb : b ≠ 0)
    (hN : 4*N < 3*(width (j+1)*(W w*H (j+1))))
    (h : CubeLink N (wordGhost w (j+1)) (wordGhost w (j+1+2))) :
    CubeLink N (wordGhost (w++[b]) j) (wordGhost (w++[b]) (j+2)) := by
  obtain ⟨x,hx,hy⟩ := h
  have ht := scalar_head_window (w := w) (j := j) hb (N := N/3) (by omega)
  have hu := scalar_head_window (w := w) (j := j+2) hb (N := N) (by
    rw [show j+2+1 = j+1+2 by omega, H_shift (by omega),
      show width (j+1+2) = width (j+1) by simp [width]]
    rw [mul_left_comm (W w) 3, mul_left_comm (width _) 3]
    exact hN)
  refine ⟨x - scalarHead b j (A w), (hx.sub ht).transfer (wordGhost_append _ _ _ _), ?_⟩
  rw [sub_pow_char, show scalarHead b j (A w)^3 = scalarHead b (j+2) (A w) by
    rw [scalarHead, scalarHead, mul_pow, cube_const, ← pow_mul,
      show j+2+1 = j+1+2 by omega, H_shift (by omega), mul_comm (H _)]
    simp]
  exact (hy.sub hu).transfer (wordGhost_append _ _ _ _)

theorem link_start (l : List (List 𝔽)) (hv : validBlocks l) (hj : 0 < j)
    (hN : 4*N < 3*(width j*(W (baseWord l)*H j))) :
    CubeLink N (wordGhost (baseWord l) j) (wordGhost (baseWord l) (j+2)) := by
  have h6 : width j ≤ 6 := by unfold width; split <;> decide
  have hn := Nat.mul_le_mul_right (W (baseWord l)*H j) h6
  have h1 : 2*(N/3) < 3*(W (baseWord l)*H j) := by omega
  have h2 : 2*N < 3*(W (baseWord l)*H (j+2)) := by
    rw [H_shift hj, mul_left_comm (W _) 3]; omega
  cases l with
  | nil =>
    rw [show W (baseWord []) = 1 by rfl, one_mul] at h1 h2
    exact ⟨0,ghost_empty_gap hj h1,by rw [zero_pow (by decide : 3 ≠ 0)]; exact ghost_empty_gap (by omega) h2⟩
  | cons S l =>
    have hs := hv S (by simp)
    rw [baseWord, W_zero] at h1 h2
    rw [baseWord]
    let w := baseWord l ++ S
    suffices CubeLink N (wordGhost w (j+1)) (wordGhost w (j+2+1)) by
      obtain ⟨x,hx,hy⟩ := this
      exact ⟨x,hx.transfer (ghost_after_zero _ hj h1),
        hy.transfer (ghost_after_zero _ (by omega) h2)⟩
    have he : activeRun w = S := by
      unfold w; rw [ (scan_run _ _ hs).2, base_boundary, List.nil_append]
    by_cases hp : posEven S.length ∧ posEven j
    · have hf := H_gap_pair hp.1 hp.2
      rw [W_run _ _ (base_boundary _) hs, mul_assoc (W _)] at h1 h2
      have hh := congrArg (W (baseWord l) * ·) hf
      dsimp at hh
      rw [mul_left_comm _ 8, mul_left_comm _ 9] at hh
      unfold posEven at hp
      let m := S.length+(j+1)
      have h3 : 3*N < 4*(W (baseWord l)*H (m+2)) := by
        rw [H_shift (show 0 < m by unfold m; omega), mul_left_comm (W _) 3]
        unfold m
        rw [← add_assoc]
        rw [base_weight _ hs, mul_assoc (W _)] at hn
        rw [base_weight _ hs, mul_assoc (W _)] at hN
        omega
      have h4 : 3*(N/3) < 4*(W (baseWord l)*H m) := by
        rw [H_shift (show 0 < m by unfold m; omega), mul_left_comm (W _) 3] at h3
        omega
      have ha := ghost_odd_window (base_boundary l) S (List.ne_nil_of_length_pos hp.1.1)
        hs (j := j+1) (by omega) h4
      have hb := ghost_odd_window (base_boundary l) S (List.ne_nil_of_length_pos hp.1.1)
        hs (j := j+2+1) (by omega) (N := N) (by rw [show S.length+(j+2+1) = m+2 by unfold m; omega]; exact h3)
      refine ⟨_,ha,?_⟩
      rw [mul_pow, cube_const, ← pow_mul, mul_comm (H _), ← H_shift (by omega),
        show S.length+(j+1)+2 = S.length+(j+2+1) by omega]
      exact hb
    · refine ⟨0,ghost_shift_gap w j (by rwa [he]) h1,?_⟩
      rw [zero_pow (by decide : 3 ≠ 0)]
      exact ghost_shift_gap w (j+2) (by rw [he]; unfold posEven at *; omega) h2


theorem link_run {l : List (List 𝔽)} (hv : validBlocks l) (R : List 𝔽) (hu : 0 ∉ R)
    (hp : 0 < R.length+j)
    (hN : 4*N < 3*(width (R.length+j)*(W (baseWord l)*H (R.length+j)))) :
    CubeLink N (wordGhost (baseWord l ++ R) j) (wordGhost (baseWord l ++ R) (j+2)) := by
  induction R using List.reverseRec generalizing j with
  | nil => simp only [List.append_nil, List.length_nil, zero_add] at *; exact link_start l hv hp hN
  | append_singleton R a ih =>
    simp only [List.mem_append, List.mem_singleton, not_or] at hu
    rw [List.length_append, List.length_singleton, add_assoc, add_comm 1 j] at hN hp
    rw [← List.append_assoc]
    apply link_append (Ne.symm hu.2) _ (ih hu.1 hp hN)
    rw [W_run _ _ (base_boundary _) hu.1, mul_assoc (W _), mul_left_comm (width _) (W _)]
    rw [mul_left_comm (width _) (W _)] at hN
    exact hN.trans_le (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (width_split _ _ (by omega))))

theorem ghost_two {l : List (List 𝔽)} (hv : validBlocks l) (R : List 𝔽)
    (hu : 0 ∉ R) (hr : 0 < R.length)
    (hN : 4*N < 3*(width R.length * W (baseWord l ++ R))) :
    Through N (wordGhost (baseWord l ++ R) 2) (A (baseWord l ++ R)^3) := by
  rw [W_run _ _ (base_boundary _) hu] at hN
  obtain ⟨x,hx,hy⟩ := link_run hv R hu (j := 0) hr hN
  have he := hx.unique (Through.start _ _)
  exact hy.change fun i hi => he.cube.eq i (by omega)

theorem append_two_window {l : List (List 𝔽)} (hv : validBlocks l) (R : List 𝔽)
    (hu : 0 ∉ R) (hr : 0 < R.length) {c : 𝔽} (hb : b ≠ 0) (hc : c ≠ 0)
    (hN : 4*N < 3*(width R.length * W (baseWord l ++ R))) :
    let w := baseWord l ++ R
    ∀ i ≤ N, (A (w ++ [b,c])).coeff i =
      (A w^3 + C b*A w^4 - C c*A (w++[b])^2).coeff i := by
  let w := baseWord l ++ R
  have ht := ghost_two hv R hu hr hN
  have h₁ : 4*N < 5*(W w*4) := by unfold w; unfold width at hN; split at hN <;> omega
  have h₂ : 4*N < 6*(W (w++[b])*2) := by
    unfold w
    rw [List.append_assoc, W_run _ _ (base_boundary _) (by simp [hu,Ne.symm hb]),
      List.length_append, List.length_singleton]
    rw [W_run _ _ (base_boundary _) hu] at hN
    have hh := Nat.mul_le_mul_left (W (baseWord l)) (H_step_cost R.length)
    rw [mul_left_comm _ 3, mul_left_comm _ 2] at hh
    unfold width at hN; split at hN <;> omega
  have h := (ht.sub (scalar_head_window (w := w) (j := 1) hb h₁)).transfer
    (wordGhost_append w b 1 N)
  have hh := (h.sub (scalar_head_window (w := w++[b]) (j := 0) hc h₂)).transfer
    (wordGhost_append _ _ 0 N)
  simpa [scalarHead, H, w] using hh.head

end WittCarryAtlas.Ternary
