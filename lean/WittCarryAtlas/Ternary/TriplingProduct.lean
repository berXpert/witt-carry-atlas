import WittCarryAtlas.Ternary.ScalarBounds

/-! # A quadratic estimate after separating B and 2B -/
noncomputable section
open Polynomial Finset

namespace WittCarryAtlas.Ternary
open Witt
local notation "R" => integralAt 3
local notation "Z" => negligible 3
variable {B D k j : ℕ} {b : ℤ}

private theorem loc (x : ℕ) : (x : ℚ) ∈ R := natCast_mem _ _
private theorem half : (2 : ℚ)⁻¹ ∈ R := integralAt_inv (d := 2) (by decide)

private theorem linearProduct (s : Finset ℕ) (f : ℕ → ℚ) (d : ℚ) (hd : d ∈ R)
    (hf : ∀ i ∈ s, f i ∈ R) :
    ∃ z ∈ R, ∏ i ∈ s, (1-d*f i) = 1-d*(∑ i ∈ s, f i)+d^2*z := by
  induction s using Finset.induction_on with
  | empty => exact ⟨0,(R).zero_mem,by simp⟩
  | @insert i s hi ih =>
    have h := hf i (by simp)
    have ht : ∀ j ∈ s, f j ∈ R := fun j hj => hf j (mem_insert_of_mem hj)
    obtain ⟨z,hz,he⟩ := ih ht
    refine ⟨z+f i*((∑ j ∈ s, f j)-d*z),(R).add_mem hz
      ((R).mul_mem h ((R).sub_mem ((R).sum_mem ht) ((R).mul_mem hd hz))),?_⟩
    rw [prod_insert hi,sum_insert hi,he]; ring

private def rest (B k : ℕ) := ((Ico 1 k).erase B).erase (2*B)
private def part (B i : ℕ) : ℚ := B/(i : ℚ)/3

private theorem part_mem (hB : ∃ a : ℕ, B = 3^a) (hk : k ≤ 3*B)
    {i : ℕ} (hi : i ∈ rest B k) : part B i ∈ R := by
  simp [rest] at hi
  have hn : ¬ B ∣ i := by
    rintro ⟨t,ht⟩
    have hp : 0 < B := by omega
    have : t < 3 := (Nat.mul_lt_mul_left hp).mp (by omega)
    interval_cases t <;> omega
  obtain ⟨a,rfl⟩ := hB
  obtain ⟨x,hx,h⟩ := negligible_iff_multiple.mp (pow_div_negligible hn)
  unfold part
  rw [h]; norm_num; simpa using hx

/-- At 2B reflection cancels the ordinary linear term modulo three. -/
private theorem reflect_sum (hB : ∃ a : ℕ, B = 3^a) :
    (∑ i ∈ rest B (2*B),part B i) ∈ Z := by
  let s := rest B (2*B)
  have hm (i : ℕ) (hi : i ∈ s) : 2*B-i ∈ s := by
    simp [s,rest] at hi ⊢; omega
  have he : (∑ i ∈ s,part B (2*B-i)) = ∑ i ∈ s,part B i := by
    apply sum_bij (fun i _ => 2*B-i) hm
    · intro i hi j hj h; simp [s,rest] at hi hj; omega
    · intro i hi; exact ⟨_,hm i hi,by simp [s,rest] at hi; omega⟩
    · intros; rfl
  let f i := part B i * part B (2*B-i)
  have ht (i : ℕ) (hi : i ∈ s) : f i ∈ R :=
    (R).mul_mem (part_mem hB (by omega) hi) (part_mem hB (by omega) (hm i hi))
  refine negligible_iff_multiple.mpr ⟨_,(R).sum_mem ht,?_⟩
  have h : (∑ i ∈ s,part B i) + (∑ i ∈ s,part B (2*B-i)) = 6 * ∑ i ∈ s,f i := by
    rw [← sum_add_distrib,Finset.mul_sum]
    apply sum_congr rfl
    intro i hi
    simp [s,rest] at hi
    have hp : 0 < 2*B-i := by omega
    have h0 : 0 < i := by omega
    unfold f part
    field_simp
    rw [Nat.cast_sub (by omega : i ≤ 2*B)]
    push_cast; ring
  rw [he] at h
  change (∑ i ∈ s,part B i) = _
  push_cast
  linear_combination h/2

private def exceptional (B k : ℕ) (d : ℚ) :=
  (if B < k then 1-d else 1) * (if 2*B < k then 1-d/2 else 1)

private theorem split_product (hB : ∃ a : ℕ, B = 3^a) (hk : k ≤ 3*B) (a D : ℕ) :
    ∃ z ∈ R, scalarProduct (a*D*B) k = exceptional B k (a*(D : ℚ)) *
      (1 - (3*a*D : ℚ)*(∑ i ∈ rest B k, part B i) + (3*a*D : ℚ)^2*z) := by
  have hp : 0 < B := by obtain ⟨t,rfl⟩ := hB; positivity
  obtain ⟨z,hz,h⟩ := linearProduct (rest B k) (part B) (3*a*D)
    ((R).mul_mem ((R).mul_mem (loc 3) (loc a)) (loc D)) (fun _ => part_mem hB hk)
  refine ⟨z,hz,?_⟩
  rw [← h,scalarProduct,exceptional]
  let f (i : ℕ) := 1 - (↑(a*D*B : ℕ) : ℚ)/i
  have he (i : ℕ) : 1 - (3*a*D : ℚ)*part B i = f i := by unfold f part; push_cast; ring
  simp only [he]
  have hb : f B = 1 - (a : ℚ)*D := by unfold f; push_cast; field_simp
  have hb' : f (2*B) = 1 - (a : ℚ)*D/2 := by unfold f; push_cast; field_simp
  have h1 : B ∈ Ico 1 k ↔ B < k := by simp; omega
  have h2 : 2*B ∈ (Ico 1 k).erase B ↔ 2*B < k := by simp; omega
  change ∏ i ∈ Ico 1 k, f i = _
  unfold rest
  by_cases hB' : B < k
  · rw [← prod_erase_mul _ f (h1.mpr hB'),hb, if_pos hB']
    by_cases h2' : 2*B < k
    · rw [← prod_erase_mul _ f (h2.mpr h2'),hb', if_pos h2']; ring
    · rw [erase_eq_of_notMem (mt h2.mp h2'),if_neg h2']; ring
  · have h2' : ¬2*B < k := by omega
    rw [erase_eq_of_notMem (mt h2.mp h2'),erase_eq_of_notMem (mt h1.mp hB'),
      if_neg hB',if_neg h2']; ring


private def slope (B k : ℕ) : ℚ := if 2*B < k then 3/2 else if B < k then 1 else 0
private def quad (B k : ℕ) : ℚ := if 2*B < k then 1/2 else 0

private theorem product_jet (hB : ∃ a : ℕ, B = 3^a) (hk : k ≤ 3*B) (hD : 3 ∣ D)
    (a : ℕ) :
    let u := ∑ i ∈ rest B k, part B i
    let x := (a : ℚ)*D
    ∃ z ∈ R, scalarProduct (a*D*B) k = 1-x*(slope B k+3*u) +
      x^2*(quad B k+3*slope B k*u) + 9*x^2*z := by
  intro u x
  obtain ⟨z,hz,he⟩ := split_product hB hk a D
  have hu : u ∈ R := (R).sum_mem (fun _ => part_mem hB hk)
  have hx : x ∈ R := (R).mul_mem (loc a) (loc D)
  have hx3 : x/3 ∈ R := by
    unfold x
    obtain ⟨t,ht⟩ := hD
    rw [ht,Nat.cast_mul,Nat.cast_ofNat,show (a : ℚ)*(3*t)/3 = a*(t : ℚ) by ring]
    exact (R).mul_mem (loc a) (loc t)
  have hq : quad B k ∈ R := by unfold quad; split; simpa using half; exact (R).zero_mem
  have hf : exceptional B k x ∈ R := by
    unfold exceptional
    apply (R).mul_mem
    · split; exact (R).sub_mem (R).one_mem hx; exact (R).one_mem
    · split; rw [div_eq_mul_inv]; exact (R).sub_mem (R).one_mem ((R).mul_mem hx half)
      exact (R).one_mem
  refine ⟨exceptional B k x*z-x/3*quad B k*u,
    (R).sub_mem ((R).mul_mem hf hz) ((R).mul_mem ((R).mul_mem hx3 hq) hu),?_⟩
  rw [he, mul_assoc 3]
  change exceptional B k x * (1-3*x*u+(3*x)^2*z) = _
  unfold exceptional slope quad
  split_ifs <;> first | omega | ring

/-- The second divided difference, before the final division by k. -/
def productDelta (N k : ℕ) : ℚ :=
  (scalarProduct (9*N) k - 4*scalarProduct (3*N) k + 3*scalarProduct N k)/3

/-- The middle band can cost a factor of three. At exactly 2B reflection
restores it. No valuation of a sum is inferred from an individual summand. -/
theorem productDelta_bound (hB : ∃ a : ℕ, B = 3^a) (hk : k ≤ 3*B) (hD : 3 ∣ D) :
    ∃ z ∈ R, productDelta (D*B) k =
      (D : ℚ)^2*((if 2*B < k then 8 else 0) +
        (if B < k ∧ k < 2*B then 3 else 9)*z) := by
  let u := ∑ i ∈ rest B k, part B i
  have hu : u ∈ R := (R).sum_mem (fun _ => part_mem hB hk)
  obtain ⟨a,ha,h1⟩ := product_jet hB hk hD 1
  obtain ⟨b,hb,h3⟩ := product_jet hB hk hD 3
  obtain ⟨c,hc,h9⟩ := product_jet hB hk hD 9
  let z := 27*c-12*b+a
  have hz : z ∈ R := (R).add_mem ((R).sub_mem ((R).mul_mem (loc 27) hc)
    ((R).mul_mem (loc 12) hb)) ha
  have he : productDelta (D*B) k =
      (D : ℚ)^2*(16*quad B k+48*slope B k*u+9*z) := by
    rw [productDelta, ← mul_assoc 9, ← mul_assoc 3, h9,h3]
    rw [one_mul] at h1
    rw [h1]
    unfold z u
    push_cast
    ring
  rw [he,slope,quad]
  by_cases h : 2*B < k
  · refine ⟨8*u+z,(R).add_mem ((R).mul_mem (loc 8) hu) hz,?_⟩
    rw [if_pos h,if_pos h,if_pos h,if_neg (by omega : ¬ (B < k ∧ k < 2*B))]; ring
  rw [if_neg h,if_neg h,if_neg h]
  by_cases hl : B < k
  · rw [if_pos hl]
    by_cases ht : k < 2*B
    · refine ⟨16*u+3*z,(R).add_mem ((R).mul_mem (loc 16) hu) ((R).mul_mem (loc 3) hz),?_⟩
      rw [if_pos ⟨hl,ht⟩]; ring
    · have hu' : u ∈ Z := by unfold u; rw [show k = 2*B by omega]; exact reflect_sum hB
      obtain ⟨v,hv,ev⟩ := negligible_iff_multiple.mp hu'
      refine ⟨16*v+z,(R).add_mem ((R).mul_mem (loc 16) hv) hz,?_⟩
      rw [if_neg (by omega : ¬ (B < k ∧ k < 2*B)),ev]; push_cast; ring
  · exact ⟨z,hz,by simp [hl]⟩

end WittCarryAtlas.Ternary
