import Std

/-! The integral algebra of a bordered regulator at every power of 3.
The curve inputs, heights and actual elliptic-unit functional are external. -/

namespace Orientation

def D (a b c : Int) := a*c - b*b

def Q (a b c x y : Int) := c*x*x - 2*b*x*y + a*y*y

def border (a b c x y s : Int) :=
  a*(c*s-y*y) - b*(b*s-y*x) + x*(b*y-c*x)

theorem expansion (a b c x y s : Int) :
    border a b c x y s = D a b c * s - Q a b c x y := by
  unfold border D Q
  grind

/-- Change both the height and the covector by the same matrix. -/
theorem basis (a b c x y i j k l : Int) :
    let A := a*i*i+2*b*i*k+c*k*k
    let B := a*i*j+b*(i*l+j*k)+c*k*l
    let C := a*j*j+2*b*j*l+c*l*l
    let w := (i*l-j*k)*(i*l-j*k)
    D A B C = w * D a b c ∧
    Q A B C (i*x+k*y) (j*x+l*y) = w * Q a b c x y := by
  dsimp only [D, Q]
  constructor <;> grind

/-- The height shear used for the plus direction leaves the strict height unchanged. -/
theorem shear (a b c r s t : Int) :
    let A := a + t*r*r
    let B := b + t*r*s
    let C := c + t*s*s
    D A B C = D a b c + t*Q a b c r s ∧
    Q A B C r s = Q a b c r s := by
  dsimp only [D, Q]
  constructor <;> grind

/-- Explicit primitive null vector of the border when the target pairing holds. -/
theorem kernel (a b c r s : Int) :
    let d := D a b c
    let x := -4*d*r
    let y := -4*d*s
    let j := 4*(c*r-b*s)
    let k := 4*(a*s-b*r)
    a*j+b*k+x = 0 ∧ b*j+c*k+y = 0 ∧ x*j+y*k+16*d*Q a b c r s = 0 := by
  dsimp only [D, Q]
  exact ⟨by grind, by grind, by grind⟩

/-- Conversely, a relation with last coordinate one forces the determinant
to vanish to the same precision. -/
theorem null_relation {m a b c x y t j k : Int}
    (p : m ∣ a*j+b*k+x) (q : m ∣ b*j+c*k+y) (z : m ∣ x*j+y*k+t) :
    m ∣ border a b c x y t := by
  obtain ⟨u,hu⟩ := p
  obtain ⟨v,hv⟩ := q
  obtain ⟨w,hw⟩ := z
  refine ⟨(b*y-c*x)*u + (b*x-a*y)*v + D a b c*w, ?_⟩
  unfold D border
  grind

def M (n : Nat) : Int := 3^n

theorem mul_unit {a b : Int} (ha : ¬3 ∣ a) (hb : ¬3 ∣ b) : ¬3 ∣ a*b := by
  rw [Int.dvd_iff_emod_eq_zero, Int.mul_emod]
  have ua : a%3 = 1 ∨ a%3 = 2 := by omega
  have ub : b%3 = 1 ∨ b%3 = 2 := by omega
  rcases ua with ua|ua <;> rcases ub with ub|ub <;> rw [ua,ub] <;> decide

theorem cancel (n : Nat) {a b : Int} (hb : ¬3 ∣ b)
    (h : M n ∣ a*b) : M n ∣ a := by
  induction n with
  | zero => exact Int.one_dvd a
  | succ n ih =>
    have hm : M (n+1) = M n * 3 := Int.pow_succ _ _
    rw [hm] at h
    obtain ⟨t, ht⟩ := ih (Int.dvd_trans (Int.dvd_mul_right _ _) h)
    rw [ht, Int.mul_assoc] at h
    have hc := Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by decide)) h
    have hd : 3 ∣ t := by
      by_cases h₁ : 3 ∣ t
      · exact h₁
      · exact False.elim (mul_unit h₁ hb hc)
    rw [hm, ht]
    exact Int.mul_dvd_mul_left _ hd

/-- Strict-line cancellation makes the entire error a product. -/
theorem error (a b c r s x y t : Int) :
    r*r*(Q a b c x y - t*t*Q a b c r s) =
      (x+t*r)*((x-t*r)*Q a b c r s) +
      (r*y-s*x)*(a*(r*y+s*x)-2*b*r*x) := by
  unfold Q
  grind

/-- Cut out the correct sign by a single trit. No scalar parameter appears
in the determinant test. -/
theorem criterion (n : Nat) {a b c r s x y : Int}
    (ur : ¬3 ∣ r) (um : ¬3 ∣ Q a b c r s)
    (sign : ¬3 ∣ x - 4*D a b c*r)
    (strict : M n ∣ r*y-s*x) :
    (M n ∣ border a b c x y (16*D a b c*Q a b c r s)) ↔
    (M n ∣ x + 4*D a b c*r ∧ M n ∣ y + 4*D a b c*s) := by
  let d := D a b c
  let t := 4*d
  let q := Q a b c r s
  rw [expansion]
  change (M n ∣ d*(16*d*q) - Q a b c x y) ↔
    (M n ∣ x+t*r ∧ M n ∣ y+t*s)
  have he : r*r*(d*(16*d*q)-Q a b c x y) =
      -(x+t*r)*((x-t*r)*q) - (r*y-s*x)*(a*(r*y+s*x)-2*b*r*x) := by
    have h := error a b c r s x y t
    change r*r*(Q a b c x y-t*t*q) = _ at h
    unfold q t at *
    grind
  obtain ⟨w,hw⟩ := strict
  constructor
  · rintro ⟨u,hu⟩
    have hx : M n ∣ x+t*r := by
      apply cancel n (mul_unit sign um)
      change M n ∣ (x+t*r)*((x-t*r)*q)
      rw [hu, hw] at he
      exact ⟨-r*r*u-w*(a*(r*y+s*x)-2*b*r*x), by grind⟩
    refine ⟨hx, cancel n ur ?_⟩
    obtain ⟨v,hv⟩ := hx
    clear he hu sign um
    change M n ∣ (y+t*s)*r
    exact ⟨w+s*v, by grind⟩
  · rintro ⟨⟨v,hv⟩,_⟩
    apply cancel n (mul_unit ur ur)
    rw [hv, hw] at he
    exact ⟨-v*((x-t*r)*q)-w*(a*(r*y+s*x)-2*b*r*x), by grind⟩

/-- The target on one primitive test recovers the common multiplier. -/
theorem recover (n : Nat) {u d r x : Int}
    (ud : ¬3 ∣ d) (ur : ¬3 ∣ r) (pairing : M n ∣ x + u*(2*d)*r) :
    M n ∣ x + 4*d*r ↔ M n ∣ u-2 := by
  obtain ⟨q,hq⟩ := pairing
  constructor
  · rintro ⟨w,hw⟩
    apply cancel n (mul_unit (mul_unit (by decide : ¬(3:Int) ∣ 2) ud) ur)
    exact ⟨q-w, by grind⟩
  · rintro ⟨w,hw⟩
    exact ⟨q-w*2*d*r, by grind⟩

/-- A sufficiency test using primitive null relations only. -/
theorem enough (n : Nat) {a b c r s x y u j k : Int}
    (ud : ¬3 ∣ D a b c) (ur : ¬3 ∣ r) (um : ¬3 ∣ Q a b c r s)
    (sign : ¬3 ∣ x - 4*D a b c*r)
    (strict : M n ∣ r*y-s*x)
    (pairing : M n ∣ x + u*(2*D a b c)*r)
    (p : M n ∣ a*j+b*k+x) (q : M n ∣ b*j+c*k+y)
    (z : M n ∣ x*j+y*k+16*D a b c*Q a b c r s) :
    M n ∣ u-2 := by
  have test := null_relation p q z
  exact (recover n ud ur pairing).mp ((criterion n ur um sign strict).mp test).1

/-- Null vectors can be chosen anew at each successful precision. Only
coherence of the scalar residues is used to descend a cofinal test. -/
theorem cofinal (a b c r s x y u : Nat → Int)
    (coherent : ∀ n k, n ≤ k → M n ∣ u k-u n)
    (inputs : ∀ k,
      ¬3 ∣ D (a k) (b k) (c k) ∧ ¬3 ∣ r k ∧ ¬3 ∣ Q (a k) (b k) (c k) (r k) (s k) ∧
      ¬3 ∣ x k - 4*D (a k) (b k) (c k)*r k ∧
      M k ∣ r k*y k-s k*x k ∧ M k ∣ x k + u k*(2*D (a k) (b k) (c k))*r k)
    (relations : ∀ n, ∃ k, n ≤ k ∧ ∃ i j : Int,
      M k ∣ a k*i+b k*j+x k ∧ M k ∣ b k*i+c k*j+y k ∧
      M k ∣ x k*i+y k*j+16*D (a k) (b k) (c k)*Q (a k) (b k) (c k) (r k) (s k)) :
    ∀ n, M n ∣ u n-2 := by
  intro n
  obtain ⟨k,hk,i,j,p,q,z⟩ := relations n
  obtain ⟨ud,ur,um,sign,strict,pairing⟩ := inputs k
  have large := enough k ud ur um sign strict pairing p q z
  have div : M n ∣ M k := by
    refine ⟨3^(k-n), ?_⟩
    unfold M
    rw [← Int.pow_add, show n+(k-n) = k by omega]
  have h := Int.dvd_sub (Int.dvd_trans div large) (coherent n k hk)
  rwa [show u k-2-(u k-u n) = u n-2 by omega] at h

/-- The rank-two border sees the square of a change of generator. -/
theorem rescale (a b c r s v : Int) :
    let d := D a b c
    let m := Q a b c r s
    border a b c (-4*d*r*v) (-4*d*s*v) (16*d*m) =
      (1-v*v)*16*d*d*m := by
  dsimp only
  rw [expansion]
  unfold Q D
  grind

theorem three (n : Nat) : 3 ∣ M (n+1) :=
  ⟨M n, by unfold M; rw [Int.pow_succ, Int.mul_comm]⟩

/-- A single multiplier fixes all tests through the chosen precision, with
strict cancellation even as an equality. The next border trit changes. -/
theorem ambiguity (n : Nat) {a b c r s : Int}
    (ud : ¬3 ∣ D a b c) (um : ¬3 ∣ Q a b c r s) :
    let d := D a b c
    let m := Q a b c r s
    let v := 1 + M (n+1)
    let x := -4*d*r*v
    let y := -4*d*s*v
    ¬3 ∣ v ∧ r*y-s*x = 0 ∧
    (∀ j k : Int, M (n+1) ∣ j*x+k*y + 4*d*(j*r+k*s)) ∧
    M (n+1) ∣ border a b c x y (16*d*m) ∧
    ¬ M (n+2) ∣ border a b c x y (16*d*m) := by
  dsimp only
  rw [rescale]
  have g := three n
  have h : (1-(1+M (n+1))*(1+M (n+1)))*16*D a b c*D a b c*Q a b c r s =
      M (n+1) * ((-2-M (n+1))*16*D a b c*D a b c*Q a b c r s) := by grind
  rw [h]
  refine ⟨by omega, by grind, ?_, Int.dvd_mul_right _ _, ?_⟩
  · intro j k
    exact ⟨-4*D a b c*(j*r+k*s), by grind⟩
  · rw [show M (n+2) = M (n+1)*3 from Int.pow_succ _ _]
    intro bad
    have unit := mul_unit (mul_unit (mul_unit
      (mul_unit (show ¬3 ∣ -2-M (n+1) by omega) (by decide : ¬(3:Int) ∣ 16)) ud) ud) um
    exact unit (Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by decide)) bad)

/-- Low trits of the inputs for the E34 specialization. -/
theorem first :
    D 0 1 1 % 3 = 2 ∧ Q 0 1 1 2 2 % 3 = 2 ∧
    (2-4*D 0 1 1*2) % 3 = 1 ∧
    border 0 1 1 2 2 (16*D 0 1 1*Q 0 1 1 2 2) % 3 = 0 := by decide

/-- The arithmetic transcript is given on P,Q,P+Q. Polarize first. -/
theorem polarization :
    (1254-546-1102-2*1990 : Int) % M 7 = 0 ∧
    (94-2173-1618-2*1432 : Int) % M 7 = 0 ∧
    ((664*1917-546)*1289+3*2173 : Int) % M 7 = 0 ∧
    ((664*682-1990)*1289+3*1432 : Int) % M 7 = 0 ∧
    ((664*523-1102)*1289+3*1618 : Int) % M 7 = 0 := by decide

/-- Seven trits on the two supplied test points. -/
theorem supplied :
    let d := D 1917 682 523
    let m := Q 1917 682 523 653 692
    d % M 7 = 1652 ∧ 2*d % M 7 = 1117 ∧
    m % M 7 = 275 ∧ 16*d*m % M 7 = 1399 ∧
    (653*281-692*2114 : Int) % M 7 = 0 ∧
    (1917*993+682*1615+2114 : Int) % M 7 = 0 ∧
    (682*993+523*1615+281 : Int) % M 7 = 0 ∧
    (2114*993+281*1615+1399 : Int) % M 7 = 0 ∧
    border 1917 682 523 2114 281 1399 % M 7 = 0 := by decide

#print axioms expansion
#print axioms basis
#print axioms shear
#print axioms kernel
#print axioms null_relation
#print axioms mul_unit
#print axioms cancel
#print axioms error
#print axioms criterion
#print axioms recover
#print axioms enough
#print axioms cofinal
#print axioms rescale
#print axioms three
#print axioms ambiguity
#print axioms first
#print axioms polarization
#print axioms supplied

end Orientation
