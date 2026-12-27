import WittCarryAtlas.Binomial.Parent18

/-! # Parent information determined by an oriented child jet -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Child18
open Witt Ternary Recovery18 Parent18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b c s : 𝔽} {k i m n j : ℕ} {f g e p q : 𝒫}

/-- Inputs are the child's trigger and its two oriented polynomials. -/
def readA (s : 𝔽) (g e : 𝒫) := C s * contract 3 (e + g^2)

/-- A candidate for the second parent response given a digit. -/
def readB (b s : 𝔽) (g e : 𝒫) := C s * g + C b * (readA s g e)^2

private theorem subst_van (hp : Van p n) (hf : HasOrder f 1) : Van (p.comp f) n := by
  obtain ⟨r, hr⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp hp)
  rw [hr, mul_comp, pow_comp, X_comp]
  have h : Van f 1 := le_of_eq (Eq.symm hf)
  simpa using (h.pow n).right (r.comp f)

private theorem plus (hp : Van p n) (hq : Van (q-p) n) : Van q n := by
  simpa using hq.add hp

/-- Every coefficient agrees through index n-1 if the E jet has length
3n−2 and the square in the g jet has that precision. -/
theorem precision (hg : Van g j) (hm : j ≤ m) (hn : 3*n-2 ≤ m+j)
    (hp : Van (p-g) m) (hq : Van (q-e) (3*n-2)) (s : 𝔽) :
    Van (readA s p q - readA s g e) n := by
  have ht : Van ((q+p^2)-(e+g^2)) (3*n-2) := by
    convert hq.add ((hp.squares (plus hg (hp.cut hm)) hg).cut hn) using 1
    ring
  apply Van.of_eq
  intro i hi
  rw [readA, readA, coeff_C_mul, coeff_C_mul, coeff_contract (by decide : 3 ≠ 0),
    coeff_contract (by decide : 3 ≠ 0), ht.eq _ (by omega)]

private theorem parentFirst (hw : Parent w k) (hf : HasOrder f 1) :
    First ((A w).comp f) (36*k) ((A w).coeff (36*k)) := by
  have ha := depth_first w
  rw [hw.first] at ha
  exact ⟨subst_van ha.1 hf, leading (hasOrder_iff.mp ha.order).1 hf (by omega), ha.2.2⟩

/-- Extract the transformed first parent response from transformed child data.
The conclusion is equality of jets, without an inverse parameter. -/
theorem recover (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1) :
    let s := (A w).coeff (36*k)
    Van (readA s ((G w b k).comp f) ((E w b k).comp f) - (A w).comp f) (48*k) := by
  have ht := subst_van (hw.discrepancy hb) hf
  rw [sub_comp, sub_comp, mul_comp, C_comp, pow_comp, pow_comp] at ht
  have hs := unit_sq (parentFirst hw hf).2.2
  apply Van.of_eq
  intro i hi
  rw [readA, coeff_C_mul, coeff_contract (by decide : 3 ≠ 0), coeff_add, ht.eq _ (by omega),
    coeff_sub, sub_add_cancel, coeff_C_mul, ← expand_cube, coeff_expand_mul (by decide : 0 < 3),
    ← mul_assoc, ← sq, hs, one_mul]

/-- Recompute both orientation and trigger directly on the substituted child. -/
theorem child_only (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1) :
    let a := (A (w++[b])).comp f
    let d := (B (w++[b])).comp f
    Van (readA (d.coeff (108*k)) (orientG a d (108*k)) (orientE a d (108*k))
      - (A w).comp f) (48*k) := by
  have ht := hw.trigger hb
  obtain ⟨hs,hg,he⟩ := orient hf ht.order (by omega) (A (w++[b]))
  dsimp only
  rw [hg, he, hs, ht.2.1]
  exact recover hw hb hf

/-- A finite-window version. The output p,q are arbitrary representatives
of the two observed jets in the changed parameter. -/
theorem truncated (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1)
    (hn : n ≤ 48*k) (hm : 54*k ≤ m) (ht : 3*n-2 ≤ m+54*k)
    (hg : Van (p-(G w b k).comp f) m) (he : Van (q-(E w b k).comp f) (3*n-2)) :
    Van (readA ((A w).coeff (36*k)) p q - (A w).comp f) n := by
  have hB := (second_first w).1
  rw [hw.second] at hB
  have hA := (depth_first w).1.pow 2
  rw [hw.first] at hA
  have hG : Van (G w b k) (54*k) := by
    apply le_order_iff.mpr
    intro i hi
    rw [hw.read hb (by omega), le_order_iff.mp hB i hi,
      le_order_iff.mp hA i (by omega), mul_zero, sub_zero, mul_zero]
  exact (precision (subst_van hG hf) hm ht hg he _).trans ((recover hw hb hf).cut hn)

/-- With the actual digit, the corresponding candidate agrees below 84k. -/
theorem candidate (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1) :
    let s := (A w).coeff (36*k)
    Van (readB b s ((G w b k).comp f) ((E w b k).comp f) - (B w).comp f) (84*k) := by
  have ha := parentFirst hw hf
  have hr := recover hw hb hf
  have hq := hr.squares (plus ha.1 (hr.cut (by omega))) ha.1
  have ht := hw.trigger hb
  have h₁ := (subst_van ht.1 hf).cut (m := 84*k) (by omega)
  have h₂ := (hq.left (C b)).cut (m := 84*k) (by omega)
  have hs : (C ((A w).coeff (36*k)) : 𝒫)^2 = 1 := by
    rw [← map_pow, unit_sq ha.2.2, map_one]
  dsimp only
  rw [readB]
  convert h₁.add h₂ using 1
  conv_lhs =>
    lhs; lhs
    rw [G, orientG, ht.2.1, mul_comp, C_comp, ← mul_assoc, ← sq, hs, one_mul,
      add_comp, show A (w++[b]) = B w-C b*A w^2 from
        U_append_sign w (sq_eq_one_iff.mp (unit_sq hb)),
      sub_comp, mul_comp, C_comp, pow_comp]
  ring

/-- Changing the candidate digit changes the first possible index 72k
by exactly the digit difference. This is an algebraic ambiguity only. -/
theorem separation (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1)
    (hc : c ≠ b) :
    let s := (A w).coeff (36*k)
    let g := (G w b k).comp f
    let e := (E w b k).comp f
    First (readB c s g e - readB b s g e) (72*k) (c-b) := by
  have hk := depth_pos w
  rw [hw.first] at hk
  have ha := (parentFirst hw hf).congr (recover hw hb hf) (by omega)
  have hd := (ha.pow 2).scale (sub_ne_zero.mpr hc)
  rw [unit_sq ha.2.2, mul_one, show 2*(36*k) = 72*k by omega] at hd
  dsimp only
  rw [readB, readB, add_sub_add_left_eq_sub, ← sub_mul, ← map_sub]
  exact hd

/-- Support at the offsets L-3^r for r from 0 through j. -/
def Ladder (p : 𝒫) (L j : ℕ) :=
  ∀ i < L, p.coeff i ≠ 0 → ∃ r ≤ j, i+3^r=L

variable {L : ℕ}

private theorem Ladder.gap (hp : Ladder p L j) :
    Gap p (L-3^j) (L-3^j/3) := by
  intro i hi hn
  by_contra h
  obtain ⟨r,hr,he⟩ := hp i (hi.trans_le (Nat.sub_le _ _)) h
  rcases hr.eq_or_lt with rfl | hlt
  · omega
  have hh : 3^(r+1) ≤ 3^j := Nat.pow_le_pow_right (by decide) hlt
  rw [pow_succ] at hh
  omega

/-- The first slot and every subsequent cross coefficient below 2L-3^j. -/
theorem Ladder.square_read (hp : Ladder p L j) (hl : 3^j ≤ L) :
    (p^2).coeff (2*(L-3^j)) = p.coeff (L-3^j)^2 ∧
    ∀ i, L-3^j < i → i < L →
      (p^2).coeff (L-3^j+i) = -(p.coeff (L-3^j)*p.coeff i) := by
  have h0 : Van p (L-3^j) :=
    le_order_iff.mpr fun i hi => hp.gap i (hi.trans_le (Nat.sub_le_sub_left (Nat.div_le_self _ 3) L)) hi.ne
  constructor
  · rw [pow_two, two_mul, coeff_mul_of_order_ge h0 h0, pow_two]
  · intro i hi hi'
    exact square_gap hp.gap hi (by omega)

/-- The square moves the cutoff to 2L-3^j while preserving the offset set. -/
theorem Ladder.square (hp : Ladder p L j) (hl : 3^j ≤ L) :
    Ladder (p^2) (2*L-3^j) j := by
  have h0 : Van p (L-3^j) :=
    le_order_iff.mpr fun i hi => hp.gap i (hi.trans_le (Nat.sub_le_sub_left (Nat.div_le_self _ 3) L)) hi.ne
  intro i hi hn
  rcases lt_trichotomy i (2*(L-3^j)) with h | h | h
  · exact (hn (le_order_iff.mp (h0.pow 2) _ h)).elim
  · exact ⟨j, le_rfl, by omega⟩
  have hc := (hp.square_read hl).2 (i-(L-3^j)) (by omega) (by omega)
  rw [Nat.add_sub_of_le (by omega : L-3^j ≤ i)] at hc
  have hx : p.coeff (i-(L-3^j)) ≠ 0 := by
    intro hz
    exact hn (by rw [hc, hz, mul_zero, neg_zero])
  obtain ⟨r,hr,_⟩ := hp _ (by omega) hx
  exact ⟨r,hr,by omega⟩

/-- The actual unit update preserves this support pattern whenever
the parent responses satisfy the corresponding two input windows. -/
theorem unit_step (hb : b ≠ 0) (hl : 3^j ≤ L)
    (ha : Ladder (A w) L j) (hd : Ladder (B w) (2*L-3^j) j) :
    Ladder (A (w++[b])) (2*L-3^j) j := by
  rw [show A (w++[b]) = B w - C b*A w^2 from
    U_append_sign w (sq_eq_one_iff.mp (unit_sq hb))]
  intro i hi hn
  by_cases h : (B w).coeff i = 0
  · apply ha.square hl i hi
    intro hz
    exact hn (by rw [coeff_sub, coeff_C_mul, h, hz, mul_zero, sub_zero])
  exact hd i hi h

end WittCarryAtlas.Binomial.Child18
