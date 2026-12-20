import WittCarryAtlas.Ternary.TriplingEndpoints

/-! # Exact first disagreements of the tripling comparison -/
noncomputable section
open Polynomial Finset

namespace WittCarryAtlas.Ternary
open Witt
local notation "R" => integralAt 3
local notation "Z" => negligible 3
variable {B D k j : ℕ} {b : ℤ}

private def entry (j k : ℕ) (b : ℤ) : ℚ :=
  (b : ℚ)^(k-1)/k * ((Nat.fast_choose (3^(j+1)-1) (k-1) : ℚ) -
    Nat.fast_choose (3^j-1) (k-1))

private theorem assemble {K : ℕ} {c : ℚ} (hb : b = 1 ∨ b = -1)
    (hl : 3*K ≤ 9*3^j) (hK : 0 < K)
    (h : ∀ k, 0 < k → k ≤ K →
      (triplingDelta j b).coeff (3*k) - (if k = K then c else 0) ∈ Z) :
    AgreeThrough 3 (3*K) (triplingDelta j b) (C c*X^(3*K)) := by
  intro i hi
  rw [coeff_C_mul_X_pow]
  by_cases ht : i = 0
  · subst i
    rw [if_neg (by omega),triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3)]
    simp [scalarD_constant]
  by_cases hm : 3 ∣ i
  · obtain ⟨k,rfl⟩ := hm
    simp only [show 3*k = 3*K ↔ k = K by omega]
    exact h k (by omega) (by omega)
  rw [if_neg (by omega),sub_zero]
  exact tripling_off hb hm (hi.trans hl)

private theorem base {K : ℕ} {c : ℚ} (hb : b = 1 ∨ b = -1)
    (hl : 3*K ≤ 9*3^j) (hK : 0 < K)
    (h : ∀ i : Fin K, ¬3 ∣ ((entry (j+2) (3*(i.val+1)) b - entry j (i.val+1) b -
      (if i.val+1 = K then c else 0))/3).den) :
    AgreeThrough 3 (3*K) (triplingDelta j b) (C c*X^(3*K)) := by
  apply assemble hb hl hK
  intro k hk ht
  rw [triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3),if_pos (dvd_mul_right _ _),
    Nat.mul_div_cancel_left _ (by decide),scalarD_coeff_choose hb _ (by omega),
    scalarD_coeff_choose hb _ hk,Nat.choose_eq_fast_choose]
  specialize h ⟨k-1,by omega⟩
  dsimp only at h
  rw [Nat.sub_add_cancel hk] at h
  generalize hx : entry (j+2) (3*k) b - entry j k b - (if k = K then c else 0) = x at h
  change entry (j+2) (3*k) b - entry j k b - (if k = K then c else 0) ∈ Z
  rw [hx]
  exact negligible_iff_multiple.mpr ⟨x/3,⟨_,h,_,Rat.mul_den_eq_num _⟩,by push_cast; ring⟩

private theorem standard {K : ℕ} {c : ℚ} (hb : b = 1 ∨ b = -1) (hl : K ≤ 3^j)
    (ho : Odd K) (h : ∀ k, 0 < k → k ≤ K →
      productDelta (3^j) k / k - (if k = K then c else 0) ∈ Z) :
    AgreeThrough 3 (3*K) (triplingDelta j b) (C c*X^(3*K)) := by
  have hp := Nat.odd_iff.mp ho
  apply assemble hb (by omega) (by omega)
  intro k hk ht
  have h1 := tripling_multiple hb hk (ht.trans hl)
  have h2 := negligible_mul_integralAt (h k hk ht) ((R).pow_mem ((R).neg_mem (intCast_mem _ b)) (k-1))
  convert (Z).add_mem h1 h2 using 1
  split
  · rename_i he; subst k
    have he : (-(b : ℚ))^(K-1) = 1 := by
      rcases hb with rfl|rfl
      · rw [Int.cast_one,(show Even (K-1) from Nat.even_iff.mpr (by omega)).neg_one_pow]
      · simp
    rw [he]; ring
  · ring

private theorem power_shape {c : ℕ} (hb : b = 1 ∨ b = -1)
    (hB : ∃ a : ℕ, B = 3^a) (hD : 3 ∣ D) (he : D^2 = c*B)
    (hj : 3^j = D*B) {x : ℚ} (hx : 8*(c : ℚ)/3-x ∈ Z) :
    AgreeThrough 3 (3*(3*B)) (triplingDelta j b) (C x*X^(3*(3*B))) := by
  have hh : 0 < D*B := by rw [← hj]; positivity
  have hl : 3 ≤ D := Nat.le_of_dvd (Nat.pos_of_mul_pos_right hh) hD
  have ho : Odd B := by obtain ⟨a,rfl⟩ := hB; exact (show Odd (3 : ℕ) by decide).pow
  apply standard hb (by rw [hj]; exact Nat.mul_le_mul_right _ hl)
    ((show Odd (3 : ℕ) by decide).mul ho)
  intro k hk ht
  rw [hj]
  have h := productDelta_power hB hk ht hD he
  split_ifs at h ⊢
  · simpa only [sub_add_sub_cancel] using (Z).add_mem h hx
  · exact h

set_option maxRecDepth 4096 in
set_option maxHeartbeats 800000 in
theorem tripling_zero (hb : b = 1 ∨ b = -1) (m : ℕ) :
    AgreeThrough 3 (9*9^m) (triplingDelta (3*m) b) (C (-1/3)*X^(9*9^m)) := by
  by_cases hm : m = 0
  · subst m
    apply base (K := 3) hb (by decide) (by decide)
    rcases hb with rfl|rfl <;> decide +kernel
  have hB : 9^m = 3^(2*m) := by rw [pow_mul]; rfl
  rw [show 9*9^m = 3*(3*9^m) by ring]
  apply power_shape (D := 3^m) (c := 1) hb ⟨_,hB⟩ (dvd_pow_self _ hm)
  · rw [one_mul,hB,mul_comm 2,pow_mul]
  · rw [hB,← pow_add]; congr 1; omega
  · exact ⟨1,by decide,1,by norm_num⟩

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
theorem tripling_one (hb : b = 1 ∨ b = -1) (m : ℕ) :
    AgreeThrough 3 (21*9^m) (triplingDelta (3*m+1) b) (C (-1)*X^(21*9^m)) := by
  by_cases hm : m = 0
  · subst m
    apply base (K := 7) hb (by decide) (by decide)
    rcases hb with rfl|rfl <;> decide +kernel
  have he : 9^m = (3^m)^2 := by rw [← pow_mul,mul_comm,pow_mul]; rfl
  have hj : 3^(3*m+1) = 3^m*(3*(3^m)^2) := by
    rw [pow_succ',show 3*m = m+m+m by omega,pow_add,pow_add]; ring
  rw [he,show 21*(3^m)^2 = 3*(7*(3^m)^2) by ring]
  have hl : 7 ≤ 3^m*3 := by have := Nat.le_of_dvd (by positivity) (dvd_pow_self 3 hm); omega
  have ho : Odd (3^m) := (show Odd (3 : ℕ) by decide).pow
  apply standard hb (by rw [hj,← mul_assoc]; exact Nat.mul_le_mul_right _ hl)
    ((show Odd (7 : ℕ) by decide).mul (ho.pow))
  intro k hk ht
  rw [hj]
  have h := productDelta_middle (dvd_pow_self _ hm) ⟨m,rfl⟩ hk ht
  split_ifs at h ⊢
  · have hx : (8/7 : ℚ)- -1 ∈ Z := ⟨7,by decide,5,by norm_num⟩
    simpa only [sub_add_sub_cancel] using (Z).add_mem h hx
  · exact h

theorem tripling_two (hb : b = 1 ∨ b = -1) (m : ℕ) :
    AgreeThrough 3 (27*9^m) (triplingDelta (3*m+2) b) (C (-1)*X^(27*9^m)) := by
  have hB : 3*9^m = 3^(2*m+1) := by rw [pow_succ',pow_mul]; rfl
  rw [show 27*9^m = 3*(3*(3*9^m)) by ring]
  apply power_shape (D := 3^(m+1)) (c := 3) hb ⟨_,hB⟩ (dvd_pow_self _ (by omega))
  · rw [hB,← pow_mul,← pow_succ']; congr 1; omega
  · rw [hB,← pow_add]; congr 1; omega
  · exact ⟨1,by decide,3,by norm_num⟩


def triplingLimit : ℕ → ℕ
  | 0 => 9
  | 1 => 21
  | 2 => 27
  | j+3 => 9*triplingLimit j

theorem tripling_limits (m : ℕ) :
    triplingLimit (3*m) = 9*9^m ∧ triplingLimit (3*m+1) = 21*9^m ∧
    triplingLimit (3*m+2) = 27*9^m := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [Nat.mul_succ,show 3*m+3+1 = 3*m+1+3 by omega,show 3*m+3+2 = 3*m+2+3 by omega,
      triplingLimit,triplingLimit,triplingLimit,ih.1,ih.2.1,ih.2.2,pow_succ]
    exact ⟨by ring,by ring,by ring⟩

theorem tripling_sharp (hb : b = 1 ∨ b = -1) (j : ℕ) :
    let c : ℚ := if j%3 = 0 then -1/3 else -1
    AgreeThrough 3 (triplingLimit j) (triplingDelta j b) (C c*X^triplingLimit j) ∧
    (triplingDelta j b).coeff (triplingLimit j) ∉ Z := by
  intro c
  have hh : AgreeThrough 3 (triplingLimit j) (triplingDelta j b) (C c*X^triplingLimit j) := by
    unfold c
    generalize hm : j/3 = m
    rcases (show j = 3*m ∨ j = 3*m+1 ∨ j = 3*m+2 by omega) with rfl|rfl|rfl
    · rw [(tripling_limits m).1,if_pos (by omega)]; exact tripling_zero hb m
    · rw [(tripling_limits m).2.1,if_neg (by omega)]; exact tripling_one hb m
    · rw [(tripling_limits m).2.2,if_neg (by omega)]; exact tripling_two hb m
  refine ⟨hh,fun hc => ?_⟩
  have ht := hh _ le_rfl
  rw [coeff_C_mul_X_pow,if_pos rfl] at ht
  have hn := (Z).sub_mem hc ht
  rw [sub_sub_cancel] at hn
  have h1 : (-1 : ℚ) ∉ Z := by rw [← show ((-1 : ℤ) : ℚ) = -1 by norm_num,negligible_int]; simp
  apply h1
  unfold c at hn
  split at hn
  · convert negligible_mul_integralAt hn (natCast_mem R 3) using 1; norm_num
  · exact hn

theorem tripling_spacing_bound (hj : 3 ≤ j) : 3*2^(j+1) < triplingLimit j := by
  induction j using Nat.strong_induction_on with
  | h j ih =>
    by_cases h : j < 6
    · interval_cases j <;> decide
    obtain ⟨i,rfl⟩ : ∃ i, j = i+3 := ⟨j-3,by omega⟩
    specialize ih i (by omega) (by omega)
    rw [triplingLimit,show i+3+1 = i+1+3 by omega,pow_add]
    omega

theorem tripling_parity_bound (k : ℕ) :
    9*3^k ≤ triplingLimit (2*k) ∧ 18*3^k ≤ triplingLimit (2*k+1) := by
  induction k using Nat.strong_induction_on with
  | h k ih =>
    by_cases h : k < 3
    · interval_cases k <;> decide
    obtain ⟨i,rfl⟩ : ∃ i, k = i+3 := ⟨k-3,by omega⟩
    specialize ih i (by omega)
    rw [show 2*(i+3) = 2*i+3+3 by omega,show 2*i+3+3+1 = 2*i+1+3+3 by omega,
      triplingLimit,triplingLimit,triplingLimit,triplingLimit,pow_add]
    omega

theorem scalar_tripling (hb : b = 1 ∨ b = -1) {N : ℕ} (h : N < triplingLimit j) :
    AgreeThrough 3 N (scalarD (j+2) b) (expand ℚ 3 (scalarD j b)) := by
  intro i hi
  have hh := (tripling_sharp hb j).1 i (hi.trans h.le)
  rwa [triplingDelta,coeff_sub,coeff_C_mul_X_pow,if_neg (by omega),sub_zero] at hh

theorem scalar_spacing (hb : b = 1 ∨ b = -1) (hj : 3 ≤ j) :
    AgreeThrough 3 (3*2^(j+1)) (scalarD (j+2) b) (expand ℚ 3 (scalarD j b)) :=
  scalar_tripling hb (tripling_spacing_bound hj)

theorem scalar_initial_two (hb : b = 1 ∨ b = -1) :
    AgreeThrough 3 12 (scalarD 4 b) (expand ℚ 3 (scalarD 2 b)) :=
  scalar_tripling hb (j := 2) (by decide)


theorem scalar_parity (hb : b = 1 ∨ b = -1) (k : ℕ) :
    AgreeThrough 3 (9*3^k-1) (scalarD (2*k+2) b) (expand ℚ 3 (scalarD (2*k) b)) ∧
    AgreeThrough 3 (18*3^k-1) (scalarD (2*k+1+2) b) (expand ℚ 3 (scalarD (2*k+1) b)) := by
  have := tripling_parity_bound k
  have : 0 < 3^k := by positivity
  exact ⟨scalar_tripling hb (by omega),scalar_tripling hb (by omega)⟩

theorem tripling_zero_digit (j : ℕ) {i : ℕ} (hi : i ≤ 3^(j+1)) :
    (triplingDelta j 0).coeff i = if i = 3^(j+1) then ((3 : ℚ)^j)⁻¹ else 0 := by
  have hp : 0 < 3^j := by positivity
  rw [triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3),scalarD_zero_digit,
    coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X_pow,if_neg (by
      rw [pow_succ,pow_succ,pow_succ]; rw [pow_succ] at hi; omega),
    if_neg (by rw [pow_succ,pow_succ]; rw [pow_succ] at hi; omega)]
  rw [pow_succ'] at hi ⊢
  split
  · rename_i h
    rw [scalarD_zero_digit,coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X_pow,
      if_neg (by rw [pow_succ]; omega)]
    split_ifs <;> first | omega | ring
  · split_ifs <;> first | omega | ring

theorem tripling_zero_digit_sharp (j : ℕ) :
    (triplingDelta j 0).coeff (3^(j+1)) ∉ Z := by
  rw [tripling_zero_digit j le_rfl,if_pos rfl]
  intro h
  have ht := negligible_mul_integralAt h ((R).pow_mem (natCast_mem R 3) j)
  push_cast at ht
  rw [inv_mul_cancel₀ (by positivity), ← Int.cast_one,negligible_int] at ht
  simp at ht

end WittCarryAtlas.Ternary
