import WittCarryAtlas.Ratios.Affine

/-! # Maxima at a fixed, possibly unreduced denominator -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

variable {t : ℤ}

def frac (a b : ℤ) : ℚ := (a : ℚ)/b
def S (P : ℚ → Prop) (b t a : ℤ) := Bad P (frac a b) ∧ t ∣ a
def num (e : Bool) (h : ℕ) (a b : ℤ) := 8*b-2^h*(offset e*b-3*a)

def Base (P : ℚ → Prop) (b : ℤ) :=
  ∀ (i : ℕ) (a : ℤ), ¬Bad P (frac a (b*2^i))

def Smaller (P : ℚ → Prop) (b : ℤ) :=
  ∀ c : ℤ, 0 < c → c < b → Base P c

theorem frac_bounds (hb : 0 < b) (ha : Bad P (frac a b)) : 4*b < a ∧ a ≤ 6*b := by
  have ht : (0:ℚ) < b := by exact_mod_cast hb
  exact ⟨by exact_mod_cast (lt_div_iff₀ ht).mp ha.1.1,
    by exact_mod_cast (div_le_iff₀ ht).mp ha.1.2⟩

theorem num_step (hb : 0 < b) (e : Bool) (h : ℕ) (a : ℤ) :
    frac (num e h a b) b = back e h (frac a b) := by
  unfold frac num back
  push_cast
  field_simp

theorem maximum (hb : 0 < b) (hs : ∃ a, S P b t a) :
    ∃ a, S P b t a ∧ ∀ z, S P b t z → z ≤ a :=
  Int.exists_greatest_of_bdd ⟨6*b,fun _ hz => (frac_bounds hb hz.1).2⟩ hs

theorem positive_step (hp : Closed P) (hb : 0 < b) (ht : t ∣ 8)
    (ha : S P b t a) (hm : ∀ z, S P b t z → z ≤ a) :
    Switch (frac a b) ∧ ∃ e h, Bad P (frac (num e (h+1) a b) b) := by
  obtain ⟨e,h,he,hy,hh⟩ := ha.1.next hp
  rw [← num_step hb] at hy
  cases h with
  | zero =>
    have : e = false := he.resolve_right (by decide)
    subst e
    have hd := ha.2
    have hn : num false 0 a b = 3*a-8*b := by norm_num [num,offset]; ring
    rw [hn] at hy
    have hx := hm _ ⟨hy,dvd_sub (dvd_mul_of_dvd_right hd _) (dvd_mul_of_dvd_left ht _)⟩
    have := (frac_bounds hb ha.1).1
    omega
  | succ h =>
    have := hh (Nat.succ_pos _)
    exact ⟨⟨by linarith,(ha.1.strict hp).2⟩,e,h,hy⟩

theorem eight_empty (hp : Closed P) (hb : 0 < b) (ih : Smaller P b) :
    ¬∃ a, S P b 8 a := by
  intro hs
  obtain ⟨a,ha,hm⟩ := maximum hb hs
  have ht := (positive_step hp hb (dvd_refl _) ha hm).1
  obtain ⟨hl,hu⟩ := frac_bounds hb ha.1
  obtain ⟨c,hc⟩ := ha.2
  have hx : 27/frac a b = frac (27*b) (c*2^3) := by
    rw [show c*2^3 = a by omega]
    unfold frac
    push_cast
    rw [div_div_eq_mul_div]
  exact ih c (by omega) (by omega) 3 _ (hx ▸ ha.1.swap hp ht)

theorem four_exists (hp : Closed P) (hb : 0 < b) (hs : ∃ a, Bad P (frac a b)) :
    ∃ a, S P b 4 a := by
  have h₂ : ∃ a, S P b 2 a := by
    obtain ⟨a,ha,hm⟩ := maximum hb (t := 1) (P := P)
      (by obtain ⟨z,hz⟩ := hs; exact ⟨z,hz,one_dvd _⟩)
    obtain ⟨e,h,hy⟩ := (positive_step hp hb (by decide) ha hm).2
    refine ⟨_,hy,?_⟩
    unfold num
    rw [pow_succ',mul_assoc]
    omega
  obtain ⟨a,ha,hm⟩ := maximum hb h₂
  obtain ⟨e,h,hy⟩ := (positive_step hp hb (by decide) ha hm).2
  refine ⟨_,hy,?_⟩
  have hd := ha.2
  have ht : 2 ∣ offset e*b-3*a := by cases e <;> norm_num [offset] <;> omega
  have hx := dvd_mul_of_dvd_right ht ((2:ℤ)^h)
  unfold num
  rw [pow_succ',mul_assoc]
  omega

theorem dyadic_step (hp : Closed P) (hb : 0 < b) (ih : ∀ a, ¬Bad P (frac a b)) :
    ∀ a, ¬Bad P (frac a (b*2)) := by
  intro a ha
  have ht : 0 < b*2 := by omega
  obtain ⟨z,hz,hm⟩ := maximum ht (t := 1) (P := P) ⟨a,ha,one_dvd _⟩
  obtain ⟨e,h,hy⟩ := (positive_step hp ht (by decide) hz hm).2
  let c := 8*b-2^h*(offset e*(b*2)-3*z)
  have he : num e (h+1) z (b*2) = c*2 := by unfold num c; rw [pow_succ]; ring
  rw [he,show frac (c*2) (b*2) = frac c b by unfold frac; push_cast; field_simp] at hy
  exact ih _ hy

end WittCarryAtlas.Ratios.Descent
