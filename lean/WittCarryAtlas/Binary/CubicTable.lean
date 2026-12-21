import WittCarryAtlas.Binary.Precision
import WittCarryAtlas.Certificates.Ghost

/-! # Seven states for binary responses through degree three

States 0 and 1 are the empty and nonempty zero words. States 2 and 3
have just seen the first one, respectively at the start and later.
States 4 and 5 have order two, distinguished by the cubic coefficient.
State 6 has no term through degree three. The auxiliary row is doubled
before storing its coefficients, so all table checks are over integers.
-/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt


open Certificates

def jet (s : Fin 7) (i : ℕ) : ℤ :=
  match s.val with
  | 0 => if i = 1 then 1 else 0
  | 1 => if i = 1 ∨ i = 3 then 1 else 0
  | 2 => if i = 3 then 1 else 0
  | 4 => if i = 2 then 1 else 0
  | 5 => if i = 2 ∨ i = 3 then 1 else 0
  | _ => 0

def twiceAux (s : Fin 7) (i : ℕ) : ℤ :=
  match s.val with
  | 0 => if i = 2 then 1 else if i = 3 then 2 else 0
  | 1 => if i = 2 then 1 else 0
  | 2 | 3 => if i = 2 ∨ i = 3 then 2 else 0
  | _ => 0

def step (s : Fin 7) (b : Bool) : Fin 7 :=
  match s.val with
  | 0 => if b then 2 else 1
  | 1 => if b then 3 else 1
  | 2 => if b then 5 else 4
  | 3 => 5
  | 4 => if b then 6 else 4
  | 5 => if b then 6 else 5
  | _ => 6

def squares (a : ℕ → ℤ) : ℕ → ℕ → ℤ
  | 0 => a
  | j+1 => conv (squares a j) (squares a j)

theorem squares_coeff {a : ℕ → ℤ} {f : ℤ[X]} {N : ℕ}
    (ha : ∀ i ≤ N, a i = f.coeff i) (j : ℕ) :
    ∀ i ≤ N, squares a j i = (f^(2^j)).coeff i := by
  induction j with
  | zero => simpa [squares] using ha
  | succ j ih =>
    rw [squares,pow_succ,pow_mul,sq]
    exact conv_coeff ih ih

def numerator (a : ℕ → ℤ) (b : ℤ) (j i : ℕ) : ℤ :=
  squares (fun k => (if k = 0 then b else 0) + a k) j i -
    if i = 0 then b^(2^j) else 0

def correction (a : ℕ → ℤ) (b : ℤ) (j i : ℕ) : ℤ :=
  2*numerator a b j i - numerator a b (j+1) i

theorem correction_coeff {a : ℕ → ℤ} {f : ℤ[X]} {N : ℕ}
    (ha : ∀ i ≤ N, a i = f.coeff i) (b : ℤ) (j i : ℕ) (hi : i ≤ N) :
    (carryF 2 j (C b) f).coeff i - (carryF 2 (j+1) (C b) f).coeff i =
    (correction a b j i : ℚ) / 2^(j+1) := by
  have he (k : ℕ) :
      (carryF 2 k (C b) f).coeff i = (numerator a b k i : ℚ) / 2^k := by
    have hs := squares_coeff (f := C b + f) (N := N)
      (a := fun t => (if t = 0 then b else 0) + a t)
      (fun t ht => by simp only [coeff_add,coeff_C,ha t ht]) k i hi
    rw [numerator,hs,carryF,scaled,coeff_C_mul,rational,coe_mapRingHom,coeff_map,
      coeff_sub,← map_pow,coeff_C,Int.coe_castRingHom]
    simp [div_eq_inv_mul]
  rw [he,he,correction,pow_succ]
  push_cast
  ring

set_option maxHeartbeats 800000 in
theorem table_step (s : Fin 7) (b : Bool) (i : Fin 4) :
    4 ∣ twiceAux s i + correction (jet s) b.toNat 0 i - 2*jet (step s b) i ∧
    8 ∣ correction (jet s) b.toNat 1 i - 2*twiceAux (step s b) i := by
  revert s b i
  decide +kernel

theorem table_initial (i : Fin 4) :
    4 ∣ correction (jet 0) 1 0 i - correction (jet 0) 0 0 i - 2*jet 0 i ∧
    8 ∣ correction (jet 0) 1 1 i - correction (jet 0) 0 1 i - 2*twiceAux 0 i := by
  revert i
  decide +kernel

theorem jet_bit (s : Fin 7) (i : Fin 4) :
    jet s i = 0 ∨ jet s i = 1 := by
  revert s i
  decide +kernel

end WittCarryAtlas.Binary
