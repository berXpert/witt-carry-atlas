import WittCarryAtlas.Ternary.OpposedPrecision

/-! # Evaluating the two labels at a moving Frobenius scale -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)


/-- Each additional power of z strips a digit of the Frobenius scale. -/
def realize (Y Z : 𝒫) : ℕ → 𝒫 → 𝒫 → 𝒫
  | 0,g,f => C (g.coeff 0)*Y^4 + C (f.coeff 0)*Z
  | n+1,g,f =>
    C (g.coeff 0)*Y^(4*3^(n+1)) + C (f.coeff 0)*Z^(3^(n+1)) +
      Y^(10*3^n) * realize Y Z n g.divX f.divX

variable {Y Z g f : 𝒫} {n j r m : ℕ} {a y z : 𝔽}

theorem realize_zero (Y Z : 𝒫) (n : ℕ) : realize Y Z n 0 0 = 0 := by
  induction n <;> simp_all [realize]

theorem realize_const (Y Z : 𝒫) (n : ℕ) (u t : 𝔽) :
    realize Y Z n (C u) (C t) = C u*Y^(4*3^n) + C t*Z^(3^n) := by
  cases n <;> simp [realize, realize_zero]

theorem realize_add (Y Z : 𝒫) (n : ℕ) (g f p q : 𝒫) :
    realize Y Z n (g+p) (f+q) = realize Y Z n g f + realize Y Z n p q := by
  induction n generalizing g f p q with
  | zero => simp only [realize, coeff_add, map_add]; ring
  | succ n ih => simp only [realize, coeff_add, map_add, divX_add, ih]; ring

theorem realize_scale (Y Z : 𝒫) (n : ℕ) (b : 𝔽) (g f : 𝒫) :
    realize Y Z n (C b*g) (C b*f) = C b * realize Y Z n g f := by
  induction n generalizing g f with
  | zero => simp only [realize, coeff_C_mul, map_mul]; ring
  | succ n ih => simp only [realize, coeff_C_mul, map_mul, divX_C_mul, ih]; ring

theorem realize_sub (Y Z : 𝒫) (n : ℕ) (g f p q : 𝒫) :
    realize Y Z n (g-p) (f-q) = realize Y Z n g f - realize Y Z n p q := by
  simpa [sub_eq_add_neg] using (realize_add Y Z n g f (C (-1)*p) (C (-1)*q)).trans
    (congrArg (realize Y Z n g f + ·) (realize_scale Y Z n (-1) p q))

theorem realize_shift (Y Z : 𝒫) (n : ℕ) (g f : 𝒫) :
    realize Y Z (n+1) (X*g) (X*f) = Y^(10*3^n) * realize Y Z n g f := by
  have he (p : 𝒫) : (X*p).divX = p := by ext; rw [coeff_divX, coeff_X_mul]
  simp [realize, he]

theorem realize_cube (Y Z : 𝒫) (hg : g.natDegree ≤ n) (hf : f.natDegree ≤ n) :
    realize Y Z (n+1) g f = (realize Y Z n g f)^3 := by
  induction n generalizing g f with
  | zero =>
    have he (p : 𝒫) (h : p.natDegree ≤ 0) : p.divX = 0 := by
      ext i
      rw [coeff_divX, natDegree_le_iff_coeff_eq_zero.mp h _ (by omega), coeff_zero]
    rw [realize.eq_2, he g hg, he f hf, realize_zero, mul_zero, add_zero, realize.eq_1, add_pow_char,
      mul_pow, mul_pow, cube_const, cube_const, ← pow_mul]; rfl
  | succ n ih =>
    have ht := ih (g := g.divX) (f := f.divX)
      (by rw [natDegree_divX_eq_natDegree_tsub_one]; omega)
      (by rw [natDegree_divX_eq_natDegree_tsub_one]; omega)
    rw [realize.eq_2, ht, realize.eq_2, add_pow_char, add_pow_char,
      mul_pow, mul_pow, mul_pow, cube_const, cube_const, ← pow_mul, ← pow_mul, ← pow_mul]
    simp only [pow_succ 3, mul_assoc]

theorem realize_bound (hy : Van Y (2*m)) (hz : Van Z (9*m)) (n : ℕ) (g f : 𝒫) :
    Van (realize Y Z n g f) (8*3^n*m) := by
  induction n generalizing g f with
  | zero =>
    rw [realize]
    exact ((hy.pow 4).left _ |>.cut (by omega)).add ((hz.left _).cut (by omega))
  | succ n ih =>
    rw [realize, pow_succ]
    apply Van.add
    · apply Van.add
      · exact ((hy.pow _).left _).cut (by ring_nf; omega)
      · exact ((hz.pow _).left _).cut (by ring_nf; omega)
    · exact ((hy.pow _).mul (ih _ _)).cut (by ring_nf; omega)

/-- The U monomial at each level precedes T. Both precede the next U. -/
theorem realize_first (hy : First Y (2*m) y) (hz : First Z (9*m) z) (hm : 0 < m)
    (hs : selected g f j r a) (hj : j ≤ n) :
    ∃ d, First (realize Y Z n g f) d (if r = 1 then a else a*z) ∧
      d + (if r = 1 then 2 else 1)*3^(n-j)*m = 10*3^n*m := by
  induction n generalizing j g f with
  | zero =>
    have he : j = 0 := by omega
    subst j
    rw [realize]
    obtain ⟨ha,_,⟨rfl,h⟩|⟨rfl,h,h'⟩⟩ := hs
    · rw [h, if_pos rfl]
      have ht := (hy.pow 4).scale ha
      rw [show y^4 = 1 by rw [show 4 = 2*2 by decide, pow_mul, unit_sq hy.2.2, one_pow], mul_one] at ht
      exact ⟨_,ht.congr (by simpa using hz.1.left (C (f.coeff 0))) (by omega), by simp; omega⟩
    · rw [h,h',map_zero,zero_mul,zero_add,if_neg (by decide)]
      exact ⟨_, hz.scale ha, by simp; omega⟩
  | succ n ih =>
    cases j with
    | zero =>
      rw [realize]
      have hu := hy.pow (4*3^(n+1))
      have ht := hz.pow (3^(n+1))
      rw [show y^(4*3^(n+1)) = 1 by
        rw [pow_mul, show 4 = 2*2 by decide, pow_mul, unit_sq hy.2.2, one_pow, one_pow]] at hu
      have hz3 (t : ℕ) : z^(3^t) = z := by
        induction t with
        | zero => simp
        | succ t it => rw [pow_succ, pow_mul, it, (show ∀ b : 𝔽, b^3 = b by decide) z]
      rw [hz3] at ht
      have he := (hy.1.pow (10*3^n)).mul (realize_bound hy.1 hz.1 n g.divX f.divX)
      have hp : 0 < 3^n * m := by positivity
      obtain ⟨ha,_,⟨rfl,h⟩|⟨rfl,h,h'⟩⟩ := hs
      · rw [h,if_pos rfl]
        have hu' := hu.scale ha
        rw [mul_one] at hu'
        refine ⟨_,hu'.congr ?_ (m := 9*3^(n+1)*m) ?_, ?_⟩
        · rw [add_assoc, add_sub_cancel_left]
          exact ((ht.1.left _).cut (by ring_nf; omega)).add (he.cut (by ring_nf; omega))
        · simp only [pow_succ 3]; ring_nf at hp ⊢; omega
        · simp; ring
      · rw [h,h',map_zero,zero_mul,zero_add,if_neg (by decide)]
        refine ⟨_,(ht.scale ha).congr ?_ (m := 28*3^n*m) ?_, ?_⟩
        · rw [add_sub_cancel_left]; exact he.cut (by ring_nf; omega)
        · simp only [pow_succ 3]; ring_nf at hp ⊢; omega
        · simp; ring
    | succ j =>
      obtain ⟨hg,hf⟩ := hs.2.1 0 (by omega)
      have hs' : selected g.divX f.divX j r a := by
        simp only [selected, coeff_divX]
        exact ⟨hs.1, fun i hi => hs.2.1 _ (by omega),hs.2.2⟩
      obtain ⟨d,hd,he⟩ := ih hs' (by omega)
      rw [realize, hg,hf,map_zero,zero_mul,zero_mul,add_zero,zero_add]
      have h := (hy.pow (10*3^n)).mul hd
      rw [show y^(10*3^n) = 1 by
        rw [pow_mul, show 10 = 2*5 by decide, pow_mul, unit_sq hy.2.2, one_pow, one_pow], one_mul] at h
      refine ⟨_,h,?_⟩
      rw [Nat.succ_sub_succ_eq_sub, add_assoc, he]; ring

end WittCarryAtlas.Ternary
