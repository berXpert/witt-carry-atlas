import WittCarryAtlas.Ternary.FiniteCutoff

/-! # Exact natural-number encoding of arrays and truncated polynomial powers -/
open Polynomial

namespace WittCarryAtlas.Ternary.Rows
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {K L i j n R : ℕ}

def digit (R a i : ℕ) := a / R^i % R

def pack (R : ℕ) (f : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => pack R f n + f n * R^n

private theorem pack_sum (R n : ℕ) (f : ℕ → ℕ) :
    pack R f n = ∑ i ∈ Finset.range n, f i * R^i := by
  induction n with
  | zero => simp [pack]
  | succ n ih => rw [pack,ih,Finset.sum_range_succ]

private theorem pack_shift (R n : ℕ) (f : ℕ → ℕ) :
    pack R f (n+1) = f 0 + R * pack R (fun k => f (k+1)) n := by
  induction n with
  | zero => simp [pack]
  | succ n ih => rw [pack,ih,pack.eq_2 R (fun k => f (k+1)) n,pow_succ]; ring

theorem digit_pack {f : ℕ → ℕ} (hi : i < n) (hf : ∀ k < n, f k < R) :
    digit R (pack R f n) i = f i := by
  induction n generalizing i f with
  | zero => omega
  | succ n ih =>
    have h := hf 0 (by omega)
    rw [pack_shift]
    cases i with
    | zero => simp [digit,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt h]
    | succ i =>
      rw [digit,pow_succ',← Nat.div_div_eq_div_mul,Nat.add_mul_div_left _ _ (by omega),
        Nat.div_eq_of_lt h,zero_add]
      exact ih (f := fun k => f (k+1)) (by omega) (fun k hk => hf _ (by omega))

private theorem digit_eval {p : ℕ[X]} (hr : p.eval 1 < R) (i : ℕ) :
    digit R (p.eval R) i = p.coeff i := by
  let n := p.natDegree + 1 + i
  have hn : p.natDegree < n := by unfold n; omega
  rw [eval_eq_sum_range' hn,← pack_sum]
  apply digit_pack (by unfold n; omega)
  intro k hk
  apply lt_of_le_of_lt _ hr
  rw [eval_eq_sum_range' hn]
  simpa using Finset.single_le_sum (f := fun i => p.coeff i * 1^i)
    (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr hk)

private noncomputable def series (K : ℕ) (u : ℕ → ℕ) : ℕ[X] :=
  ∑ i ∈ Finset.range (K+1), monomial i (u i)

private theorem eval_series (K R : ℕ) (u : ℕ → ℕ) :
    (series K u).eval R = pack R u (K+1) := by
  simp [series,eval_finsetSum,eval_monomial,pack_sum]

private theorem coeff_series (hi : i ≤ K) (u : ℕ → ℕ) : (series K u).coeff i = u i := by
  rw [series,finsetSum_coeff,Finset.sum_eq_single_of_mem i (Finset.mem_range.mpr (by omega)),
    coeff_monomial_same]
  exact fun j _ hj => coeff_monomial_of_ne _ (Ne.symm hj)

private theorem pow_window {p q : ℤ[X]} (he : ∀ i ≤ K, p.coeff i = q.coeff i) (n : ℕ) :
    ∀ i ≤ K, (p^n).coeff i = (q^n).coeff i := by
  induction n with
  | zero => simp
  | succ n ih =>
    intro i hi
    rw [pow_succ,pow_succ,coeff_mul,coeff_mul]
    apply Finset.sum_congr rfl
    rintro ⟨a,b⟩ hab
    have h : a+b = i := Finset.mem_antidiagonal.mp hab
    dsimp only
    rw [ih a (by omega),he b (by omega)]


/-- Evaluation radix strictly above the sum of *all* output coefficients.
Thus a digit of the ordinary natural power is an exact coefficient. -/
def powerDigit (K n b : ℕ) (u : ℕ → ℕ) (i : ℕ) :=
  let R := (2*(K+2))^n + 1
  digit R ((b + pack R u (K+1))^n) i

variable {b : ℕ} {u : ℕ → ℕ} {p : ℤ[X]}

def Window (K : ℕ) (u : ℕ → ℕ) (p : ℤ[X]) :=
  p.coeff 0 = 0 ∧ ∀ i ≤ K, u i < 3 ∧ (u i : ℤ) = p.coeff i

theorem powerDigit_eq (hu : Window K u p) (hb : b < 3) (hi : i ≤ K) (n : ℕ) :
    (powerDigit K n b u i : ℤ) = ((C (b : ℤ) + p)^n).coeff i := by
  let q := C b + series K u
  have hq : (q^n).eval 1 < (2*(K+2))^n + 1 := by
    rw [eval_pow]
    apply Nat.lt_succ_of_le
    apply Nat.pow_le_pow_left
    rw [show q = C b + series K u from rfl,eval_add,eval_C,eval_series,pack_sum]
    have h : ∑ i ∈ Finset.range (K+1), u i ≤ ∑ _i ∈ Finset.range (K+1), 2 :=
      Finset.sum_le_sum fun i hi => Nat.le_of_lt_succ (hu.2 _ (Nat.le_of_lt_succ
        (Finset.mem_range.mp hi))).1
    simp at h ⊢
    omega
  have hh : ∀ k ≤ K, (q.map (Nat.castRingHom ℤ)).coeff k = (C (b : ℤ) + p).coeff k := by
    intro k hk
    simp [q,coeff_add,coeff_series hk,(hu.2 k hk).2,apply_ite]
  rw [← pow_window hh n i hi,← Polynomial.map_pow,coeff_map]
  have hd := digit_eval hq i
  rw [eval_pow,show q = C b + series K u from rfl,eval_add,eval_C,eval_series] at hd
  exact congrArg Nat.cast hd

def scale (L : ℕ) := 3^L

/-- Keep just the low positions after each cube, even if higher terms
of the exact power would be millions of bits long. -/
def cubeMod (m a : ℕ) : ℕ → ℕ
  | 0 => a % m
  | j+1 => (cubeMod m a j)^3 % m

theorem cubeMod_eq (m a j : ℕ) : cubeMod m a j = a^(3^j) % m := by
  induction j with
  | zero => simp [cubeMod]
  | succ j ih =>
    rw [cubeMod,ih,pow_succ 3 j,pow_mul,← Nat.pow_mod]

private theorem digit_mod (hi : i ≤ K) (R a : ℕ) :
    digit R (a % R^(K+1)) i = digit R a i := by
  unfold digit
  rw [← Nat.mod_mul_right_div_self,← pow_succ,Nat.mod_mod_of_dvd _
    (Nat.pow_dvd_pow R (Nat.succ_le_succ hi)),pow_succ,Nat.mod_mul_right_div_self]

def lowPower (K j b : ℕ) (u : ℕ → ℕ) (i : ℕ) :=
  let R := (2*(K+2))^(3^j) + 1
  digit R (cubeMod (R^(K+1)) (b + pack R u (K+1)) j) i

theorem lowPower_eq (hi : i ≤ K) (j b : ℕ) (u : ℕ → ℕ) :
    lowPower K j b u i = powerDigit K (3^j) b u i := by
  dsimp only [lowPower,powerDigit]
  rw [cubeMod_eq,digit_mod hi]

/-- Compute the scaled numerator before any reduction. -/
def scaledF (K L j b : ℕ) (u : ℕ → ℕ) (i : ℕ) :=
  if i = 0 then 0 else lowPower K j b u i * 3^(L-j)

theorem scaledF_eq (hu : Window K u p) (hb : b < 3) (hj : j ≤ L) (hi : i ≤ K) :
    (scaledF K L j b u i : ℚ) / scale L =
      (carryF 3 j (C (b : ℤ)) p).coeff i := by
  rw [carryF,scaled,coeff_C_mul,rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom,
    coeff_sub,← Polynomial.C_pow]
  by_cases hz : i = 0
  · subst i
    have hp := hu.1
    rw [coeff_zero_eq_eval_zero] at hp
    simp [scaledF,coeff_zero_eq_eval_zero,hp]
  rw [scaledF,if_neg hz,lowPower_eq hi,coeff_C,if_neg hz,sub_zero,← powerDigit_eq hu hb hi]
  push_cast
  unfold scale
  push_cast
  have h : (3:ℚ)^L = 3^(L-j) * 3^j := by rw [← pow_add,Nat.sub_add_cancel hj]
  rw [h]
  field_simp

end WittCarryAtlas.Ternary.Rows
