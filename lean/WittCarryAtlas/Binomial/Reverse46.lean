import WittCarryAtlas.Binomial.Reverse45

/-! # Recovering a signed ratio from one low input -/
noncomputable section
namespace WittCarryAtlas.Binomial.Reverse46
open Reverse40 Reverse41 Reverse42 Reverse45 Polynomial
local notation "𝔽" => ZMod 3

abbrev Slots := ℕ → 𝔽 × 𝔽

/-- Index zero denotes the first positive slot. -/
def seed : Slots
  | 0 => (1,0)
  | _+1 => (0,0)

def take (m : ℕ) (u : Slots) : Low m := fun i => u i.val
def probe (m : ℕ) := take m seed

def delta (p w : 𝔽) (u : Slots) : ℕ → 𝔽
  | 0 => p - e w*w
  | i+1 => mult p (e w)*(u i).1 + e w*(u i).2

def move (p w : 𝔽) (u : Slots) : Slots := fun i =>
  ((u i).1 + delta p w u i, (u i).2 + p*(u i).1)

def run (s : ℕ → Signed) : ℕ → Slots
  | 0 => seed
  | n+1 => move (digit s n) (z s (n+1)) (run s n)

variable {m j n : ℕ} {s t : ℕ → Signed}

theorem truncate (m : ℕ) (s : ℕ → Signed) (n : ℕ) :
    take m (run s n) = action m s n (probe m) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [run,action,Equiv.trans_apply,← ih]
    change _ = advance (digit s n) (z s (n+1)) (take m (run s n))
    funext i
    rcases i with ⟨_ | k,hi⟩
    · simp [take,move,advance,shift,delta]
    · simp [take,move,advance,shift,delta]

theorem entrance (s : ℕ → Signed) : (run s 1 0).2 = digit s 0 := by
  simp [run,move,seed]

theorem above (s : ℕ → Signed) (n i : ℕ) (hi : n < i) : run s n i = (0,0) := by
  induction n generalizing i with
  | zero => cases i with
    | zero => omega
    | succ => rfl
  | succ n ih =>
    cases i with
    | zero => omega
    | succ i => simp [run,move,delta,ih i (by omega),ih (i+1) (by omega)]

theorem top (s : ℕ → Signed) (n : ℕ) : (run s n n).2 = 0 := by
  cases n with
  | zero => rfl
  | succ n => simp [run,move,above s n (n+1) (by omega)]

theorem leading (s : ℕ → Signed) (n : ℕ) :
    (run s (n+1) (n+1)).1 =
      mult (digit s n) (e (z s (n+1))) * (run s n n).1 := by
  simp [run,move,delta,above s n (n+1) (by omega),top]

theorem nonzero (h : ∀ i < n, digit s i ≠ 0) : (run s n n).1 ≠ 0 := by
  induction n with
  | zero => exact one_ne_zero
  | succ n ih =>
    rw [leading,mult]
    exact mul_ne_zero (mul_ne_zero (h n (by omega))
      ((show ∀ w : 𝔽, 1+e w ≠ 0 by decide) _)) (ih (fun i hi => h i (by omega)))

theorem restore (s : ℕ → Signed) (n : ℕ) :
    (run s (n+1) (n+1)).1 = (1+e (z s (n+1)))*(run s (n+1) n).2 := by
  rw [leading,mult]
  change _ = _ * ((run s n n).2 + digit s n*(run s n n).1)
  rw [top]
  ring

theorem adjacent_slot (s : ℕ → Signed) (n : ℕ) :
    (run s (n+1) n).2 = r (z s (n+1))*(run s (n+1) (n+1)).1 := by
  rw [restore,← mul_assoc,(show ∀ w : 𝔽, r w*(1+e w)=1 by decide) _,one_mul]

def last (w y x b : 𝔽) : 𝔽 :=
  let a := (1+e w)*b
  decode w ((y*a-b*x)/(a^2))

private theorem local_read (p w a b : 𝔽) (hp : p ≠ 0) (ha : a ≠ 0) :
    last w (r (w+p)*a+p*b) (a+(mult p (e w)*b+e w*(r (w+p)*a))) (p*a) = p :=
  (show ∀ p w a b : 𝔽, p ≠ 0 → a ≠ 0 →
    last w (r (w+p)*a+p*b) (a+(mult p (e w)*b+e w*(r (w+p)*a))) (p*a) = p
    by decide +kernel) p w a b hp ha

theorem read_last (h : ∀ i < n+2, digit s i ≠ 0) :
    last (z s (n+2)) (run s (n+2) n).2 (run s (n+2) (n+1)).1
      (run s (n+2) (n+1)).2 = digit s (n+1) := by
  have hz : z s (n+1) = z s (n+2) + digit s (n+1) := by
    unfold z digit label
    rw [add_sub_cancel]
  have ha := adjacent_slot s n
  rw [hz] at ha
  rw [run]
  simp only [move,delta,top,zero_add,ha]
  exact local_read _ _ _ _ (h _ (by omega)) (nonzero (fun i hi => h i (by omega)))

theorem recover (hm : j ≤ m)
    (h : ∀ i < j, digit s i ≠ 0) (g : ∀ i < j, digit t i ≠ 0)
    (hz : z s j = z t j) (he : action m s j (probe m) = action m t j (probe m)) :
    ∀ i < j, digit s i = digit t i := by
  induction j with
  | zero => simp
  | succ n ih =>
    have eq (i : ℕ) (hi : i < m) : run s (n+1) i = run t (n+1) i := by
      rw [← truncate,← truncate] at he
      exact congrFun he ⟨i,hi⟩
    have hp : digit s n = digit t n := by
      cases n with
      | zero =>
        rw [← entrance,← entrance,eq 0 (by omega)]
      | succ n =>
        rw [← read_last h,← read_last g,hz,eq n (by omega),eq (n+1) (by omega)]
    have hprev : z s n = z t n := by
      have a : z s (n+1) = z s n - digit s n := dest _ _
      have b : z t (n+1) = z t n - digit t n := dest _ _
      rw [a,b,hp] at hz
      exact sub_left_inj.mp hz
    change perm m (digit s n) (z s (n+1)) (action m s n (probe m)) =
      perm m (digit t n) (z t (n+1)) (action m t n (probe m)) at he
    rw [hp,hz,Equiv.apply_eq_iff_eq] at he
    intro i hi
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
    · exact ih (by omega) (fun k hk => h k (by omega)) (fun k hk => g k (by omega))
        hprev he i hlt
    · exact hp

/-- Stable paths can have different cut degrees. Only the two terminal
constants, the suffix length and the chosen probe experiment are shared. -/
theorem probe_iff {d d' : ℕ} {A B U V : ℕ → Polynomial 𝔽} (hm : j ≤ m)
    (h : Reverse45.Path d j s A B) (g : Reverse45.Path d' j t U V)
    (hz : z s j = z t j) :
    action m s j (probe m) = action m t j (probe m) ↔
      X^(j+2) ∣ ratios d A B j - ratios d' U V j := by
  constructor
  · intro he
    exact (suffix h.degree g.degree h.track g.track hz).mpr
      (recover hm h.track.digit g.track.digit hz he)
  · intro hr
    rw [same_action h g hz hr m]

end WittCarryAtlas.Binomial.Reverse46
