import Std

/-! RR20. Double counting incidence and weighting residual signs. -/
namespace WittCarryAtlas.RR20

variable {Site Support : Type}

def hit (uses : Site → Support → Bool) (p : Site) (s : Support) : Nat :=
  if uses p s then 1 else 0

def incidence (uses : Site → Support → Bool) (ss : List Support) (p : Site) : Nat :=
  (ss.map (hit uses p)).sum

def sizeOn (uses : Site → Support → Bool) (ps : List Site) (s : Support) : Nat :=
  (ps.map (fun p => hit uses p s)).sum

private theorem split (uses : Site → Support → Bool) (ps : List Site)
    (s : Support) (ss : List Support) :
    (ps.map (incidence uses (s :: ss))).sum =
    sizeOn uses ps s + (ps.map (incidence uses ss)).sum := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    unfold incidence sizeOn
    simp only [List.map_cons, List.sum_cons]
    omega

/-- For any incidence matrix with k sites per support, the site
frequencies sum to k times the number of supports. -/
theorem double_count (uses : Site → Support → Bool) (ps : List Site)
    (ss : List Support) (k : Nat) (fixed : ∀ s ∈ ss, sizeOn uses ps s = k) :
    (ps.map (incidence uses ss)).sum = k * ss.length := by
  induction ss with
  | nil =>
    clear fixed
    induction ps with
    | nil => simp
    | cons p ps ih => rw [List.map_cons, List.sum_cons, ih]; exact Nat.zero_add _
  | cons s ss ih =>
    rw [split, fixed s (by simp), ih (fun t h => fixed t (by simp [h])),
        List.length_cons, Nat.mul_succ, Nat.add_comm]

/-- Given uniformity and the RR19 counts, the grid incidence is forced. -/
theorem grid (uses : Site → Support → Bool) (ps : List Site) (ss : List Support)
    (sites : ps.length = 26244) (count : ss.length = 2008846980)
    (fixed : ∀ s ∈ ss, sizeOn uses ps s = 14)
    (n : Nat) (uniform : ∀ p ∈ ps, incidence uses ss p = n) :
    n = 1071630 := by
  have total := double_count uses ps ss 14 fixed
  have eq : ∀ l : List Site, (∀ p ∈ l, incidence uses ss p = n) →
      (l.map (incidence uses ss)).sum = l.length * n := by
    intro l
    induction l with
    | nil => simp
    | cons p l ih =>
      intro h
      rw [List.map_cons, List.sum_cons, h p (by simp),
          ih (fun q hq => h q (by simp [hq])), List.length_cons, Nat.succ_mul, Nat.add_comm]
  rw [eq ps uniform, sites, count] at total
  omega

abbrev Signs := Bool × Bool × Bool

def patterns : List Signs :=
  [(false,false,false), (false,false,true), (false,true,false), (false,true,true),
   (true,false,false), (true,false,true), (true,true,false), (true,true,true)]

/-- Number of full completions per line set from the RR19 classification. -/
def weight (e : Signs) : Nat :=
  if e.1 = e.2.1 ∧ e.1 = e.2.2 then 6 else 3

theorem sign_balance :
    (patterns.map weight).sum = 30 ∧
    ∀ (i : Fin 3) (b : Bool),
      ((patterns.filter (fun e =>
        (if i = 0 then e.1 else if i = 1 then e.2.1 else e.2.2) == b)).map weight).sum = 15 :=
  by decide +kernel

theorem checks :
    26244 * 1071630 = 14 * 2008846980 ∧
    48 * 0 + 42 * 382637520 + 36 * 558013050 + 6 * 1674039150 = 23 * 2008846980 ∧
    28123857720 + 46203480540 = 37 * 2008846980 := by decide +kernel

end WittCarryAtlas.RR20
