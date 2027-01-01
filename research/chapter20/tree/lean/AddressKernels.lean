import Std

/-! The address dynamics of 35. No local series or Witt arithmetic is assumed
for the natural-number theorems. The last two results assume a Cayley law. -/
namespace WittCarryAtlas.AddressKernels

def nest (x : Nat) : Nat := 35 + 81 * x

def address : Nat → Nat
  | 0 => 0
  | n + 1 => nest (address n)

theorem first_three :
    address 1 = 35 ∧ address 2 = 2870 ∧ address 3 = 232505 := by
  decide +kernel

theorem nesting (n : Nat) : 16 * address n + 7 = 7 * 81 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [address, nest, Nat.pow_succ]
    omega

theorem closed_form (n : Nat) : 80 * address n = 35 * (81 ^ n - 1) := by
  have h := nesting n
  omega

theorem six_steps : 35 ^ 6 % 81 = 28 := by
  decide +kernel

def step6 (x : Nat) : Nat := (35 ^ 6 * x) % 81

theorem companions : step6 35 = 8 ∧ step6 8 = 62 ∧ step6 62 = 35 := by
  decide +kernel

theorem same_parent : 35 % 27 = 8 ∧ 8 % 27 = 8 ∧ 62 % 27 = 8 := by
  decide +kernel

/-- The argument only uses injectivity of the change of variables, a
composition rule for powers, and the conjugacy for each nonnegative index. -/
theorem substitution {S T : Type} (K : S → T) (R : Nat → S → S)
    (power : Nat → T → T)
    (inj : ∀ x y, K x = K y → x = y)
    (law : ∀ a b y, power a (power b y) = power (a * b) y)
    (cayley : ∀ a x, K (R a x) = power a (K x))
    (a b : Nat) : R a ∘ R b = R (a * b) := by
  funext x
  change R a (R b x) = R (a * b) x
  apply inj
  rw [cayley, cayley, law, cayley]

theorem five_seven {S : Type} (R : Nat → S → S)
    (mul : ∀ a b, R a ∘ R b = R (a * b)) :
    R 5 ∘ R 7 = R 35 ∧ R 7 ∘ R 5 = R 35 :=
  ⟨mul 5 7, mul 7 5⟩

end WittCarryAtlas.AddressKernels

open WittCarryAtlas.AddressKernels
#print axioms first_three
#print axioms nesting
#print axioms closed_form
#print axioms six_steps
#print axioms companions
#print axioms same_parent
#print axioms substitution
#print axioms five_seven
