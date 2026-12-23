import Std

/-! Balanced corrections, norm transitions and the tripling test of 13.15. -/

namespace Parent
abbrev Stream := Nat → Int

def size : Stream
  | 0 => 3
  | k+1 => 3 * size k

theorem power (k : Nat) : size k = 3^(k+1) := by
  induction k with
  | zero => decide
  | succ k ih => rw [size, ih, Int.pow_succ 3 (k+1), Int.mul_comm]

theorem pos_odd (k : Nat) : 0 < size k ∧ size k % 2 = 1 := by
  induction k with
  | zero => decide
  | succ k ih => rw [size]; omega

def bal (N z : Int) := (z + N/2) % N - N/2

theorem small {N : Int} (hp : 0 < N) (ho : N % 2 = 1) (z : Int) :
    -N < 2 * bal N z ∧ 2 * bal N z < N := by
  have u := Int.emod_nonneg (z + N/2) (show N ≠ 0 by omega)
  have v := Int.emod_lt_of_pos (z + N/2) hp
  unfold bal
  omega

theorem correct (N z : Int) : N ∣ z - bal N z := by
  refine ⟨(z+N/2)/N, ?_⟩
  have h := Int.emod_add_mul_ediv (z+N/2) N
  unfold bal
  omega

theorem unique {N z a : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (ha : -N < 2*a ∧ 2*a < N) (hz : N ∣ z-a) : bal N z = a := by
  have ht := small hp ho z
  have d : N ∣ (z-a) - (z-bal N z) := Int.dvd_sub hz (correct N z)
  have h := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs d (by omega)
  omega

theorem congruent {N a b : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (h : N ∣ a-b) : bal N a = bal N b := by
  apply unique hp ho (small hp ho b)
  rw [show a - bal N b = (a-b) + (b-bal N b) by omega]
  exact Int.dvd_add h (correct N b)

theorem bal_zero {N z : Int} (hp : 0 < N) (ho : N % 2 = 1) :
    bal N z = 0 ↔ N ∣ z := by
  constructor
  · intro h
    simpa [h] using correct N z
  · intro h
    exact unique hp ho (by omega) (by simpa using h)

theorem signed {N s z : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) : bal N (s*z) = s * bal N z := by
  apply unique hp ho
  · have h := small hp ho z
    rcases hs with rfl | rfl <;> omega
  · rw [← Int.mul_sub]
    exact Int.dvd_mul_of_dvd_right (correct N z)

def digit (N z : Int) := (bal (3*N) z - bal N z) / N

theorem expand {N : Int} (z : Int) :
    bal (3*N) z = bal N z + N * digit N z := by
  have t := Int.dvd_trans (Int.dvd_mul_left 3 N) (correct (3*N) z)
  have h : N ∣ bal (3*N) z - bal N z := by
    rw [show bal (3*N) z - bal N z = (z-bal N z)-(z-bal (3*N) z) by omega]
    exact Int.dvd_sub (correct N z) t
  unfold digit
  rw [Int.mul_ediv_cancel' h]
  omega

theorem trit {N : Int} (hp : 0 < N) (ho : N % 2 = 1) (z : Int) :
    -1 ≤ digit N z ∧ digit N z ≤ 1 := by
  have a := small hp ho z
  have b := small (N := 3*N) (by omega) (by omega) z
  rw [expand] at b
  constructor
  · apply Classical.byContradiction
    intro h
    have t := Int.mul_le_mul_of_nonneg_left (show digit N z ≤ -2 by omega) (show 0 ≤ N by omega)
    omega
  · apply Classical.byContradiction
    intro h
    have t := Int.mul_le_mul_of_nonneg_left (show 2 ≤ digit N z by omega) (show 0 ≤ N by omega)
    omega

/-- The top row gives a correction without knowledge of the signed exponent. -/
theorem read_parent {N U M X j b inv : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (proj : 3*N ∣ U + j*M - N*X) (pivot : N ∣ inv*M - 1) :
    bal N (b + inv*U) = bal N (b-j) := by
  apply congruent hp ho
  have h₁ : N ∣ inv*(U + j*M - N*X) :=
    Int.dvd_mul_of_dvd_right (Int.dvd_trans (Int.dvd_mul_left 3 N) proj)
  have h₂ : N ∣ j*(inv*M - 1) := Int.dvd_mul_of_dvd_right pivot
  rw [show b + inv*U - (b-j) =
        inv*(U + j*M - N*X) - j*(inv*M - 1) + N*(inv*X) by grind]
  exact Int.dvd_add (Int.dvd_sub h₁ h₂) (Int.dvd_mul_right _ _)

/-- Same quotient on every row. X is the true norm and b is arbitrary. -/
theorem root {N U M X j b r : Int} (hr : r = bal N (b-j))
    (proj : 3*N ∣ U + j*M - N*X) :
    ∃ q Y : Int, b-j-r = N*q ∧ U+(b-r)*M = N*Y ∧ 3 ∣ Y-X-q*M := by
  obtain ⟨q,hq⟩ : N ∣ b-j-r := by rw [hr]; exact correct N (b-j)
  obtain ⟨k,hk⟩ := proj
  exact ⟨q,X+q*M+3*k,hq,by grind,k,by grind⟩

theorem quotient {N s z b j r q : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) (he : 3*N ∣ b-j-s*z) (hr : r = bal N (b-j))
    (hq : b-j-r=N*q) :
    r = s*bal N z ∧ 3 ∣ q-s*digit N z := by
  have hn : N ≠ 0 := by omega
  have a : r = s*bal N z := by
    rw [hr, congruent hp ho (Int.dvd_trans (Int.dvd_mul_left 3 N) he), signed hp ho hs]
  refine ⟨a, ?_⟩
  obtain ⟨h,hh⟩ := he
  obtain ⟨k,hk⟩ := correct (3*N) z
  rw [expand] at hk
  refine ⟨h+s*k, Int.eq_of_mul_eq_mul_left hn ?_⟩
  grind

theorem row_error {s q M X Y d μ : Int} (hs : s=1 ∨ s= -1)
    (cor : 3 ∣ Y-X-q*M) (sign : 3 ∣ M+s*μ) (digit_q : 3 ∣ q-s*d) :
    3 ∣ Y-X+d*μ := by
  obtain ⟨a,ha⟩ := cor
  obtain ⟨b,hb⟩ := sign
  obtain ⟨c,hc⟩ := digit_q
  refine ⟨a+q*b-c*s*μ, ?_⟩
  rcases hs with rfl | rfl <;> grind

/-- Tripling the inputs and then balancing is different from cubing the root.
    b'-j' is the next signed error, z is an unsigned lift. -/
theorem triple {N s z b' j' : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) (hi : 3*N ∣ b'-j'+s*z) :
    bal (3*N) (3*(b'-j')) = -3*(s * bal N z) ∧
    (3*(b'-j') - bal (3*N) (3*(b'-j'))) / (3*N) =
      3*((b'-j' + s*bal (3*N) z)/(3*N)) - s*digit N z := by
  have h := small hp ho z
  have c : bal (3*N) (3*(b'-j')) = -3*(s * bal N z) := by
    apply unique (by omega) (by omega)
    · rcases hs with rfl | rfl <;> omega
    · obtain ⟨u,hu⟩ := hi
      obtain ⟨v,hv⟩ := correct N z
      exact ⟨3*u-s*v,by grind⟩
  refine ⟨c,?_⟩
  have d : 3*N ∣ b'-j'+s*bal (3*N) z := by
    obtain ⟨u,hu⟩ := hi
    obtain ⟨v,hv⟩ := correct (3*N) z
    exact ⟨u-s*v,by grind⟩
  rw [c]
  have a := Int.mul_ediv_cancel' d
  have e := expand (N:=N) z
  rw [show 3*(b'-j') - -3*(s*bal N z) = 3*N *
            (3*((b'-j'+s*bal (3*N) z)/(3*N)) - s*digit N z) by grind]
  exact Int.mul_ediv_cancel_left _ (by omega)

/-- Distribution and Miller relations on each restricted additive exponent row.
    Input r' is the correction recomputed after tripling. -/
theorem triple_distribution {N U U' M M' R F Y Y' b b' r r' l : Int} (hp : 0 < N)
    (robert : U'=U+N*R) (miller : M'= -M + 3*N*F)
    (coh : b'+b=3*N*l) (corr : r'= -3*r)
    (old : N*Y=U+(b-r)*M) (new : 3*N*Y'=3*U'+(3*b'-r')*M') :
    Y'=Y+R+3*((b'+r)*F-l*M) := by
  apply Int.eq_of_mul_eq_mul_left (show 3*N ≠ 0 by omega)
  grind

/-- The restricted rebalanced triple equals minus the old norm defect. -/
theorem triple_defect {Y' Y R X k d μ : Int} (dist : Y'=Y+R+3*k)
    (descent : 3 ∣ R+X) (old : 3 ∣ Y-X+d*μ) : 3 ∣ Y'+d*μ := by omega

/-- Single signed comparison, with no divisibility hypothesis at the parent. -/
theorem local_test {N U M X j b inv s z μ : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) (proj : 3*N ∣ U + j*M - N*X) (pivot : N ∣ inv*M - 1)
    (sign : 3 ∣ M+s*μ) (he : 3*N ∣ b-j-s*z) :
    ∃ Y : Int, N*Y=U+(b-bal N (b+inv*U))*M ∧ 3 ∣ Y-X+digit N z*μ := by
  have h := read_parent (b := b) hp ho proj pivot
  obtain ⟨q,Y,hq,hy,hc⟩ := root h proj
  have eq := (quotient hp ho hs he h hq).2
  exact ⟨Y,hy.symm,row_error hs hc sign eq⟩

/-- Values are successive lifts through 3 * size k. -/
def Coherent (z : Stream) : Prop :=
  3 ∣ z 0 ∧ ∀ k, size (k+1) ∣ z (k+1) - z k

theorem digits (z : Stream) (hz : Coherent z) :
    (∀ k, digit (size k) (z k) = 0) ↔ (∀ k, 3*size k ∣ z k) := by
  constructor
  · intro h k
    induction k with
    | zero =>
      have a := expand (N:=size 0) (z 0)
      rw [h, (bal_zero (pos_odd 0).1 (pos_odd 0).2).mpr hz.1] at a
      exact (bal_zero (pos_odd 1).1 (pos_odd 1).2).mp (by simpa using a)
    | succ k ih =>
      have c : size (k+1) ∣ z (k+1) := by
        simpa using Int.dvd_add (hz.2 k) (show size (k+1) ∣ z k from ih)
      have a := expand (N:=size (k+1)) (z (k+1))
      rw [h, (bal_zero (pos_odd (k+1)).1 (pos_odd (k+1)).2).mpr c] at a
      exact (bal_zero (pos_odd (k+2)).1 (pos_odd (k+2)).2).mp (by simpa using a)
  · intro h k
    have v := Int.dvd_trans (Int.dvd_mul_left 3 (size k)) (h k)
    have low := (bal_zero (pos_odd k).1 (pos_odd k).2).mpr v
    have high : bal (3*size k) (z k) = 0 :=
      (bal_zero (pos_odd (k+1)).1 (pos_odd (k+1)).2).mpr (h k)
    unfold digit
    rw [high, low]
    simp

/-- The error is z=(1-u/2)B. The coefficient B and 2 are units. -/
theorem calibration {m u B z h t : Int} (hb : m ∣ h*B-1) (ht : m ∣ t*2-1)
    (hz : m ∣ 2*z-(2-u)*B) : m ∣ z ↔ m ∣ 2-u := by
  constructor
  · intro h₀
    obtain ⟨a,ha⟩ := h₀
    obtain ⟨b,hb'⟩ := hb
    obtain ⟨c,hc⟩ := hz
    exact ⟨h*(2*a-c)-b*(2-u),by grind⟩
  · intro h₀
    obtain ⟨a,ha⟩ := h₀
    obtain ⟨b,hb'⟩ := ht
    obtain ⟨c,hc⟩ := hz
    exact ⟨t*(c+a*B)-b*z,by grind⟩


/-- The carry when recomputing the balanced correction after tripling. -/
theorem rebalanced {N s z b j U M Y Z : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) (he : 3*N ∣ b-j+s*z)
    (one : 3*N*Y=U+(b-bal (3*N) (b-j))*M)
    (three : 3*N*Z=3*U+(3*b-bal (3*N) (3*(b-j)))*M) :
    Z = 3*Y - s*digit N z*M := by
  have a : bal (3*N) (b-j) = -s * bal (3*N) z := by
    have aux : 3*N ∣ b-j- -s*z := by rw [Int.neg_mul,Int.sub_neg]; exact he
    rw [congruent (by omega) (by omega) aux, signed (by omega) (by omega) (by omega)]
  have h := (triple hp ho hs he).1
  rw [a, expand] at one
  rw [h] at three
  apply Int.eq_of_mul_eq_mul_left (show 3*N ≠ 0 by omega)
  grind

theorem triple_test {N s z b j U M Y Z : Int} (hp : 0 < N) (ho : N % 2 = 1)
    (hs : s=1 ∨ s= -1) (he : 3*N ∣ b-j+s*z)
    (one : 3*N*Y=U+(b-bal (3*N) (b-j))*M)
    (three : 3*N*Z=3*U+(3*b-bal (3*N) (3*(b-j)))*M)
    (pivot : 3 ∣ M*M-1) :
    3 ∣ Z ↔ digit N z = 0 := by
  have a := rebalanced hp ho hs he one three
  have t := trit hp ho z
  constructor
  · intro test
    have h : 3 ∣ s*digit N z*M := by omega
    have p : 3 ∣ M*(s*digit N z*M) := Int.dvd_mul_of_dvd_right h
    have q : 3 ∣ s*digit N z*(M*M-1) := Int.dvd_mul_of_dvd_right pivot
    have r : M*(s*digit N z*M)-s*digit N z*(M*M-1)=s*digit N z := by grind
    have l := Int.dvd_sub p q
    rw [r] at l
    rcases hs with rfl | rfl <;> omega
  · intro h
    rw [a,h]
    simp

/-- A cube-class system. mark k x j adds j copies of the first Miller class.
    The image of a norm under restriction factors through the cyclic difference. -/
structure Tower where
  C : Nat → Type
  mark : ∀ k, C k → Int → C k
  period : ∀ k x d, mark k x d = x ↔ 3 ∣ d
  diff : ∀ k, C k → C k
  fixed : ∀ k x d, diff k (mark k x d) = diff k x
  norm : ∀ k, C (k+1) → C k
  res : ∀ k, C k → C (k+1)
  inj : ∀ k x y, res k x = res k y → x=y
  via : ∀ k, C (k+1) → C (k+1)
  factor : ∀ k x, res k (norm k x) = via k (diff (k+1) x)

namespace Tower
variable (t : Tower)

def Compatible (x : ∀ k, t.C k) := ∀ k, t.norm k (x (k+1)) = x k

theorem norm_difference (k : Nat) (x y : t.C (k+1))
    (h : t.diff (k+1) x = t.diff (k+1) y) : t.norm k x = t.norm k y := by
  apply t.inj
  rw [t.factor, t.factor, h]

theorem uniqueness (x y : ∀ k, t.C k) (hx : t.Compatible x) (hy : t.Compatible y)
    (same : ∀ k, t.diff k (x k) = t.diff k (y k)) : x = y := by
  funext k
  rw [← hx k, ← hy k]
  exact t.norm_difference k _ _ (same (k+1))

def predicted (x : ∀ k, t.C k) (z : Stream) (k : Nat) :=
  t.mark k (x k) (-digit (size k) (z k))

theorem single_level (x : ∀ k, t.C k) (z : Stream) (k : Nat) :
    t.diff k (t.predicted x z k) = t.diff k (x k) := t.fixed _ _ _

theorem recover (x : ∀ k, t.C k) (hx : t.Compatible x) (z : Stream) (k : Nat) :
    t.norm k (t.predicted x z (k+1)) = x k := by
  rw [t.norm_difference k _ (x (k+1)) (t.single_level x z (k+1)), hx k]

theorem transition (x : ∀ k, t.C k) (hx : t.Compatible x) (z : Stream) (k : Nat) :
    t.norm k (t.predicted x z (k+1)) = t.predicted x z k ↔
    digit (size k) (z k) = 0 := by
  rw [t.recover x hx z k, eq_comm]
  unfold predicted
  rw [t.period]
  have h := trit (pos_odd k).1 (pos_odd k).2 (z k)
  omega

/-- Test the transition k at the next parent alone, using one Miller row.
    The unsigned z need only be accurate through 3 * size k. -/
theorem by_tripling (x : ∀ k, t.C k) (hx : t.Compatible x) (z : Stream) (k : Nat)
    {s b j U M Y Z : Int} (hs : s=1 ∨ s= -1) (he : size (k+1) ∣ b-j+s*z k)
    (one : size (k+1)*Y=U+(b-bal (size (k+1)) (b-j))*M)
    (three : size (k+1)*Z=3*U+(3*b-bal (size (k+1)) (3*(b-j)))*M)
    (pivot : 3 ∣ M*M-1) :
    t.norm k (t.predicted x z (k+1)) = t.predicted x z k ↔ 3 ∣ Z := by
  rw [t.transition x hx]
  exact (triple_test (pos_odd k).1 (pos_odd k).2 hs he one three pivot).symm

theorem all_levels (x : ∀ k, t.C k) (hx : t.Compatible x) (z : Stream)
    (hz : Coherent z) : t.Compatible (t.predicted x z) ↔ ∀ k, 3*size k ∣ z k := by
  rw [← digits z hz]
  exact ⟨fun h k => (t.transition x hx z k).mp (h k),
         fun h k => (t.transition x hx z k).mpr (h k)⟩

theorem exact (x : ∀ k, t.C k) (hx : t.Compatible x) (z u B h a : Stream)
    (hz : Coherent z)
    (hb : ∀ k, 3*size k ∣ h k * B k - 1)
    (ha : ∀ k, 3*size k ∣ a k * 2 - 1)
    (err : ∀ k, 3*size k ∣ 2*z k - (2-u k)*B k) :
    t.Compatible (t.predicted x z) ↔ ∀ k, 3*size k ∣ 2-u k := by
  rw [t.all_levels x hx z hz]
  exact ⟨fun f k => (calibration (hb k) (ha k) (err k)).mp (f k),
         fun f k => (calibration (hb k) (ha k) (err k)).mpr (f k)⟩

end Tower

theorem divides {a b : Nat} (h : a ≤ b) : size a ∣ size b := by
  induction b with
  | zero =>
    have ha : a=0 := by omega
    rw [ha]
    exact Int.dvd_refl _
  | succ b ih =>
    by_cases hh : a=b+1
    · rw [hh]; exact Int.dvd_refl _
    · rw [size]
      exact Int.dvd_mul_of_dvd_right (ih (by omega))

/-- A constant error 3^(j+1) changes exactly one transition. -/
theorem isolated (j k : Nat) :
    digit (size k) (size j) = if k=j then 1 else 0 := by
  have hp := (pos_odd k).1
  have ho := (pos_odd k).2
  have hn := (pos_odd (k+1)).1
  have hno := (pos_odd (k+1)).2
  rw [size] at hn hno
  unfold digit
  split
  · next h =>
    rw [← h, unique hn hno (a:=size k) (by omega) (by simp),
      (bal_zero hp ho).mpr (Int.dvd_refl _), Int.sub_zero]
    exact Int.ediv_self (by omega)
  · next h =>
    rcases Nat.lt_or_gt_of_ne h with hlt | hgt
    · have hd : 3*size k ∣ size j := divides hlt
      rw [(bal_zero hn hno).mpr hd, (bal_zero hp ho).mpr (divides (Nat.le_of_lt hlt))]
      simp
    · have low := divides hgt
      have h₁ : 3*size j ≤ size k := by
        have h₂ := Int.le_of_dvd hp low
        rw [size] at h₂
        exact h₂
      have h₂ := (pos_odd j).1
      rw [unique hn hno (a:=size j) (by omega) (by simp),
          unique hp ho (a:=size j) (by omega) (by simp)]
      simp

theorem countermodel (t : Tower) (x : ∀ k, t.C k) (hx : t.Compatible x) (j : Nat) :
    ∃ z : Stream, Coherent z ∧ (∀ k, t.diff k (t.predicted x z k) = t.diff k (x k)) ∧
      ∀ k, (t.norm k (t.predicted x z (k+1)) = t.predicted x z k ↔ k ≠ j) := by
  refine ⟨fun _ => size j, ⟨divides (a:=0) (Nat.zero_le j), by simp⟩,
    t.single_level x _, ?_⟩
  intro k
  rw [t.transition x hx, isolated]
  simp

#print axioms power
#print axioms pos_odd
#print axioms small
#print axioms correct
#print axioms unique
#print axioms congruent
#print axioms bal_zero
#print axioms signed
#print axioms expand
#print axioms trit
#print axioms read_parent
#print axioms root
#print axioms quotient
#print axioms row_error
#print axioms triple
#print axioms triple_distribution
#print axioms triple_defect
#print axioms local_test
#print axioms digits
#print axioms calibration
#print axioms rebalanced
#print axioms triple_test
#print axioms Tower.norm_difference
#print axioms Tower.uniqueness
#print axioms Tower.single_level
#print axioms Tower.recover
#print axioms Tower.transition
#print axioms Tower.by_tripling
#print axioms Tower.all_levels
#print axioms Tower.exact
#print axioms divides
#print axioms isolated
#print axioms countermodel
end Parent
