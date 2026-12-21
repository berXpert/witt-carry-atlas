import WittCarryAtlas.Ratios.Maxima

/-! # Reduction to two transitions without passing to cycles -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

def jump (e : Bool) (a b : ℤ) := if e then 6*a-28*b else 3*a-8*b
def pull (e : Bool) (x : ℚ) := if e then (x+28)/6 else (x+8)/3

theorem pull_jump (hb : 0 < b) (e : Bool) (a : ℤ) :
    pull e (frac (jump e a b) b) = frac a b := by
  cases e <;> simp only [pull,jump,frac,if_true,if_false,Bool.false_eq_true]
    <;> push_cast <;> field_simp <;> ring

theorem four_residue (hp : Closed P) (hb : 0 < b) (ih : Smaller P b)
    (ha : S P b 4 a) : a % 8 = 4 := by
  have h : ¬8 ∣ a := fun ht => eight_empty hp hb ih ⟨a,ha.1,ht⟩
  have := ha.2
  omega

theorem four_step (hp : Closed P) (hb : 0 < b) (ih : Smaller P b)
    (ha : S P b 4 a) : ∃ e, S P b 4 (jump e a b) := by
  obtain ⟨e,h,he,hy,_⟩ := ha.1.next hp
  rw [← num_step hb] at hy
  have hx : ¬8 ∣ num e h a b := fun hh => eight_empty hp hb ih ⟨_,hy,hh⟩
  have hd := ha.2
  match h with
  | 0 =>
    have he' : e = false := he.resolve_right (by decide)
    subst e
    rw [show num false 0 a b = jump false a b by norm_num [jump,num,offset]; ring] at hy
    exact ⟨false,hy,by simp [jump]; omega⟩
  | 1 =>
    cases e
    · norm_num [num,offset] at hx; omega
    · rw [show num true 1 a b = jump true a b by norm_num [jump,num,offset]; ring] at hy
      exact ⟨true,hy,by simp [jump]; omega⟩
  | k+2 =>
    have ht : 2 ∣ offset e*b-3*a := by cases e <;> norm_num [offset] <;> omega
    have hv := dvd_mul_of_dvd_right ht ((2:ℤ)^k)
    unfold num at hx
    rw [pow_add, mul_comm ((2:ℤ)^k),mul_assoc] at hx
    norm_num at hx
    omega

theorem four_top (hp : Closed P) (hb : 0 < b) (ih : Smaller P b)
    (hs : ∃ a, S P b 4 a) :
    (∃ a, S P b 4 a ∧ S P b 4 (jump true a b)) ∧
    ∀ z, S P b 4 z → frac z b ≤ 28/5 := by
  obtain ⟨a,ha,hm⟩ := maximum hb hs
  obtain ⟨e,he⟩ := four_step hp hb ih ha
  have ht := hm _ he
  have hl := (frac_bounds hb ha.1).1
  cases e
  · simp [jump] at ht; omega
  · refine ⟨⟨a,ha,he⟩,fun z hz => ?_⟩
    simp [jump] at ht
    have := hm z hz
    have hx : (5:ℚ)*z ≤ 28*b := by exact_mod_cast (show 5*z ≤ 28*b by omega)
    exact (div_le_iff₀ (by positivity : (0:ℚ) < b)).mpr (by linarith)

theorem base_induction (hp : Closed P)
    (close : ∀ b, 0 < b → ¬2 ∣ b → Smaller P b → (∃ a, S P b 4 a) → False)
    (b : ℤ) (hb : 0 < b) : Base P b := by
  suffices ∀ n : ℕ, ∀ z : ℤ, z.toNat = n → 0 < z → Base P z from this _ _ rfl hb
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro z hn hz
    have hs : Smaller P z := fun c hc hl => ih c.toNat (by omega) c rfl hc
    by_cases he : 2 ∣ z
    · obtain ⟨c,rfl⟩ := he
      intro i a
      rw [show 2*c*2^i = c*2^(i+1) by rw [pow_succ]; ring]
      exact hs c (by omega) (by omega) _ _
    intro i
    induction i with
    | zero =>
      rw [pow_zero,mul_one]
      exact fun a ha => close z hz he hs (four_exists hp hz ⟨a,ha⟩)
    | succ i hi =>
      rw [pow_succ,← mul_assoc]
      exact dyadic_step hp (by positivity) hi

end WittCarryAtlas.Ratios.Descent
