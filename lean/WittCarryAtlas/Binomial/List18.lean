import WittCarryAtlas.Binomial.Seeds18

/-! # Leading discrepancy transport along any list of ternary unit pairs

Precision is exclusive. The actual shift in degree is three times gain.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.List18
open Witt Ternary Transport18 Response18 Seeds18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
abbrev Pairs := List (𝔽 × 𝔽)

def Units (l : Pairs) : Prop := ∀ t ∈ l, t.1 ≠ 0 ∧ t.2 ≠ 0

def run (w : List 𝔽) (l : Pairs) :=
  w ++ l.flatMap (fun t => [t.1,t.2])

def trit (β : 𝔽) (l : Pairs) := β - (l.map Prod.fst).sum

def E (w : List 𝔽) (β : 𝔽) := C β * B w - A w^2

def gain (m : ℕ) (l : Pairs) := 5*m*(3^l.length-1)

def factor (x β : 𝔽) : Pairs → 𝔽
  | [] => 1
  | (a,b)::l => a*x*(1+b*(β-a)) * factor x (β-a) l

/-- An actual prefix at which the updated trit opposes the second digit. -/
def Hit (β : 𝔽) (l : Pairs) :=
  ∃ (u : Pairs) (a b : 𝔽) (v : Pairs), l = u ++ (a,b)::v ∧ trit β u - a = -b

variable {w : List 𝔽} {m n i j : ℕ} {a b c d e x β : 𝔽} {l : Pairs} {p q : 𝒫}

private theorem split (h : Units ((a,b)::l)) : a ≠ 0 ∧ b ≠ 0 ∧ Units l := by
  have ht := h (a,b) (List.mem_cons_self)
  exact ⟨ht.1,ht.2,fun t ht => h t (List.mem_cons_of_mem _ ht)⟩

theorem run_cons (w : List 𝔽) (a b : 𝔽) (l : Pairs) :
    run w ((a,b)::l) = run (w++[a]++[b]) l := by simp [run]

theorem trit_cons (β a b : 𝔽) (l : Pairs) :
    trit β ((a,b)::l) = trit (β-a) l := by
  simp only [trit,List.map_cons,List.sum_cons]
  ring

theorem gain_formula (m : ℕ) (l : Pairs) :
    gain m l + 5*m = 5*m*3^l.length := by
  have hp : 1 ≤ 3^l.length := Nat.one_le_pow _ _ (by decide)
  unfold gain
  conv_lhs => rhs; rw [← mul_one (5*m)]
  rw [← mul_add,Nat.sub_add_cancel hp]

theorem gain_cons (m : ℕ) (a b : 𝔽) (l : Pairs) :
    gain m ((a,b)::l) = 10*m + gain (3*m) l := by
  have h := gain_formula m ((a,b)::l)
  rw [List.length_cons,pow_succ] at h
  have g := gain_formula (3*m) l
  rw [show 5*m*(3^l.length*3) = 5*(3*m)*3^l.length by ring] at h
  omega

theorem precision (h : Start w m x β) (hn : n ≤ 17*m-1) (l : Pairs) :
    n+3*gain m l ≤ 17*(m*3^l.length)-1 := by
  have hm := h.pos
  have hg := gain_formula m l
  rw [mul_assoc] at hg
  omega

theorem regenerate (h : Start w m x β) (hl : Units l) :
    Start (run w l) (m*3^l.length) x (trit β l) := by
  induction l generalizing w m β with
  | nil => simpa [run,trit] using h
  | cons t l ih =>
    obtain ⟨a,b⟩ := t
    obtain ⟨ha,hb,ht⟩ := split hl
    rw [run_cons,trit_cons,List.length_cons,pow_succ,
      show m*(3^l.length*3) = 3*m*3^l.length by ring]
    exact ih (h.next ha hb) ht

/-- The complete leading window, even if an intermediate multiplier vanishes. -/
theorem transport (h : Start w m x β) (hl : Units l) (hn : n ≤ 17*m-1) :
    Rel (E (run w l) (trit β l)) (T (factor x β l) (gain m l)*E w β) (n+3*gain m l) := by
  induction l generalizing w m n β with
  | nil => simpa [run,trit,T,factor,gain] using Rel.refl (E w β) n
  | cons t l ih =>
    obtain ⟨a,b⟩ := t
    obtain ⟨ha,hb,ht⟩ := split hl
    have hm := h.pos
    have hr := ih (h.next ha hb) ht (show n+30*m ≤ 17*(3*m)-1 by omega)
    rw [run_cons,trit_cons,gain_cons,show n+3*(10*m+gain (3*m) l) =
      n+30*m+3*gain (3*m) l by omega]
    apply hr.trans
    have hs := shift (leading (h.windows ha hb) hn) (factor x (β-a) l) (gain (3*m) l)
    convert hs using 1
    unfold T E
    rw [factor,map_mul,Nat.mul_add 3,pow_add]
    ring

private theorem hit_cons :
    Hit β ((a,b)::l) ↔ β-a = -b ∨ Hit (β-a) l := by
  constructor
  · rintro ⟨u,c,d,v,hf,he⟩
    cases u with
    | nil =>
      simp only [List.nil_append,List.cons.injEq,Prod.mk.injEq] at hf
      obtain ⟨⟨rfl,rfl⟩,_⟩ := hf
      exact Or.inl (by simpa [trit] using he)
    | cons t u =>
      obtain ⟨a',b'⟩ := t
      simp only [List.cons_append,List.cons.injEq,Prod.mk.injEq] at hf
      obtain ⟨⟨rfl,rfl⟩,hf⟩ := hf
      rw [trit_cons] at he
      exact Or.inr ⟨u,c,d,v,hf,he⟩
  · rintro (he|⟨u,c,d,v,hf,he⟩)
    · exact ⟨[],a,b,l,rfl,by simpa [trit] using he⟩
    · exact ⟨(a,b)::u,c,d,v,by rw [List.cons_append,hf],by rwa [trit_cons]⟩

theorem factor_zero (hx : x ≠ 0) (hl : Units l) : factor x β l = 0 ↔ Hit β l := by
  induction l generalizing β with
  | nil => simp [factor,Hit]
  | cons t l ih =>
    obtain ⟨a,b⟩ := t
    obtain ⟨ha,hb,ht⟩ := split hl
    have he := (show ∀ y z : 𝔽, y ≠ 0 → (1+y*z = 0 ↔ z = -y) by decide) b (β-a) hb
    rw [factor,mul_eq_zero,mul_eq_zero,or_iff_right (mul_ne_zero ha hx),he,ih ht,hit_cons]

/-- A zero class is exactly the vanishing of its noncube coefficients. -/
theorem criterion : Rel p 0 n ↔ ∀ i < n, ¬3 ∣ i → p.coeff i = 0 := by
  constructor
  · intro h i hi hd
    simpa using h.read hi hd
  · intro h
    refine ⟨contract 3 p,?_⟩
    rw [sub_zero]
    apply Van.of_eq
    intro i hi
    rw [← expand_cube,coeff_expand (by decide : 0 < 3)]
    split
    · rename_i hd
      rw [coeff_contract (by decide : 3 ≠ 0), Nat.div_mul_cancel hd]
    · exact h i hi (by assumption)

theorem read_shift (h : Rel q (T x j*p) (n+3*j)) (hi : i < n) (hd : ¬3 ∣ i) :
    q.coeff (i+3*j) = x*p.coeff i := by
  rw [h.read (show i+3*j < n+3*j by omega) (by omega),T,mul_assoc,
    coeff_C_mul,coeff_X_pow_mul]

theorem reflect_zero (h : Rel q (T x j*p) (n+3*j)) :
    Rel q 0 (n+3*j) ↔ x = 0 ∨ Rel p 0 n := by
  constructor
  · intro hz
    by_cases hx : x = 0
    · exact Or.inl hx
    right
    apply criterion.mpr
    intro i hi hd
    have hc := criterion.mp hz (i+3*j) (by omega) (by omega)
    rw [read_shift h hi hd] at hc
    exact (mul_eq_zero.mp hc).resolve_left hx
  · rintro (rfl|hp)
    · simpa [T] using h
    · exact h.trans (by simpa only [mul_zero] using shift hp x j)

/-- Exact vanishing test for the transported class in the guaranteed window. -/
theorem vanishes (h : Start w m x β) (hl : Units l) (hn : n ≤ 17*m-1) :
    Rel (E (run w l) (trit β l)) 0 (n+3*gain m l) ↔ Hit β l ∨ Rel (E w β) 0 n := by
  rw [reflect_zero (transport h hl hn), factor_zero h.sign hl]

/-- A first visible noncube coefficient moves to exactly the translated
degree and is multiplied by the complete signed product. -/
theorem first_visible (h : Start w m x β) (hl : Units l) (hs : ¬Hit β l)
    (hi : i < 17*m-1) (hd : ¬3 ∣ i) (hz : Rel (E w β) 0 i) (hc : (E w β).coeff i ≠ 0) :
    let k := i+3*gain m l
    let q := E (run w l) (trit β l)
    Rel q 0 k ∧ ¬3 ∣ k ∧ q.coeff k = factor x β l*(E w β).coeff i ∧ q.coeff k ≠ 0 := by
  have ht := read_shift (transport h hl (show i+1 ≤ 17*m-1 by omega))
    (Nat.lt_succ_self i) hd
  have hx := mt (factor_zero (β:=β) h.sign hl).mp hs
  exact ⟨(vanishes h hl hi.le).mpr (Or.inr hz), by omega,
    ht,ht.trans_ne (mul_ne_zero hx hc)⟩

theorem run_append (w : List 𝔽) (u v : Pairs) :
    run w (u++v) = run (run w u) v := by simp [run]

theorem trit_append (β : 𝔽) (u v : Pairs) :
    trit β (u++v) = trit (trit β u) v := by
  simp only [trit,List.map_append,List.sum_append]
  ring

/-- A suffix with a zero multiplier can start at the full precision of
its own scale, without any earlier discrepancy observation. -/
theorem restart (h : Start w m x β) {u v : Pairs} (hu : Units u) (hv : Units v)
    (hz : Hit (trit β u) v) :
    Rel (E (run w (u++v)) (trit β (u++v))) 0
      (17*(m*3^u.length)-1+3*gain (m*3^u.length) v) := by
  rw [run_append,trit_append]
  exact (vanishes (regenerate h hu) hv le_rfl).mpr (Or.inl hz)

/-- Exact precision recovered by restarting after u. -/
theorem restart_precision (hm : 1 ≤ m) (u v : Pairs) :
    17*(m*3^u.length)-1+3*gain (m*3^u.length) v =
      17*m-1+3*gain m (u++v)+2*m*(3^u.length-1) := by
  have h1 := gain_formula (m*3^u.length) v
  have h2 := gain_formula m (u++v)
  have hp : 1 ≤ 3^u.length := Nat.one_le_pow _ _ (by decide)
  have h3 : 2*m*(3^u.length-1)+2*m = 2*m*3^u.length := by
    conv_lhs => rhs; rw [← mul_one (2*m)]
    rw [← mul_add,Nat.sub_add_cancel hp]
  rw [List.length_append,pow_add] at h2
  rw [mul_assoc,← mul_assoc m] at h2
  rw [mul_assoc] at h1
  rw [mul_assoc 2 m (3^u.length)] at h3
  have h4 : 0 < m*3^u.length := by positivity
  omega

def seed (z : ℕ) (c a b d e : 𝔽) : List 𝔽 := List.replicate z 0 ++ [c,a,b,d,e]

/-- No finite seed verification. Each following pair contributes its
first digit to the subtraction in the second leading trit. -/
theorem word_start (z : ℕ) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : d ≠ 0) (he : e ≠ 0) (hl : Units l) :
    Start (run (seed z c a b d e) l) (3*3^l.length) (-c) (trit (c-a-d) l) :=
  regenerate (five_units z hc ha hb hd he) hl

theorem word_transport (z : ℕ) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : d ≠ 0) (he : e ≠ 0) (hl : Units l) (hn : n ≤ 50) :
    let w := seed z c a b d e
    let β := c-a-d
    Rel (E (run w l) (trit β l))
      (T (factor (-c) β l) (gain 3 l)*E w β) (n+3*gain 3 l) :=
  transport (five_units z hc ha hb hd he) hl hn

theorem word_vanishes (z : ℕ) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : d ≠ 0) (he : e ≠ 0) (hl : Units l) (hn : n ≤ 50) :
    let w := seed z c a b d e
    let β := c-a-d
    Rel (E (run w l) (trit β l)) 0 (n+3*gain 3 l) ↔ Hit β l ∨ Rel (E w β) 0 n :=
  vanishes (five_units z hc ha hb hd he) hl hn

end WittCarryAtlas.Binomial.List18
