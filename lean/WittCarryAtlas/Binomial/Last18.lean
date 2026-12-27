import WittCarryAtlas.Binomial.List18

/-! # Last vanishing multiplier and the first window after restart -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Last18
open Witt Ternary Transport18 Response18 Seeds18 List18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {m n i j k : ℕ} {a b c d e x β : 𝔽}
variable {l u v : Pairs} {p q f g : 𝒫}

/-- Zero-based last opposing index. A later hit always takes priority. -/
def lastIndex (β : 𝔽) : Pairs → Option ℕ
  | [] => none
  | (a,b)::l =>
    match lastIndex (β-a) l with
    | some k => some (k+1)
    | none => if β-a = -b then some 0 else none

private theorem split (h : Units ((a,b)::l)) : a ≠ 0 ∧ b ≠ 0 ∧ Units l := by
  have ht := h (a,b) List.mem_cons_self
  exact ⟨ht.1,ht.2,fun t hh => h t (List.mem_cons_of_mem _ hh)⟩

theorem no_hit (hl : Units l) : lastIndex β l = none ↔ ¬Hit β l := by
  rw [← factor_zero (x:=1) one_ne_zero hl]
  induction l generalizing β with
  | nil => simp [lastIndex,factor]
  | cons t l ih =>
    obtain ⟨a,b⟩ := t
    obtain ⟨ha,hb,ht⟩ := split hl
    have he := (show ∀ y z : 𝔽, y ≠ 0 → (1+y*z = 0 ↔ z = -y) by decide) b (β-a) hb
    rw [factor,mul_eq_zero,mul_eq_zero,or_iff_right (mul_ne_zero ha one_ne_zero),
      he,not_or,← ih ht,lastIndex]
    cases lastIndex (β-a) l <;> simp

/-- The returned position has an opposing pair and a clean suffix. -/
theorem locate (hl : Units l) (hk : lastIndex β l = some k) :
    ∃ (u : Pairs) (a b : 𝔽) (v : Pairs),
      l = u ++ (a,b)::v ∧ u.length = k ∧ trit β u - a = -b ∧ ¬Hit (trit β u-a) v := by
  induction l generalizing β k with
  | nil => simp [lastIndex] at hk
  | cons t l ih =>
    obtain ⟨a,b⟩ := t
    have ht := (split hl).2.2
    rw [lastIndex] at hk
    cases he : lastIndex (β-a) l with
    | none =>
      rw [he] at hk
      by_cases hz : β-a = -b
      · simp [hz] at hk
        exact ⟨[],a,b,l,rfl,hk,by simpa [trit] using hz,
          by simpa [trit] using (no_hit ht).mp he⟩
      · simp [hz] at hk
    | some i =>
      simp only [he,Option.some.injEq] at hk
      obtain ⟨u,c,d,v,heq,hu,hz,hs⟩ := ih ht he
      exact ⟨(a,b)::u,c,d,v,by rw [List.cons_append,heq],
        by rw [List.length_cons,hu,hk],by rwa [trit_cons],by rwa [trit_cons]⟩

private theorem parts (h : Units (u++v)) : Units u ∧ Units v :=
  ⟨fun t ht => h t (List.mem_append.mpr (.inl ht)),
   fun t ht => h t (List.mem_append.mpr (.inr ht))⟩

def cutoffLast (m : ℕ) (l : Pairs) (k : ℕ) :=
  17*m-1 + 3*gain m l + 2*m*(3^k-1)

theorem last_zero (h : Start w m x β) (hl : Units l) (hk : lastIndex β l = some k) :
    Rel (E (run w l) (trit β l)) 0 (cutoffLast m l k) := by
  obtain ⟨u,a,b,v,rfl,rfl,ha,_⟩ := locate hl hk
  obtain ⟨hu,hv⟩ := parts hl
  rw [cutoffLast,← restart_precision h.pos]
  exact restart h hu hv ⟨[],a,b,v,rfl,by simpa [trit] using ha⟩

/-- No word assumptions beyond arbitrary initial zeros and nonzero digits. -/
theorem word_last_zero (z : ℕ) (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : d ≠ 0) (he : e ≠ 0) (hl : Units l) (hk : lastIndex (c-a-d) l = some k) :
    Rel (E (run (seed z c a b d e) l) (trit (c-a-d) l)) 0 (cutoffLast 3 l k) :=
  last_zero (five_units z hc ha hb hd he) hl hk

/-- The wider input is evaluated on representatives of P=A² and B. -/
def innerQ (a b : 𝔽) (p q : 𝒫) := C a*p^2-C b*(q-C a*p)^2

/-- Both lifted jets agree below 18m. Above that only their classes matter. -/
def Data (m : ℕ) (p f : 𝒫) :=
  Van (p-f) (18*m) ∧ Rel p f (21*m-1)

theorem data_iff :
    Data m p f ↔ (∀ i < 18*m, p.coeff i = f.coeff i) ∧
      (∀ i < 21*m-1, ¬3 ∣ i → p.coeff i = f.coeff i) := by
  constructor
  · rintro ⟨hv,hr⟩
    exact ⟨hv.eq,fun _ hi hd => hr.read hi hd⟩
  · rintro ⟨hv,hr⟩
    refine ⟨Van.of_eq hv,?_⟩
    have hh : Rel (p-f) 0 (21*m-1) := criterion.mpr (by
      intro i hi hd
      rw [coeff_sub,hr i hi hd,sub_self])
    simpa only [Rel,sub_zero] using hh

/-- A hidden cube part of the difference can only meet a noncube part
of the sum at or above the output cutoff. -/
theorem square_data (hm : 1 ≤ m) (hp : Van p (12*m)) (hc : Rel p 0 (15*m-1))
    (hd : Data m p f) : Rel (p^2) (f^2) (33*m-1) := by
  obtain ⟨hv,r,hr⟩ := hd
  have ht : Van (r^3) (18*m) := by simpa using hv.sub (hr.cut (by omega))
  have hf : Van f (12*m) := by simpa using hp.sub (hv.cut (by omega))
  obtain ⟨s,hs⟩ := hc
  rw [sub_zero] at hs
  have hu : Van (p+f-(s+s)^3) (15*m-1) := by
    rw [add_pow_char]
    convert (hs.add hs).sub (hv.cut (show 15*m-1 ≤ 18*m by omega)) using 1
    ring
  refine ⟨r*(s+s),?_⟩
  rw [mul_pow]
  convert ((hr.mul (hp.add hf)).cut (show 33*m-1 ≤ 21*m-1+12*m by omega)).add
    ((ht.mul hu).cut (by omega)) using 1
  ring

theorem sufficient (h : Start w m x β) (ha : a ≠ 0)
    (hp : Data m (A w^2) p) (hq : Data m (B w) q) (b : 𝔽) :
    Rel (innerQ a b (A w^2) (B w)) (innerQ a b p q) (33*m-1) := by
  have hy : Data m (B w-C a*A w^2) (q-C a*p) := by
    refine ⟨?_,hq.2.sub (hp.2.scale a)⟩
    convert hq.1.sub (hp.1.left (C a)) using 1
    ring
  have he : A (w++[a]) = B w-C a*A w^2 := U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha))
  rw [← he] at hy
  have ht := square_data h.pos (h.first_low ha) (h.first_class ha) hy
  rw [he] at ht
  exact ((square_data h.pos ((h.low.1.pow 2).cut (by omega)) h.square_class hp).scale a).sub
    (ht.scale b)

/-- Apply the wider law only at the selected pair, then the leading law
through the entire suffix. No cancellation assumption is needed here. -/
theorem wide_tail (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0) (hv : Units v)
    (hp : Data m (A w^2) p) (hq : Data m (B w) q) :
    Rel (E (run w ((a,b)::v)) (trit β ((a,b)::v)))
      (T (factor x (β-a) v*x) (6*m+gain (3*m) v)*innerQ a b p q)
      (33*m-1 + 3*(6*m+gain (3*m) v)) := by
  have hm := h.pos
  have hr := transport (h.next ha hb) hv (show 51*m-1 ≤ 17*(3*m)-1 by omega)
  have ht := shift (sufficient h ha hp hq b) x (6*m)
  rw [show 33*m-1+3*(6*m) = 51*m-1 by omega] at ht
  have hh := shift ((wide (h.windows ha hb)).trans ht) (factor x (β-a) v) (gain (3*m) v)
  rw [run_cons,trit_cons,show 33*m-1 + 3*(6*m+gain (3*m) v) =
    51*m-1+3*gain (3*m) v by omega]
  apply hr.trans
  convert hh using 1
  unfold T
  rw [map_mul,Nat.mul_add 3,pow_add]
  ring

/-- The class and shifted coefficient at every prefix of a detected window. -/
theorem detect (hx : x ≠ 0) (h : Rel q (T x j*p) (n+3*j)) (hi : i ≤ n) :
    Rel q 0 (i+3*j) ↔ Rel p 0 i := by
  rw [reflect_zero (h.cut (show i+3*j ≤ n+3*j by omega)),or_iff_right hx]

/-- Read a first surviving term from any representatives matching the data. -/
theorem first_survivor (hx : x ≠ 0) (h : Rel q (T x j*p) (n+3*j))
    (hi : i < n) (hd : ¬3 ∣ i) (hz : Rel p 0 i) (hc : p.coeff i ≠ 0) :
    Rel q 0 (i+3*j) ∧ ¬3 ∣ i+3*j ∧
      q.coeff (i+3*j) = x*p.coeff i ∧ q.coeff (i+3*j) ≠ 0 := by
  have ht := read_shift h hi hd
  exact ⟨(detect hx h hi.le).mpr hz,by omega,ht,ht.trans_ne (mul_ne_zero hx hc)⟩

/-- The last opposing pair gives 4r more degrees, with r the scale
parameter immediately before that pair. The inner class is automatically
zero below 29r-1. Only the next noncube coefficients need testing. -/
theorem last_window (h : Start w m x β) (hl : Units l) (hk : lastIndex β l = some k) :
    ∃ (u : Pairs) (a b : 𝔽) (v : Pairs),
      l = u ++ (a,b)::v ∧ u.length = k ∧ trit β u-a = -b ∧
      let r := m*3^k
      let j := 6*r+gain (3*r) v
      let s := factor x (trit β u-a) v*x
      s ≠ 0 ∧ cutoffLast m l k = 29*r-1+3*j ∧
      ∀ p q, Data r (A (run w u)^2) p → Data r (B (run w u)) q →
        Rel (innerQ a b p q) 0 (29*r-1) ∧
        Rel (E (run w l) (trit β l)) (T s j*innerQ a b p q) (33*r-1+3*j) := by
  obtain ⟨u,a,b,v,rfl,rfl,hz,hs⟩ := locate hl hk
  obtain ⟨hu,ht⟩ := parts hl
  obtain ⟨ha,hb,hv⟩ := split ht
  have he := regenerate h hu
  have hm := he.pos
  have hx := mul_ne_zero (mt (factor_zero h.sign hv).mp hs) h.sign
  have eq : cutoffLast m (u++(a,b)::v) u.length =
      29*(m*3^u.length)-1+3*(6*(m*3^u.length)+gain (3*(m*3^u.length)) v) := by
    rw [cutoffLast,← restart_precision h.pos,gain_cons]
    omega
  refine ⟨u,a,b,v,rfl,rfl,hz,hx,eq,?_⟩
  intro p q hp hq
  have hw := wide_tail he ha hb hv hp hq
  rw [← run_append,← trit_append] at hw
  have hn := last_zero h hl hk
  rw [eq] at hn
  exact ⟨(detect hx hw (show 29*(m*3^u.length)-1 ≤ 33*(m*3^u.length)-1 by omega)).mp hn,hw⟩


/-- Five pairs following 21111, before the last two pairs of the
third-scale witnesses. Initial zeros are unrestricted. -/
def stem (z : ℕ) := run (seed z 2 1 1 1 1) [(2,1),(2,2),(1,1),(2,1),(2,1)]

def terminal (z : ℕ) (b : 𝔽) := E (run (stem z) [(1,1),(1,b)]) 1

theorem stem_start (z : ℕ) : Start (stem z) 729 1 0 := by
  let l : Pairs := [(2,1),(2,2),(1,1),(2,1),(2,1)]
  have hl : Units l := by simp [List18.Units,l]; decide
  have hs := word_start z (by decide : (2:𝔽) ≠ 0) one_ne_zero one_ne_zero
    one_ne_zero one_ne_zero hl
  rw [show trit (2-1-1) l = 0 by decide,show -(2:𝔽) = 1 by decide,
    show 3*3^l.length = 729 by decide] at hs
  exact hs

/-- The opposite digit forces silence at and beyond 101578. -/
theorem opposite (z : ℕ) : Rel (terminal z 2) 0 102788 := by
  let l : Pairs := [(1,1),(1,2)]
  have hl : Units l := by simp [List18.Units,l]; decide
  have ht := last_zero (stem_start z) hl (show lastIndex 0 l = some 1 by decide)
  rw [show trit 0 l = 1 by decide, show cutoffLast 729 l 1 = 102788 by decide] at ht
  exact ht

/-- The matching digit shifts the wider comparison by 78732. -/
theorem matching (z : ℕ) (hp : Data 729 (A (stem z)^2) p) (hq : Data 729 (B (stem z)) q) :
    Rel (terminal z 1) (T (-1) 26244 * innerQ 1 1 p q) (24056+3*26244) := by
  let v : Pairs := [(1,1)]
  have hv : Units v := by simp [List18.Units,v]
  have ht := wide_tail (stem_start z) one_ne_zero one_ne_zero hv hp hq
  rw [show trit 0 ((1,1)::v) = 1 by decide,show factor 1 (0-1) v*1 = -1 by decide,
    show 6*729+gain (3*729) v = 26244 by decide,show 33*729-1 = 24056 by decide] at ht
  exact ht

/-- Equivalence leaves exactly the inner class and one coefficient to check. -/
theorem at101578 (z : ℕ) (hp : Data 729 (A (stem z)^2) p) (hq : Data 729 (B (stem z)) q) :
    (Rel (terminal z 1) 0 101578 ∧ (terminal z 1).coeff 101578 = -1) ↔
    (Rel (innerQ 1 1 p q) 0 22846 ∧ (innerQ 1 1 p q).coeff 22846 = 1) := by
  have ht := matching z hp hq
  have hf := detect (by decide : (-1:𝔽) ≠ 0) ht (show 22846 ≤ 24056 by decide)
  have hc := read_shift ht (show 22846 < 24056 by decide) (by decide)
  rw [show 22846+3*26244 = 101578 by decide] at hf hc
  rw [hf,hc,neg_one_mul,neg_inj]

end WittCarryAtlas.Binomial.Last18
