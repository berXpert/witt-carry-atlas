import WittCarryAtlas.Ternary.RowAgreement

/-! # Transport of discrepancy classes for one and two unit pairs

All precisions are exclusive. The scale is M = 3*m.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Transport18
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {p q r u v w : 𝒫} {n j m i : ℕ} {a b x z β : 𝔽}

/-- Equality of representatives modulo cubes and X^n. -/
def Rel (p q : 𝒫) (n : ℕ) := ∃ r : 𝒫, Van (p - q - r^3) n

theorem Rel.cut (h : Rel p q n) (hj : j ≤ n) : Rel p q j := by
  obtain ⟨r,hr⟩ := h
  exact ⟨r,hr.cut hj⟩

theorem Rel.refl (p : 𝒫) (n : ℕ) : Rel p p n :=
  ⟨0, by simpa using Van.zero n⟩

theorem Rel.trans (h : Rel p q n) (k : Rel q r n) : Rel p r n := by
  obtain ⟨u,hu⟩ := h
  obtain ⟨v,hv⟩ := k
  refine ⟨u+v, ?_⟩
  rw [add_pow_char]
  convert hu.add hv using 1
  ring

theorem Rel.sub (h : Rel p q n) (k : Rel u v n) : Rel (p-u) (q-v) n := by
  obtain ⟨r,hr⟩ := h
  obtain ⟨w,hw⟩ := k
  refine ⟨r-w, ?_⟩
  rw [sub_pow_char]
  convert hr.sub hw using 1
  ring

theorem Rel.scale (h : Rel p q n) (a : 𝔽) : Rel (C a*p) (C a*q) n := by
  obtain ⟨r,hr⟩ := h
  refine ⟨C a*r, ?_⟩
  rw [mul_pow, cube_const, ← mul_sub, ← mul_sub]
  exact hr.left _

/-- The exponent of T is a multiple of three, including at zero scalar. -/
def T (x : 𝔽) (j : ℕ) : 𝒫 := C x * X^(3*j)

theorem chain (x : 𝔽) (j : ℕ) (r : 𝒫) :
    (C x * X^j * r)^3 = T x j * r^3 := by
  rw [mul_pow, mul_pow, cube_const, ← pow_mul, Nat.mul_comm j 3, T]

theorem shift (h : Rel p q n) (x : 𝔽) (j : ℕ) :
    Rel (T x j * p) (T x j * q) (n+3*j) := by
  obtain ⟨r,hr⟩ := h
  refine ⟨C x * X^j * r, ?_⟩
  rw [chain, ← mul_sub, ← mul_sub, Nat.add_comm]
  have hx : Van (X^(3*j)) (3*j) := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  exact (hx.left _).mul hr

private theorem twice : (2:𝒫) = -1 := by
  rw [show (2:𝒫) = C (2:𝔽) by rw [map_ofNat], show (2:𝔽) = -1 by decide,
    map_neg, map_one]

/-- Linearize a square about a cube monomial using the gap and noncube bound. -/
theorem square (h : Rel p 0 n) (hg : Van (p-T x j) i) (hi : i ≤ n) :
    Rel (p^2) (0-T x j*p) (n+i) := by
  obtain ⟨r,hr⟩ := h
  rw [sub_zero] at hr
  have ht : Van (p+r^3+T x j) i := by
    have h2 : p+r^3+T x j = 0-((p-r^3)+(p-T x j)) := by
      rw [show (p-r^3)+(p-T x j) = 2*p-r^3-T x j by ring, twice]
      ring
    rw [h2]
    exact (Van.zero _).sub ((hr.cut hi).add hg)
  refine ⟨r^2+C x * X^j * r, ?_⟩
  rw [add_pow_char _ _ 3, chain]
  convert hr.mul ht using 1
  ring

/-- The leading law for the inner square difference, written with M = 3m. -/
theorem inner (hm : 1 ≤ m) (hn : n ≤ 17*m-1)
    (hp : Rel p 0 (15*m-1)) (hb : Rel q 0 (17*m-1))
    (gp : Van (p - T 1 (4*m)) (14*m))
    (gq : Van (q - T β (4*m)) (14*m)) (a b : 𝔽) :
    Rel (C a*p^2-C b*(q-C a*p)^2)
      (T (a*(1+b*(β-a))) (4*m) * (C β*q-p)) (n+12*m) := by
  have hy : Rel (q-C a*p) 0 (15*m-1) := by
    simpa using (hb.cut (show 15*m-1 ≤ 17*m-1 by omega)).sub (hp.scale a)
  have gy : Van (q-C a*p-T (β-a) (4*m)) (14*m) := by
    convert gq.sub (gp.left (C a)) using 1
    simp only [T,map_sub,map_one]
    ring
  have hh := ((square hp gp (by omega)).scale a).sub
    ((square hy gy (by omega)).scale b)
  apply (hh.cut (show n+12*m ≤ 15*m-1+14*m by omega)).trans
  have hg := shift (hb.cut hn) (b*(β-a)-a*(1+b*(β-a))*β) (4*m)
  rw [show 3*(4*m) = 12*m by omega,mul_zero] at hg
  obtain ⟨r,hr⟩ := hg
  refine ⟨r, ?_⟩
  convert hr using 1
  simp only [T,map_sub,map_mul,map_add,map_one]
  ring

/-- Input response square p, second response q, output responses u,v.
These are support and recurrence hypotheses on representatives. -/
structure Windows (m : ℕ) (x β a b : 𝔽) (p q u v : 𝒫) : Prop where
  pos : 1 ≤ m
  pClass : Rel p 0 (15*m-1)
  qClass : Rel q 0 (17*m-1)
  pGap : Van (p-T 1 (4*m)) (14*m)
  qGap : Van (q-T β (4*m)) (14*m)
  uGap : Van (u-T x (6*m)) (24*m)
  uClass : Rel u (C a*p^2-C b*(q-C a*p)^2) (33*m-1)
  vClass : Rel v 0 (51*m-1)

/-- Wider transport still depends on the chosen lifts of p and q. -/
theorem wide (h : Windows m x β a b p q u v) :
    Rel (C (β-a)*v-u^2)
      (T x (6*m)*(C a*p^2-C b*(q-C a*p)^2)) (51*m-1) := by
  have hm := h.pos
  have he : Rel (C β*q-p) 0 (15*m-1) := by
    simpa using ((h.qClass.cut (show 15*m-1 ≤ 17*m-1 by omega)).scale β).sub h.pClass
  have hh := inner hm (show 15*m-1 ≤ 17*m-1 by omega)
    h.pClass h.qClass h.pGap h.qGap a b
  have hz := shift he (a*(1+b*(β-a))) (4*m)
  rw [show 3*(4*m) = 12*m by omega,mul_zero] at hz
  have hu := (h.uClass.cut (show 15*m-1+12*m ≤ 33*m-1 by omega)).trans (hh.trans hz)
  have hs := (square hu h.uGap (by omega)).cut
    (show 51*m-1 ≤ 15*m-1+12*m+24*m by omega)
  have hx := (h.vClass.scale (β-a)).sub hs
  rw [mul_zero, sub_sub_cancel] at hx
  exact hx.trans ((shift h.uClass x (6*m)).cut (by omega))

/-- Leading transport. The multiplier can vanish. -/
theorem leading (h : Windows m x β a b p q u v) (hn : n ≤ 17*m-1) :
    Rel (C (β-a)*v-u^2) (T (a*x*(1+b*(β-a))) (10*m)*(C β*q-p)) (n+30*m) := by
  have hm := h.pos
  have ht := shift (inner hm hn h.pClass h.qClass h.pGap h.qGap a b) x (6*m)
  rw [show n+12*m+3*(6*m) = n+30*m by omega] at ht
  apply ((wide h).cut (show n+30*m ≤ 51*m-1 by omega)).trans
  convert ht using 1
  unfold T
  rw [show 3*(10*m) = 3*(6*m)+3*(4*m) by omega,pow_add]
  simp only [map_mul]
  ring

/-- Apply the leading law twice to consecutive pairs. -/
theorem compose {c d : 𝔽} {f g : 𝒫}
    (h : Windows m x β a b p q u v)
    (k : Windows (3*m) x (β-a) c d (u^2) v f g)
    (hx : x ≠ 0) (hn : n ≤ 17*m-1) :
    Rel (C (β-a-c)*g-f^2)
      (T (a*c*(1+b*(β-a))*(1+d*(β-a-c))) (40*m)*(C β*q-p)) (n+120*m) := by
  have hm := h.pos
  have ht := leading k (show n+30*m ≤ 17*(3*m)-1 by omega)
  rw [show n+30*m+30*(3*m) = n+120*m by omega] at ht
  apply ht.trans
  have hh := shift (leading h hn) (c*x*(1+d*(β-a-c))) (10*(3*m))
  rw [show n+30*m+3*(10*(3*m)) = n+120*m by omega] at hh
  have hc : c*x*(1+d*(β-a-c)) * (a*x*(1+b*(β-a))) =
      a*c*(1+b*(β-a))*(1+d*(β-a-c)) := by
    calc
      _ = a*c*(1+b*(β-a))*(1+d*(β-a-c))*x^2 := by ring
      _ = _ := by rw [unit_sq hx,mul_one]
  convert hh using 1
  unfold T
  rw [← hc, map_mul, show 3*(40*m) = 3*(10*(3*m))+3*(10*m) by omega,pow_add]
  ring

/-- Noncube readings are independent of the chosen representatives. -/
theorem Rel.read (h : Rel p q n) (hi : i < n) (hd : ¬3 ∣ i) :
    p.coeff i = q.coeff i := by
  obtain ⟨r,hr⟩ := h
  have he := hr.eq i hi
  rw [coeff_sub, ← expand_cube, coeff_expand (by decide : 0 < 3),
    if_neg hd, sub_eq_zero] at he
  exact he

/-- A cube coefficient can be invisible in the input but visible after squaring.
The obstruction occurs at the sum of its degree and any noncube reading. -/
theorem hidden_square (hp : p.coeff i ≠ 0) (hi : ¬3 ∣ i) (j : ℕ) :
    (∀ n, Rel (p+X^(3*j)) p n) ∧
      ((p+X^(3*j))^2).coeff (i+3*j) ≠ (p^2).coeff (i+3*j) := by
  constructor
  · intro n
    refine ⟨X^j, ?_⟩
    rw [← pow_mul, Nat.mul_comm j 3, add_sub_cancel_left, sub_self]
    exact Van.zero _
  intro he
  apply hp
  have hn : i+3*j ≠ 3*j+3*j := by omega
  rw [add_sq, twice, neg_one_mul, neg_mul, sq (X^(3*j) : 𝒫), ← pow_add,
    coeff_add, coeff_add, coeff_neg, coeff_mul_X_pow, coeff_X_pow,
    if_neg hn, add_zero] at he
  exact neg_eq_zero.mp (add_left_cancel (he.trans (add_zero _).symm))

/-- A change to q in a cube degree preserves all input classes.
The wider expression sees it as soon as the indicated index is included. -/
theorem obstruction (hx : x ≠ 0) (hb : b ≠ 0)
    (hy : (q-C a*p).coeff i ≠ 0) (hi : ¬3 ∣ i) (j m : ℕ) (β : 𝔽) :
    (∀ n, Rel (C β*(q+X^(3*j))-p) (C β*q-p) n) ∧
    ¬Rel (T x (6*m)*(C a*p^2-C b*(q+X^(3*j)-C a*p)^2))
      (T x (6*m)*(C a*p^2-C b*(q-C a*p)^2)) (i+3*j+18*m+1) := by
  obtain ⟨he,hn⟩ := hidden_square hy hi j
  constructor
  · intro n
    have hg : Rel (q+X^(3*j)) q n := by
      convert (he n).sub (Rel.refl (0-C a*p) n) using 1 <;> ring
    exact (hg.scale β).sub (Rel.refl p n)
  intro h
  have hc := h.read (show i+3*j+3*(6*m) < i+3*j+18*m+1 by omega) (by omega)
  rw [T,mul_assoc,mul_assoc (C x),coeff_C_mul,coeff_C_mul,coeff_X_pow_mul,
    coeff_X_pow_mul,coeff_sub,coeff_sub,coeff_C_mul,coeff_C_mul,coeff_C_mul,
    show q+X^(3*j)-C a*p = q-C a*p+X^(3*j) by ring] at hc
  exact hn (mul_left_cancel₀ hb (sub_right_inj.mp (mul_left_cancel₀ hx hc)))

end WittCarryAtlas.Binomial.Transport18
