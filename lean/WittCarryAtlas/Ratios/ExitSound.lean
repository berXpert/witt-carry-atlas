import WittCarryAtlas.Ratios.Routes

/-! # Divisibility without modular enumeration and strict descent -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

variable {A B D : ℤ}

theorem residue_test :
    (∀ a b : ℤ, a % 8 = 4 → ¬2 ∣ b → D ∣ A*b+B*a) ↔
    D ∣ A+4*B ∧ D ∣ 8*B := by
  constructor
  · intro ht
    have h₁ := ht 4 1 (by decide) (by decide)
    have h₂ := ht 12 1 (by decide) (by decide)
    constructor
    · rw [show A+4*B = A*1+B*4 by ring]; exact h₁
    · rw [show 8*B = (A*1+B*12)-(A*1+B*4) by ring]; exact dvd_sub h₂ h₁
  · rintro ⟨hc,hd⟩ a b ha hb
    obtain ⟨k,hk⟩ : (8:ℤ) ∣ a-4*b := by omega
    rw [show A*b+B*a = (A+4*B)*b+(8*B)*k by rw [show a = 8*k+4*b by omega]; ring]
    exact dvd_add (dvd_mul_of_dvd_left hc _) (dvd_mul_of_dvd_left hd _)

theorem smaller_exit (ih : Smaller P b) (hd : D = 32 ∨ D = 64)
    (hn : D ∣ a) (hl : 0 < a) (hu : a < D*b) (z : ℤ) : ¬Bad P (frac z a) := by
  obtain ⟨c,hc⟩ := hn
  rcases hd with rfl|rfl
  · rw [show a = c*2^5 by omega]
    exact ih c (by omega) (by omega) 5 z
  · rw [show a = c*2^6 by omega]
    exact ih c (by omega) (by omega) 6 z

theorem row_excludes {w : List Bool} {r : Route} (hp : Closed P) (hb : 0 < b)
    (ho : ¬2 ∣ b) (ih : Smaller P b) (ha : S P b 4 a) (ht : valid (w,r,A,B,D))
    (hl : val (lo w) ≤ frac a b) (hu : frac a b ≤ val (hi w)) : False := by
  obtain ⟨hy,hx,hz⟩ := valid_window hp ha.1 ht hl hu
  simp only [valid,Bool.and_eq_true,decide_eq_true_eq] at ht
  obtain ⟨⟨_,_,_,hd,h₁,h₂⟩,_⟩ := ht
  have hn := residue_test.mpr ⟨h₁,h₂⟩ a b (four_residue hp hb ih ha) ho
  have hq : (0:ℚ) < b := by exact_mod_cast hb
  have he : (A:ℚ)+B*frac a b = frac (A*b+B*a) b := by
    unfold frac; push_cast; field_simp
  rw [he] at hx hz
  have h₃ : 0 < A*b+B*a := by
    have := (lt_div_iff₀ hq).mp hx
    rw [zero_mul] at this
    exact_mod_cast this
  have h₄ : A*b+B*a < D*b := by exact_mod_cast (div_lt_iff₀ hq).mp hz
  have h₅ := (frac_bounds hb ha.1).1
  rw [value_frac (by omega : 0 < a),frac,div_div_eq_mul_div,
    show (27:ℚ)*a = ↑(27*a : ℤ) by push_cast; rfl] at hy
  exact smaller_exit ih hd hn h₃ h₄ (27*a) hy


/-- The smaller per-step check also recovers all of the manuscript guards. -/
theorem route_guards (ha : allowed e h) (hc : Central (back e h x)) :
    4 < x ∧ x < 6 ∧ (if e then 16 < 3*x else 3*x < 16) ∧
    2 ≤ 2^h*((offset e : ℚ)-3*x) ∧ 2^h*((offset e : ℚ)-3*x) < 4 := by
  have ht := forward_bounds ha hc
  rw [inverse] at ht
  unfold Central back at hc
  exact ⟨ht.1,ht.2.1,ht.2.2,by linarith,by linarith⟩

end WittCarryAtlas.Ratios.Descent
