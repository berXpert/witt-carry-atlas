import Models

namespace Chapter15.Units
open Chapter15.Cartier

def delay : Nat → Series → Series
  | 0, a => a
  | m+1, a => shift (delay m a)

def strip (m : Nat) (a : Series) : Series := fun i => a (m+i)
def align (m : Nat) (q : Models) : Models := ⟨strip m q.minus, strip m q.pos⟩

def observe (m : Nat) (u : Series) (q : Models) : Models :=
  ⟨delay m (mul q.minus u), delay m (mul q.pos u)⟩

theorem delay_at (m : Nat) (a : Series) (i : Nat) :
    delay m a (m+i) = a i := by
  induction m with
  | zero => simp [delay]
  | succ m ih => rw [Nat.succ_add, delay, shift, ih]

theorem delay_low {i m : Nat} (a : Series) (h : i < m) : delay m a i = 0 := by
  induction m generalizing i with
  | zero => omega
  | succ m ih =>
    cases i with
    | zero => rfl
    | succ i => rw [delay, shift, ih (by omega)]

theorem restore {a : Series} {c : Nat} (ha : First a c) : delay c (strip c a) = a := by
  funext i
  by_cases h : i < c
  · rw [delay_low _ h, ha.1 i h]
  · obtain ⟨j, rfl⟩ : ∃ j, i = c+j := ⟨i-c, by omega⟩
    rw [delay_at]
    rfl

theorem mul_shift (a b : Series) : mul (shift a) b = shift (mul a b) := by
  funext i
  cases i with
  | zero => rw [mul_head, shift, shift]; grind
  | succ n =>
    rw [mul_step, shift, shift, show tail (shift a) = a by rfl]
    grind

theorem mul_delay (n : Nat) (a b : Series) : mul (delay n a) b = delay n (mul a b) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [delay, delay, mul_shift, ih]

theorem observe_series {a : Series} {c : Nat} (ha : First a c) (u : Series) (m : Nat) :
    delay m (mul a u) = delay (m+c) (mul (strip c a) u) := by
  conv => lhs; rw [← restore ha, mul_delay]
  induction m with
  | zero => simp [delay]
  | succ m ih => rw [Nat.succ_add, delay, delay, ih]

theorem observed_head {a u : Series} {c : Nat} (ha : First a c) (hu : IsUnit u) (m : Nat) :
    First (delay m (mul a u)) (m+c) := by
  rw [observe_series ha]
  refine ⟨fun i hi => delay_low _ hi, ?_⟩
  have hh := delay_at (m+c) (mul (strip c a) u) 0
  rw [Nat.add_zero, mul_head] at hh
  rw [hh]
  exact product_nonzero _ _ ha.2 hu

theorem observed_align {q : Models} {c : Nat} (hm : First q.minus c) (hp : First q.pos c)
    (u : Series) (m : Nat) :
    align (m+c) (observe m u q) = factor (align c q) u := by
  have hs (a : Series) : strip (m+c) (delay (m+c) a) = a := funext (delay_at _ _)
  simp only [align, observe, observe_series hm, observe_series hp, hs, factor]

theorem shifted_criterion {q t : Models} {c d : Nat}
    (hm : First q.minus c) (hp : First q.pos c) (hq : IsUnit (R (align c q)))
    (hn : First t.minus d) (hr : First t.pos d) (ht : IsUnit (R (align d t)))
    {u v : Series} (hu : IsUnit u) (hv : IsUnit v) (m l n : Nat) :
    Rel n (align (m+c) (observe m u q)) (align (l+d) (observe l v t)) ↔
      Agree n (H (align c q)) (H (align d t)) := by
  rw [observed_align hm hp, observed_align hn hr,
    criterion n (factor_unit hq hu) (factor_unit ht hv), H_factor hq hu, H_factor ht hv]

end Chapter15.Units
