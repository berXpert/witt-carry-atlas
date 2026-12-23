import Std

/-! Integer steps in the two-place comparison. No analytic or algebraicity
hypothesis is built into the proof of the inequalities. -/
namespace Diagonal

def M : Int := 3^27
def D : Int := 10^30

theorem cutoffs :
    M = 7625597484987 ∧ D * M = 7625597484987 * 10^30 ∧
      0 < M ∧ 0 < D ∧ M % 3 = 0 ∧ M % 2 = 1 ∧ D % 2 = 0 := by decide

/-- The supplied plus and minus residues give one unique scalar residue. -/
theorem supplied (u : Int) :
    (M ∣ 3806032294667 - u * 5715814889827 ∧
      M ∣ 2819723186229 - u * 5222660335608) ↔ M ∣ u-2 := by
  rw [cutoffs.1]
  constructor
  · rintro ⟨⟨v,hv⟩,_⟩
    refine ⟨-2337132960883*(v+1)-1751812812520*(u-2),?_⟩
    grind
  · rintro ⟨v,hv⟩
    exact ⟨⟨-1-v*5715814889827,by grind⟩,⟨-1-v*5222660335608,by grind⟩⟩

/-- If an integer value at one is both small and highly divisible, it is zero. -/
theorem vanish {m z : Int} (div : m ∣ z) (lo : -m < z) (hi : z < m) :
    z = 0 := by
  by_cases pos : z > 0
  · have := Int.le_of_dvd pos div
    omega
  by_cases neg : z < 0
  · have := Int.le_of_dvd (by omega : 0 < -z) (Int.dvd_neg.mpr div)
    omega
  omega

def near (d a b : Int) := d*(a-b) < b ∧ d*(b-a) < b

theorem rational {d m a b : Int} (hd : 0 < d) (div : m ∣ a-b)
    (realSide : near d a b) (size : b ≤ d*m) : a = b := by
  obtain ⟨ha,hb⟩ := realSide
  have u := Int.lt_of_mul_lt_mul_left (Int.lt_of_lt_of_le ha size) (Int.le_of_lt hd)
  have v := Int.lt_of_mul_lt_mul_left (Int.lt_of_lt_of_le hb size) (Int.le_of_lt hd)
  have := vanish div (by omega) u
  omega

/-- No oddness or square hypothesis. -/
theorem at27 {a b : Int} (div : M ∣ a-b) (realSide : near D a b)
    (size : b ≤ 7625597484987 * 10^30) : a = b := by
  rw [← cutoffs.2.1] at size
  exact rational cutoffs.2.2.2.1 div realSide size

theorem sharp :
    let b := D*M+1
    let a := b+M
    0 < b ∧ ¬3 ∣ b ∧ b < a ∧ near D a b ∧ M ∣ a-b ∧ ¬(3*M) ∣ a-b := by
  dsimp only [near]
  decide

def eval (x : Int) : List Int → Int
  | [] => 0
  | a :: l => a+x*eval x l

theorem polynomial (p : List Int) {m x : Int} (base : m ∣ x-1) :
    m ∣ eval x p - eval 1 p := by
  induction p with
  | nil => simp [eval]
  | cons a p ih =>
    obtain ⟨w,hw⟩ := ih
    obtain ⟨v,hv⟩ := base
    refine ⟨v * eval x p + w, ?_⟩
    simp only [eval]
    grind

theorem root_at_one (p : List Int) {m x : Int} (base : m ∣ x-1)
    (root : m ∣ eval x p) (lo : -m < eval 1 p) (hi : eval 1 p < m) :
    eval 1 p = 0 := by
  apply vanish _ lo hi
  have := Int.dvd_sub root (polynomial p base)
  rwa [show eval x p - (eval x p - eval 1 p) = eval 1 p by omega] at this

/-- One can have an arbitrarily large denominator and still agree at both
places. Select k as a multiple of all the primes one wishes to exclude. -/
theorem alternative {k : Int} (hk : 0 < k) (h3 : ¬3 ∣ k) :
    let g := 2*M*k
    let b := 1+D*g
    let a := b+g
    0 < b ∧ b < a ∧ near D a b ∧ M ∣ a-b ∧ ¬(3*M) ∣ a-b ∧
    ¬3 ∣ b ∧ k ∣ a-1 ∧ k ∣ b-1 ∧ a % 2 = 1 ∧ b % 2 = 1 := by
  dsimp only
  rw [show 1+D*(2*M*k)+2*M*k-(1+D*(2*M*k))=2*M*k by grind]
  have hg := Int.mul_pos (by decide : 0 < 2*M) hk
  have hd := Int.mul_pos cutoffs.2.2.2.1 hg
  refine ⟨by omega, by omega, ?_, ⟨2*k,by grind⟩, ?_, ?_, ⟨2*D*M+2*M,by grind⟩,
    ⟨2*D*M,by grind⟩, ?_, ?_⟩
  · unfold near
    constructor <;> grind
  · intro h
    rw [Int.mul_comm 3, show 2*M*k=M*(2*k) by grind] at h
    have := Int.dvd_of_mul_dvd_mul_left (Int.ne_of_gt cutoffs.2.2.1) h
    omega
  · have : 3 ∣ D*(2*M*k) := by
      obtain ⟨v,hv⟩ := (show 3 ∣ M by decide)
      exact ⟨D*(2*v*k), by grind⟩
    omega
  · rw [show 1+D*(2*M*k)+2*M*k = 1+2*(D*M*k+M*k) by grind]
    omega
  · rw [show 1+D*(2*M*k) = 1+2*(D*M*k) by grind]
    omega

#print axioms cutoffs
#print axioms supplied
#print axioms vanish
#print axioms rational
#print axioms at27
#print axioms sharp
#print axioms polynomial
#print axioms root_at_one
#print axioms alternative

end Diagonal
