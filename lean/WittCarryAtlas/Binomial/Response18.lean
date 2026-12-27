import WittCarryAtlas.Binomial.Transport18
import WittCarryAtlas.Ternary.UnitResponse

/-! # Response windows from actual unit updates and ghost rows -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Response18
open Witt Ternary Transport18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {m n i : ℕ} {a b x β : 𝔽} {p q : 𝒫}

/-- Row endpoints are exclusive here, inclusive in rowAgree. -/
def Rows (w : List 𝔽) (m : ℕ) :=
  ∀ r : ℕ, rowAgree w (2*r) (36*m*3^r-1) ∧
    rowAgree w (2*r+1) (54*m*3^r-1)

/-- Starting data at scale M=3m. The second leading trit may be zero. -/
structure Start (w : List 𝔽) (m : ℕ) (x β : 𝔽) : Prop where
  pos : 1 ≤ m
  sign : x ≠ 0
  rows : Rows w m
  aGap : Van (A w - T x (2*m)) (8*m)
  bGap : Van (B w - T β (4*m)) (14*m)
  aClass : Rel (A w) 0 (9*m-1)
  bClass : Rel (B w) 0 (17*m-1)

private theorem gap_low (h : Van (p-T x i) n) (hi : 3*i ≤ n) : Van p (3*i) := by
  have ht : Van (X^(3*i)) (3*i) := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  simpa [T] using (h.cut hi).add (ht.left (C x))

theorem Start.low (h : Start w m x β) : Van (A w) (6*m) ∧ Van (B w) (12*m) := by
  have ha := gap_low h.aGap (by omega)
  have hb := gap_low h.bGap (by omega)
  rw [show 3*(2*m) = 6*m by omega] at ha
  rw [show 3*(4*m) = 12*m by omega] at hb
  exact ⟨ha,hb⟩

private theorem row_growth (n : ℕ) : 3*triplingLimit n ≤ triplingLimit (n+2) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    match n with
    | 0 | 1 | 2 => decide
    | n+3 =>
      have ht := ih n (by omega)
      rw [triplingLimit, show n+3+2 = n+2+3 by omega, triplingLimit]
      omega

theorem limits (r : ℕ) :
    9*3^r ≤ triplingLimit (2*r) ∧ 21*3^r ≤ triplingLimit (2*r+1) := by
  induction r with
  | zero => decide
  | succ r ih =>
    have he := row_growth (2*r)
    have ho := row_growth (2*r+1)
    rw [pow_succ, Nat.mul_succ 2 r, show 2*r+2+1 = 2*r+1+2 by omega]
    omega

theorem Rows.pair (hr : Rows w m) (hm : 1 ≤ m) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : 6*m ≤ depth w) (he : 12*m ≤ depth (w++[a])) :
    Rows (w++[a]++[b]) (3*m) := by
  intro r
  have h0 : 0 < m*3^r := by positivity
  have h1 := Nat.mul_le_mul (limits r).1 he
  have h2 := Nat.mul_le_mul (limits r).2 hd
  have h3 := Nat.mul_le_mul (limits r).2 he
  have h4 := Nat.mul_le_mul (limits (r+1)).1 hd
  obtain ⟨hv,hw⟩ := hr (r+1)
  rw [Nat.mul_succ, pow_succ] at hv hw
  rw [Nat.mul_succ, pow_succ] at h4
  constructor
  · apply rowAgree.shift
    · apply rowAgree.shift
      · convert hv using 1
        ring_nf
      · rw [cutoff,if_neg ha]
        ring_nf at h0 h2 ⊢
        omega
    · rw [cutoff,if_neg hb]
      ring_nf at h0 h1 ⊢
      omega
  · apply rowAgree.shift
    · apply rowAgree.shift
      · convert hw using 1
        ring_nf
      · rw [cutoff,if_neg ha, show 2*r+1+1 = 2*r+2 by omega]
        ring_nf at h0 h4 ⊢
        omega
    · rw [cutoff,if_neg hb]
      ring_nf at h0 h3 ⊢
      omega

private theorem depth_bound (h : Van (A w) i) : i ≤ depth w :=
  ENat.coe_le_coe.mp (le_trans h (d_eq_natTrailingDegree _).le)

/-- Row-zero reduction as in GapCoefficients, using lower bounds directly. -/
theorem row_aux {j : ℕ} (ha : Van (A w) i) (hb : Van (B w) j)
    (hr : rowAgree w 0 (n-1)) (hn : 1 ≤ n) (hi : n ≤ 9*i) (hj : n ≤ 3*j) :
    Van (auxC w-A w^3) n := by
  have h₀ := ghost_two_C_of_van w ha hb (N := n-1) (by omega) (by omega)
  apply Van.cut (n := n-1+1) _ (by omega)
  apply h₀.unique
  have h₁ := through_int (expand ℤ 3 (zeroLift (A w))) (n-1)
  have he : reducePoly 3 (expand ℤ 3 (zeroLift (A w))) = A w ^ 3 := by
    rw [reducePoly,coe_mapRingHom,map_expand,← coe_mapRingHom]
    change expand 𝔽 3 (reducePoly 3 (zeroLift (A w))) = _
    rw [reduce_zeroLift,expand_cube]
  rw [he,show rational (expand ℤ 3 (zeroLift (A w))) =
    expand ℚ 3 (rational (zeroLift (A w))) from map_expand] at h₁
  exact h₁.transfer (AgreeThrough.trans hr (expand_agree (wordGhost_zero w (n-1))))

/-- Terms omitted from the explicit second response update. -/
private theorem update (hc : Van (auxC w-A w^3) n) (ha : Van (A w) i)
    {j : ℕ} (hb : Van (B w) j) (hi : n ≤ 7*i) (hj : n ≤ 2*i+2*j)
    (hk : n ≤ 4*i+j) (hu : a ≠ 0) :
    Van (B (w++[a])-(A w^3+C a*A w^4+A w^5)) n := by
  rw [B_append_sign _ (sq_eq_one_iff.mp (unit_sq hu))]
  have h7 := (ha.pow 7).cut hi
  have h8 := ((ha.pow 8).left (C a)).cut (show n ≤ 8*i by omega)
  have h22 := (((ha.pow 2).left (C a)).mul (hb.pow 2)).cut hj
  have h41 := ((ha.pow 4).mul hb).cut hk
  convert (((hc.sub h7).sub h8).add h22).sub h41 using 1
  ring

/-- A power only incurs noncube error from at least one noncube factor. -/
theorem power (h : Rel p 0 n) (hp : Van p i) (hi : i ≤ n) (j : ℕ) :
    Rel (p^(j+1)) 0 (n+j*i) := by
  obtain ⟨r,hr⟩ := h
  rw [sub_zero] at hr
  have ht : Van (r^3) i := by simpa using hp.sub (hr.cut hi)
  have he : Van (p^(j+1)-(r^3)^(j+1)) (n+j*i) := by
    induction j with
    | zero => simpa using hr
    | succ j ih =>
      have hx := (ht.pow (j+1)).mul hr
      rw [Nat.succ_mul, show j*i+i+n = n+j*i+i by omega] at hx
      rw [Nat.succ_mul, ← Nat.add_assoc]
      convert (ih.mul hp).add hx using 1
      ring
  exact ⟨r^(j+1),by rw [sub_zero, ← pow_mul, Nat.mul_comm (j+1), pow_mul]; exact he⟩

private theorem mono_cube (x : 𝔽) (i : ℕ) : (T x i)^3 = T x (3*i) := by
  rw [T,mul_pow,cube_const,← pow_mul,Nat.mul_comm (3*i),T]

private theorem first (w : List 𝔽) (ha : a ≠ 0) :
    A (w++[a]) = B w-C a*A w^2 := U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha))

theorem Start.square_gap (h : Start w m x β) :
    Van (A w^2 - T 1 (4*m)) (14*m) := by
  have ht : Van (T x (2*m)) (6*m) := by
    simpa using h.low.1.sub (h.aGap.cut (show 6*m ≤ 8*m by omega))
  have he := h.aGap.squares h.low.1 ht
  rw [show 8*m+6*m = 14*m by omega] at he
  have hs : (T x (2*m))^2 = T 1 (4*m) := by
    rw [T,mul_pow,← map_pow,unit_sq h.sign,← pow_mul,show 3*(2*m)*2 = 3*(4*m) by omega,T]
  rwa [hs] at he

theorem Start.square_class (h : Start w m x β) :
    Rel (A w^2) 0 (15*m-1) := by
  have hm := h.pos
  exact (power h.aClass h.low.1 (by omega) 1).cut (by omega)

theorem Start.first_gap (h : Start w m x β) (ha : a ≠ 0) :
    Van (A (w++[a])-T (β-a) (4*m)) (14*m) := by
  rw [first w ha]
  convert h.bGap.sub (h.square_gap.left (C a)) using 1
  simp only [T,map_sub,map_one]
  ring

theorem Start.first_low (h : Start w m x β) (ha : a ≠ 0) :
    Van (A (w++[a])) (12*m) := by
  have ht := gap_low (h.first_gap ha) (by omega)
  rwa [show 3*(4*m) = 12*m by omega] at ht

theorem Start.first_class (h : Start w m x β) (ha : a ≠ 0) :
    Rel (A (w++[a])) 0 (15*m-1) := by
  rw [first w ha]
  simpa using (h.bClass.cut (show 15*m-1 ≤ 17*m-1 by omega)).sub (h.square_class.scale a)

/-- The first digit gives Z through exclusive precision 12M. -/
theorem Start.z (h : Start w m x β) (ha : a ≠ 0) :
    Van (B (w++[a])-(A w^3+C a*A w^4+A w^5)) (36*m) := by
  have hr := (h.rows 0).1
  simp only [pow_zero,mul_one,mul_zero] at hr
  have hm := h.pos
  exact update (row_aux h.low.1 h.low.2 hr (by omega) (by omega) (by omega)) h.low.1 h.low.2
    (by omega) (by omega) (by omega) ha

theorem Start.z_gap (h : Start w m x β) (ha : a ≠ 0) :
    Van (B (w++[a])-T x (6*m)) (24*m) := by
  have ht := h.aGap.cube
  rw [mono_cube,show 3*(2*m) = 6*m by omega,show 3*(8*m) = 24*m by omega] at ht
  apply ((h.z ha).cut (show 24*m ≤ 36*m by omega)).trans
  have h4 := ((h.low.1.pow 4).left (C a)).cut (show 24*m ≤ 4*(6*m) by omega)
  have h5 := (h.low.1.pow 5).cut (show 24*m ≤ 5*(6*m) by omega)
  convert (ht.add h4).add h5 using 1
  ring

/-- The second digit gives W through exclusive precision 18M. -/
theorem Start.v (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Van (B (w++[a]++[b])-(A (w++[a])^3+C b*A (w++[a])^4)) (54*m) := by
  have hm := h.pos
  have hd := (depth_bound h.low.1)
  have hz := gap_low (h.z_gap ha) (by omega)
  have hr := (h.rows 0).2
  simp only [pow_zero,mul_one,mul_zero,zero_add] at hr
  have hs : rowAgree (w++[a]) 0 (54*m-1) := hr.shift (by
    rw [cutoff,if_neg ha]; norm_num [triplingLimit]; omega)
  have hc := row_aux (h.first_low ha) hz hs (by omega) (by omega) (by omega)
  have hx := update hc (h.first_low ha) hz (by omega) (by omega) (by omega) hb
  apply hx.trans
  rw [add_sub_cancel_left]
  exact ((h.first_low ha).pow 5).cut (by omega)

theorem Start.u_gap (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Van (A (w++[a]++[b])-T x (6*m)) (24*m) := by
  rw [first _ hb]
  convert (h.z_gap ha).sub ((((h.first_low ha).pow 2).left (C b)).cut
    (show 24*m ≤ 2*(12*m) by omega)) using 1
  ring

theorem Start.u_class (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Rel (A (w++[a]++[b])) (C a*(A w^2)^2-C b*(B w-C a*A w^2)^2) (33*m-1) := by
  have hm := h.pos
  obtain ⟨r,hr⟩ := (power h.aClass h.low.1 (by omega) 4).cut
    (show 33*m-1 ≤ 9*m-1+4*(6*m) by omega)
  refine ⟨A w+r,?_⟩
  rw [first _ hb, first _ ha,add_pow_char (A w) r 3]
  convert ((h.z ha).cut (show 33*m-1 ≤ 36*m by omega)).add hr using 1
  ring

theorem Start.v_class (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Rel (B (w++[a]++[b])) 0 (51*m-1) := by
  have hm := h.pos
  obtain ⟨r,hr⟩ := ((power (h.first_class ha) (h.first_low ha) (by omega) 3).cut
    (show 51*m-1 ≤ 15*m-1+3*(12*m) by omega)).scale b
  refine ⟨A (w++[a])+r,?_⟩
  rw [sub_zero,add_pow_char]
  convert ((h.v ha hb).cut (show 51*m-1 ≤ 54*m by omega)).add hr using 1
  ring

/-- All seven transport hypotheses follow from the starting data. -/
theorem Start.windows (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Windows m x β a b (A w^2) (B w) (A (w++[a]++[b])) (B (w++[a]++[b])) :=
  ⟨h.pos,h.square_class,h.bClass,h.square_gap,h.bGap,
    h.u_gap ha hb,h.u_class ha hb,h.v_class ha hb⟩

theorem Start.v_gap (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Van (B (w++[a]++[b])-T (β-a) (12*m)) (42*m) := by
  have ht := (h.first_gap ha).cube
  rw [mono_cube,show 3*(4*m) = 12*m by omega,show 3*(14*m) = 42*m by omega] at ht
  apply ((h.v ha hb).cut (show 42*m ≤ 54*m by omega)).trans
  convert ht.add ((((h.first_low ha).pow 4).left (C b)).cut
    (show 42*m ≤ 4*(12*m) by omega)) using 1
  ring

theorem Start.u_low_class (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Rel (A (w++[a]++[b])) 0 (27*m-1) := by
  have hm := h.pos
  have hp := (power h.square_class (h.low.1.pow 2) (by omega) 1).cut
    (show 27*m-1 ≤ 15*m-1+1*(2*(6*m)) by omega)
  have hy := (power (h.first_class ha) (h.first_low ha) (by omega) 1).cut
    (show 27*m-1 ≤ 15*m-1+1*(12*m) by omega)
  rw [first _ ha] at hy
  apply ((h.u_class ha hb).cut (show 27*m-1 ≤ 33*m-1 by omega)).trans
  simpa using (hp.scale a).sub (hy.scale b)

/-- Both the ghost rows and the support bounds regenerate at triple scale. -/
theorem Start.next (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) :
    Start (w++[a]++[b]) (3*m) x (β-a) := by
  have hm := h.pos
  refine ⟨by omega,h.sign,h.rows.pair hm ha hb (depth_bound h.low.1) (depth_bound (h.first_low ha)),
    ?_,?_,?_,?_⟩
  · rw [show 2*(3*m) = 6*m by omega,show 8*(3*m) = 24*m by omega]
    exact h.u_gap ha hb
  · rw [show 4*(3*m) = 12*m by omega,show 14*(3*m) = 42*m by omega]
    exact h.v_gap ha hb
  · exact (h.u_low_class ha hb).cut (by omega)
  · exact (h.v_class ha hb).cut (by omega)

theorem Start.two_pairs {c d : 𝔽} (h : Start w m x β)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) (hn : n ≤ 17*m-1) :
    let f := w++[a]++[b]++[c]++[d]
    Rel (C (β-a-c)*B f-A f^2)
      (T (a*c*(1+b*(β-a))*(1+d*(β-a-c))) (40*m)*(C β*B w-A w^2)) (n+120*m) :=
  compose (h.windows ha hb) ((h.next ha hb).windows hc hd) h.sign hn


private theorem limit_mono (n : ℕ) : triplingLimit n ≤ triplingLimit (n+1) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    match n with
    | 0 | 1 | 2 => decide
    | n+3 =>
      have ht := ih n (by omega)
      rw [triplingLimit, show n+3+1 = n+1+3 by omega, triplingLimit]
      omega

private theorem cost (r j : ℕ) :
    triplingLimit j * 3^r ≤ triplingLimit (2*r+j) := by
  induction r with
  | zero => simp
  | succ r ih =>
    have h := row_growth (2*r+j)
    rw [pow_succ,← mul_assoc,show 2*(r+1)+j = 2*r+j+2 by omega]
    omega

/-- Sufficiently high ghost rows need no word hypothesis at M=9. -/
theorem high (w : List 𝔽) (r j : ℕ) (hj : 2*r+4 ≤ j) :
    rowAgree w j (162*3^r-1) := by
  have hu : 162*3^r-1 < triplingLimit j := by
    have ht := (cost r 4).trans ((monotone_nat_of_le_succ limit_mono) hj)
    have h4 : triplingLimit 4 = 189 := by decide
    rw [h4] at ht
    have : 0 < 3^r := by positivity
    omega
  have hz : 162*3^r-1 < 3^(j+1) := by
    have h := Nat.pow_le_pow_right (by decide : 0 < 3) (show r+5 ≤ j+1 by omega)
    rw [pow_add] at h
    have : 0 < 3^r := by positivity
    omega
  induction w using List.reverseRec generalizing j with
  | nil => exact rowAgree.initial hu hz
  | append_singleton w b ih =>
    apply rowAgree.shift
    · exact ih (j+1) (by omega) (hu.trans_le (limit_mono j))
        (hz.trans_le (Nat.pow_le_pow_right (by decide) (by omega)))
    · apply lt_of_lt_of_le _ (Nat.le_mul_of_pos_right _ (depth_pos w))
      unfold cutoff
      split <;> assumption

private theorem lower_cost {r j k : ℕ} (ha : a ≠ 0) (hd : k ≤ depth w)
    (ht : i ≤ triplingLimit j*k) (hi : 0 < i) :
    i*3^r-1 < cutoff a (2*r+j)*depth w := by
  rw [cutoff,if_neg ha]
  have he := Nat.mul_le_mul (cost r j) hd
  have hv := Nat.mul_le_mul_right (3^r) ht
  have : 0 < i*3^r := by positivity
  rw [mul_right_comm] at he
  omega

/-- At M=9 the two preceding unit pairs supply the entire row family. -/
theorem initial_rows {c d : 𝔽} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hd : d ≠ 0) (h0 : 2 ≤ depth w) (h1 : 4 ≤ depth (w++[a]))
    (h2 : 6 ≤ depth (w++[a]++[b])) (h3 : 12 ≤ depth (w++[a]++[b]++[c])) :
    Rows (w++[a]++[b]++[c]++[d]) 3 := by
  intro r
  constructor
  · apply rowAgree.shift _ (lower_cost (r:=r) (j:=0) hd h3 (i:=108) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=1) hc h2 (i:=108) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=2) hb h1 (i:=108) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=3) ha h0 (i:=108) (by decide) (by decide))
    exact (high w r (2*r+4) le_rfl).mono (by omega)
  · apply rowAgree.shift _ (lower_cost (r:=r) (j:=1) hd h3 (i:=162) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=2) hc h2 (i:=162) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=3) hb h1 (i:=162) (by decide) (by decide))
    apply rowAgree.shift _ (lower_cost (r:=r) (j:=4) ha h0 (i:=162) (by decide) (by decide))
    exact high w r (2*r+5) (by omega)

end WittCarryAtlas.Binomial.Response18
