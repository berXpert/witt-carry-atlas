import Std

/-!
Finite product-memory certificate.  The most significant bit
is the first partner's answer.  The links to actual Witt orders are external.
For a summary computed before the partner is known, eight separate exact
answer decoders can always be packed into a single byte decoder.
-/
namespace WittCarryAtlas.ProductMemory

-- Partners 3, 15, 17, 25, 41, 46, 55, 56 in that order.
def ordinaryBytes : List Nat :=
  [0, 243, 206, 135, 204, 130, 174, 160, 240, 67, 190, 118, 12, 216, 11, 54,
   109, 84, 200, 153, 142, 51, 209, 92, 60, 97, 16, 7, 211, 239, 62, 91,
   255, 126, 238, 113, 76, 223, 111, 58, 251, 2, 27, 122, 59, 162, 229, 230,
   45, 254, 88, 117, 116, 85, 46, 201, 150, 63, 75, 154, 31, 188, 50, 144,
   149, 242, 23, 99, 25, 28, 119, 131, 104, 57, 199, 33, 106, 78, 56, 43,
   159]

def ordinaryInverse : List Nat :=
  [0, 0, 41, 0, 0, 0, 0, 27, 0, 0, 0, 14, 12, 0, 0, 0,
   26, 0, 0, 0, 0, 0, 0, 66, 0, 68, 0, 42, 69, 0, 0, 60,
   0, 75, 0, 0, 0, 0, 0, 0, 0, 0, 0, 79, 0, 48, 54, 0,
   0, 0, 62, 21, 0, 0, 15, 0, 78, 73, 39, 44, 24, 0, 30, 57,
   0, 0, 0, 9, 0, 0, 0, 0, 0, 0, 0, 58, 36, 0, 77, 0,
   0, 0, 0, 0, 17, 53, 0, 0, 50, 0, 0, 31, 23, 0, 0, 0,
   0, 25, 0, 67, 0, 0, 0, 0, 72, 0, 76, 0, 0, 16, 0, 38,
   0, 35, 0, 0, 52, 51, 11, 70, 0, 0, 43, 0, 0, 0, 33, 0,
   0, 0, 5, 71, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 20, 0,
   63, 0, 0, 0, 0, 64, 56, 0, 0, 19, 59, 0, 0, 0, 0, 80,
   7, 0, 45, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 0,
   0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 61, 0, 10, 0,
   0, 0, 0, 0, 0, 0, 0, 74, 18, 55, 0, 0, 4, 0, 2, 0,
   0, 22, 0, 28, 0, 0, 0, 0, 13, 0, 0, 0, 0, 0, 0, 37,
   0, 0, 0, 0, 0, 46, 47, 0, 0, 0, 0, 0, 0, 0, 34, 29,
   8, 0, 65, 1, 0, 0, 0, 0, 0, 0, 0, 40, 0, 0, 49, 32]

-- Partners 2, 3, 4, 5, 19, 25, 32, 43 in that order.
def modularBytes : List Nat :=
  [0, 252, 241, 250, 247, 240, 243, 76, 211, 136, 229, 152, 159, 254, 44, 160,
   11, 21, 90, 65, 216, 55, 123, 39, 51, 33, 175, 146, 214, 72, 236, 74,
   98, 222, 117, 125, 23, 89, 6, 13, 67, 162, 161, 172, 141, 224, 228, 232,
   173, 223, 154, 151, 156, 149, 45, 195, 79, 105, 80, 87, 218, 106, 102, 32,
   238, 62, 63, 116, 177, 158, 145, 131, 69, 201, 75, 37, 114, 56, 30, 2,
   4]

def modularInverse : List Nat :=
  [0, 0, 79, 0, 80, 0, 38, 0, 0, 0, 0, 16, 0, 39, 0, 0,
   0, 0, 0, 0, 0, 17, 0, 36, 0, 0, 0, 0, 0, 0, 78, 0,
   63, 25, 0, 0, 0, 75, 0, 23, 0, 0, 0, 0, 14, 54, 0, 0,
   0, 0, 0, 24, 0, 0, 0, 21, 77, 0, 0, 0, 0, 0, 65, 66,
   0, 19, 0, 40, 0, 72, 0, 0, 29, 0, 31, 74, 7, 0, 0, 56,
   58, 0, 0, 0, 0, 0, 0, 59, 0, 37, 18, 0, 0, 0, 0, 0,
   0, 0, 32, 0, 0, 0, 62, 0, 0, 57, 61, 0, 0, 0, 0, 0,
   0, 0, 76, 0, 67, 34, 0, 0, 0, 0, 0, 22, 0, 35, 0, 0,
   0, 0, 0, 71, 0, 0, 0, 0, 9, 0, 0, 0, 0, 44, 0, 0,
   0, 70, 27, 0, 0, 53, 0, 51, 11, 0, 50, 0, 52, 0, 69, 12,
   15, 42, 41, 0, 0, 0, 0, 0, 0, 0, 0, 0, 43, 48, 0, 26,
   0, 68, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
   0, 0, 0, 55, 0, 0, 0, 0, 0, 73, 0, 0, 0, 0, 0, 0,
   0, 0, 0, 8, 0, 0, 28, 0, 20, 0, 60, 0, 0, 0, 33, 49,
   45, 0, 0, 0, 46, 10, 0, 0, 47, 0, 0, 0, 30, 0, 64, 0,
   5, 2, 0, 6, 0, 0, 0, 4, 0, 0, 3, 0, 1, 0, 13, 0]

def ordinary (x : Fin 81) : Nat := ordinaryBytes.getD x.val 0

def modular (x : Fin 81) : Nat := modularBytes.getD x.val 0

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
theorem ordinary_roundtrip :
    ∀ x : Fin 81, ordinaryInverse.getD (ordinary x) 0 = x.val := by
  decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
theorem modular_roundtrip :
    ∀ x : Fin 81, modularInverse.getD (modular x) 0 = x.val := by
  decide +kernel

/-- A summary supporting exact recovery of an invertible observation
cannot identify two different inputs. -/
theorem summary_separates {S : Type} (encode : Fin 81 → S)
    (read : S → Nat) (obs : Fin 81 → Nat) (back : Nat → Nat)
    (recover : ∀ x, back (obs x) = x.val)
    (correct : ∀ x, read (encode x) = obs x)
    {a b : Fin 81} (h : encode a = encode b) : a = b := by
  have eq : obs a = obs b := (correct a).symm.trans ((congrArg read h).trans (correct b))
  exact Fin.ext ((recover a).symm.trans ((congrArg back eq).trans (recover b)))

/-- Removing the last input and swapping its image with the last output
restricts an injection to the smaller intervals. -/
private theorem capacity (n m : Nat) (f : Nat → Nat)
    (bound : ∀ i, i < n → f i < m)
    (sep : ∀ i j, i < n → j < n → f i = f j → i = j) : n ≤ m := by
  induction m generalizing n f with
  | zero =>
    by_cases h : 0 < n
    · have bad := bound 0 h
      omega
    · omega
  | succ m ih =>
    cases n with
    | zero => exact Nat.zero_le _
    | succ n =>
      let g := fun i => if f i = m then f n else f i
      have small : ∀ i, i < n → g i < m := by
        intro i hi
        have bi := bound i (by omega)
        have bn := bound n (by omega)
        have ne : f i ≠ f n := fun e => (Nat.ne_of_lt hi) (sep i n (by omega) (by omega) e)
        unfold g
        split <;> omega
      have distinct : ∀ i j, i < n → j < n → g i = g j → i = j := by
        intro i j hi hj eq
        have ni : f i ≠ f n := fun e => (Nat.ne_of_lt hi) (sep i n (by omega) (by omega) e)
        have nj : f j ≠ f n := fun e => (Nat.ne_of_lt hj) (sep j n (by omega) (by omega) e)
        apply sep i j (by omega) (by omega)
        by_cases ei : f i = m <;> by_cases ej : f j = m <;>
          simp [g, ei, ej] at eq <;> omega
      exact Nat.succ_le_succ (ih n g small distinct)

theorem state_lower_bound {m : Nat} (encode : Fin 81 → Fin m)
    (read : Fin m → Nat) (obs : Fin 81 → Nat) (back : Nat → Nat)
    (recover : ∀ x, back (obs x) = x.val)
    (correct : ∀ x, read (encode x) = obs x) : 81 ≤ m := by
  let f := fun i => if h : i < 81 then (encode ⟨i, h⟩).val else 0
  apply capacity 81 m f
  · intro i hi
    simpa only [f, dif_pos hi] using (encode ⟨i, hi⟩).isLt
  · intro i j hi hj he
    simp only [f, dif_pos hi, dif_pos hj] at he
    have eq : encode ⟨i, hi⟩ = encode ⟨j, hj⟩ := Fin.ext he
    exact congrArg Fin.val (summary_separates encode read obs back recover correct eq)

theorem ordinary_states {m : Nat} (encode : Fin 81 → Fin m)
    (read : Fin m → Nat) (correct : ∀ x, read (encode x) = ordinary x) : 81 ≤ m :=
  state_lower_bound encode read ordinary (fun y => ordinaryInverse.getD y 0)
    ordinary_roundtrip correct

theorem modular_states {m : Nat} (encode : Fin 81 → Fin m)
    (read : Fin m → Nat) (correct : ∀ x, read (encode x) = modular x) : 81 ≤ m :=
  state_lower_bound encode read modular (fun y => modularInverse.getD y 0)
    modular_roundtrip correct

end WittCarryAtlas.ProductMemory
