import WittCarryAtlas.Witt.IntegralWord
import WittCarryAtlas.Witt.Nonvanishing
import Mathlib.Algebra.Polynomial.Reverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-!
# Reconstruction from the top of a single response

All power differences below are taken over the integers. The last old
ghost summand is the only one that can reach the predicted degree.
-/

noncomputable section

open Polynomial

namespace WittCarryAtlas.Geometry.Reconstruction

open Witt

variable {p : ℕ}

/-- Degree selected by the first disagreement at Witt index `i`. -/
def D (p n i : ℕ) : ℕ := p ^ n - p ^ i - (p - 1) * (n - i)

variable [hp : Fact p.Prime]

private theorem increment {n : ℕ} (hn : 0 < n) :
    p ^ (n+1) = p ^ n + (p-1) + (p-1)*(p^n-1) := by
  rw [pow_succ]
  have h1 := Nat.sub_add_cancel (show 1 ≤ p from hp.out.pos)
  have h2 := Nat.sub_add_cancel (Nat.one_lt_pow hn.ne' hp.out.one_lt).le
  nlinarith

private theorem accounting {i n : ℕ} (hi : 0 < i) (hin : i ≤ n) :
    D p n i + p ^ i + (p - 1) * (n - i) = p ^ n := by
  induction n, hin using Nat.le_induction with
  | base => simp [D]
  | succ n h ih =>
    have hstep := increment (p := p) (show 0 < n by omega)
    unfold D at *
    rw [show n + 1 - i = n - i + 1 by omega, Nat.mul_add, Nat.mul_one]
    omega

private theorem step {i n : ℕ} (hi : 0 < i) (hin : i ≤ n) :
    D p (n+1) i = (p-1) * (p^n-1) + D p n i := by
  have h1 := accounting (p := p) hi hin
  have h2 := accounting (p := p) hi (show i ≤ n + 1 by omega)
  rw [show n + 1 - i = n - i + 1 by omega, Nat.mul_add, Nat.mul_one] at h2
  have h3 := increment (p := p) (show 0 < n by omega)
  omega

/-- Consecutive selected indices strictly decrease throughout the digit range. -/
theorem D_succ_lt {n i : ℕ} (hi : 0 < i) (hin : i < n) :
    D p n (i+1) < D p n i := by
  have h₁ := accounting (p := p) hi hin.le
  have h₂ := accounting (p := p) (show 0 < i+1 by omega) (show i+1 ≤ n by omega)
  rw [show n-i = n-(i+1)+1 by omega, Nat.mul_succ] at h₁
  rw [increment hi] at h₂
  have := Nat.one_lt_pow hi.ne' hp.out.one_lt
  have h₃ := Nat.mul_pos (show 0 < p-1 by have := hp.out.one_lt; omega)
    (show 0 < p^i-1 by omega)
  omega

private theorem deficit {h : ℕ} (hh : 2 ≤ h) : 1 + (p-1)*h < p^h := by
  induction h, hh using Nat.le_induction with
  | base =>
    have := hp.out.one_lt
    nlinarith [Nat.sub_add_cancel (show 1 ≤ p from hp.out.pos)]
  | succ n h ih =>
    rw [increment (by omega : 0 < n), Nat.mul_succ]
    omega

/-- For a jump of length at least two, the extra degree loss is strict. -/
private theorem older {i j n : ℕ} (hi : 0 < i) (hij : i ≤ j) (hjn : j < n) :
    (p^(n+1-j)-1)*(p^j-1) + D p j i < D p (n+1) i := by
  have h1 := accounting (p := p) hi hij
  have h2 := accounting (p := p) hi (show i ≤ n + 1 by omega)
  rw [show n + 1 - i = n + 1 - j + (j-i) by omega, Nat.mul_add] at h2
  have h3 := deficit (p := p) (show 2 ≤ n+1-j by omega)
  have h4 : p^(n+1-j)*p^j = p^(n+1) := by rw [← pow_add, Nat.sub_add_cancel (by omega)]
  have h5 := Nat.one_lt_pow (by omega : j ≠ 0) hp.out.one_lt
  have h6 : (p^(n+1-j)-1)*(p^j-1) + p^(n+1-j) + p^j = p^(n+1)+1 := by
    have h7 : 1 ≤ p^(n+1-j) := by omega
    nlinarith [Nat.sub_add_cancel h5.le, Nat.sub_add_cancel h7]
  omega

/-- Telescoping one factor at a time also covers a zero difference. -/
private theorem power_diff {x y : ℤ[X]} {d e : ℕ}
    (hx : x.natDegree ≤ d) (hy : y.natDegree ≤ d)
    (cx : x.coeff d = -1) (cy : y.coeff d = -1)
    (he : (x-y).natDegree ≤ e) (m : ℕ) :
    (x^(m+1) - y^(m+1)).natDegree ≤ m*d+e ∧
    (x^(m+1) - y^(m+1)).coeff (m*d+e) =
      ↑(m+1 : ℕ) * (-1 : ℤ)^m * (x-y).coeff e := by
  induction m with
  | zero => simp [he]
  | succ m ih =>
    have h : x^(m+1+1) - y^(m+1+1) =
        x*(x^(m+1)-y^(m+1)) + y^(m+1)*(x-y) := by ring
    have hy' : (y^(m+1)).natDegree ≤ (m+1)*d :=
      natDegree_pow_le.trans (Nat.mul_le_mul_left _ hy)
    have ht : (m+1)*d+e = d+(m*d+e) := by ring
    rw [h]
    constructor
    · apply (natDegree_add_le _ _).trans
      exact max_le ((natDegree_mul_le.trans (Nat.add_le_add hx ih.1)).trans_eq ht.symm)
        (natDegree_mul_le.trans (Nat.add_le_add hy' he))
    · rw [coeff_add, coeff_mul_add_eq_of_natDegree_le hy' he, coeff_pow_of_natDegree_le hy,
        cy, ht, coeff_mul_add_eq_of_natDegree_le hx ih.1, cx, ih.2]
      push_cast
      ring

open WittVector

private theorem sum_top (w : List ℤ) {j : ℕ} (hj : 0 < j) :
    let f := (integralInput p w + teichmuller p X).coeff j
    f.natDegree ≤ p ^ j - 1 ∧ f.coeff (p ^ j - 1) = -1 := by
  obtain ⟨hd,hc⟩ := integral_response_top (p := p) (fun i => (1 :: w)[i]?.getD 0)
    (by simp) hj
  rw [leadingCoeff, hd] at hc
  dsimp only
  rw [response, coeff_sub, coeff_mk, coeff_eq_zero_of_natDegree_lt
    (show (C ((1 :: w)[j]?.getD 0)).natDegree < p^j-1 by
      rw [natDegree_C]
      have := Nat.one_lt_pow hj.ne' hp.out.one_lt
      omega), sub_zero] at hc
  rw [response, coeff_mk, natDegree_sub_C] at hd
  exact ⟨hd.le,hc⟩

private theorem ghost_difference (w v : List ℤ) (n : ℕ) {k : ℕ} (hk : 0 < k) :
    let x := integralInput p w + teichmuller p X
    let y := integralInput p v + teichmuller p X
    ∑ j ∈ Finset.range (n+1), (↑(p^j : ℕ) : ℤ) *
      (x.coeff j ^ (p^(n-j)) - y.coeff j ^ (p^(n-j))).coeff k = 0 := by
  have hz (u : List ℤ) : (ghostComponent n (integralInput p u)).coeff k = 0 := by
    rw [ghostComponent_apply, aeval_wittPolynomial, finsetSum_coeff]
    apply Finset.sum_eq_zero
    intro j _
    rw [← Nat.cast_pow, coeff_natCast_mul, coeff_eq_zero_of_natDegree_lt, mul_zero]
    simpa [integralInput, natDegree_pow] using hk
  have eq : (ghostComponent n (integralInput p w + teichmuller p X)).coeff k =
      (ghostComponent n (integralInput p v + teichmuller p X)).coeff k := by
    rw [map_add, map_add, coeff_add, coeff_add, hz, hz]
  rw [ghostComponent_apply, aeval_wittPolynomial, finsetSum_coeff, ghostComponent_apply,
    aeval_wittPolynomial, finsetSum_coeff] at eq
  dsimp only
  simp only [← Nat.cast_pow, coeff_natCast_mul] at eq
  simp only [coeff_sub, mul_sub, Finset.sum_sub_distrib]
  exact sub_eq_zero.mpr eq

/-- Even without assuming inequality at slot `i`, a common strict prefix
bounds the degree at every subsequent coordinate and determines the boundary
coefficient. The integral sign depends on the parity of the prime. -/
theorem integral_difference (w v : List ℤ) {i n : ℕ} (hi : 0 < i) (hin : i ≤ n)
    (hpre : ∀ j < i, (1 :: w)[j]?.getD 0 = (1 :: v)[j]?.getD 0) :
    let δ := (integralInput p w + teichmuller p X).coeff n -
      (integralInput p v + teichmuller p X).coeff n
    δ.natDegree ≤ D p n i ∧
    δ.coeff (D p n i) = (-(-1 : ℤ)^(p-1))^(n-i) *
      ((1 :: w)[i]?.getD 0 - (1 :: v)[i]?.getD 0) := by
  let x := integralInput p w + teichmuller p X
  let y := integralInput p v + teichmuller p X
  have hpre' (j : ℕ) (hj : j < i) :
      (integralInput p w).coeff j = (integralInput p v).coeff j :=
    congrArg C (hpre j hj)
  induction n using Nat.strong_induction_on with
  | h m ih =>
    rcases eq_or_lt_of_le hin with rfl | h
    · have e := response_congr (p := p) X hpre'
      unfold response at e
      have he : x.coeff i - y.coeff i = C ((1 :: w)[i]?.getD 0 - (1 :: v)[i]?.getD 0) := by
        rw [map_sub]
        change x.coeff i - C ((1 :: w)[i]?.getD 0) = y.coeff i - C ((1 :: v)[i]?.getD 0) at e
        linear_combination e
      dsimp only
      rw [he, natDegree_C]
      simp [D]
    obtain _ | n := m
    · omega
    have hin' : i ≤ n := by omega
    have hpos : 0 < D p (n+1) i := by
      rw [step hi hin']
      have := Nat.one_lt_pow (by omega : n ≠ 0) hp.out.one_lt
      exact Nat.add_pos_left (Nat.mul_pos (by have := hp.out.one_lt; omega) (by omega)) _
    have hpow (j : ℕ) (hij : i ≤ j) (hjn : j ≤ n) (r : ℕ) (hr : 0 < r) :
        (x.coeff j ^ r - y.coeff j ^ r).natDegree ≤ (r-1)*(p^j-1) + D p j i ∧
        (x.coeff j ^ r - y.coeff j ^ r).coeff ((r-1)*(p^j-1) + D p j i) =
          ↑r * (-1 : ℤ)^(r-1) * (x.coeff j - y.coeff j).coeff (D p j i) := by
      obtain ⟨hx,cx⟩ := sum_top (p := p) w (hi.trans_le hij)
      obtain ⟨hy,cy⟩ := sum_top (p := p) v (hi.trans_le hij)
      have t := power_diff hx hy cx cy (ih j (by omega) hij).1 (r-1)
      rwa [Nat.sub_add_cancel hr] at t
    -- At and above the boundary only coordinates n and n+1 remain.
    have he (k : ℕ) (hk : D p (n+1) i ≤ k) :
        (↑(p^n : ℕ) : ℤ) * (x.coeff n ^ p - y.coeff n ^ p).coeff k +
          ↑(p^(n+1) : ℕ) * (x.coeff (n+1) - y.coeff (n+1)).coeff k = 0 := by
      have g := ghost_difference (p := p) w v (n+1) (hpos.trans_le hk)
      dsimp only at g
      rw [Finset.sum_range_succ, Finset.sum_eq_single_of_mem n
        (Finset.mem_range.mpr (Nat.lt_succ_self _)), Nat.add_sub_cancel_left,
        pow_one, Nat.sub_self, pow_zero, pow_one, pow_one] at g
      · exact g
      intro j hj hjn
      rw [Finset.mem_range] at hj
      rcases lt_or_ge j i with hji | hij
      · have ht : x.coeff j = y.coeff j :=
          add_teichmuller_coeff_congr X fun a ha => hpre' a (ha.trans_lt hji)
        rw [ht, sub_self, coeff_zero, mul_zero]
      rw [coeff_eq_zero_of_natDegree_lt, mul_zero]
      exact (hpow j hij (by omega) _ (pow_pos hp.out.pos _)).1.trans_lt
        ((older hi hij (by omega : j < n)).trans_le hk)
    have hnz : (↑(p^(n+1) : ℕ) : ℤ) ≠ 0 := by exact_mod_cast pow_ne_zero _ hp.out.ne_zero
    obtain ⟨hd,hc⟩ := hpow n hin' le_rfl p hp.out.pos
    rw [← step hi hin'] at hd hc
    constructor
    · apply natDegree_le_iff_coeff_eq_zero.mpr
      intro k hk
      have g := he k hk.le
      rw [coeff_eq_zero_of_natDegree_lt (hd.trans_lt hk), mul_zero, zero_add] at g
      exact (mul_eq_zero.mp g).resolve_left hnz
    · have g := he _ le_rfl
      rw [hc, (ih n (by omega) hin').2] at g
      apply mul_left_cancel₀ hnz
      rw [show n + 1 - i = n - i + 1 by omega, pow_succ (-(-1 : ℤ)^(p-1))]
      rw [pow_succ p, Nat.cast_mul] at g ⊢
      linear_combination g

/-- A genuine first difference makes the integral bound sharp. -/
theorem integral_degree (w v : List ℤ) {i n : ℕ} (hi : 0 < i) (hin : i ≤ n)
    (hpre : ∀ j < i, (1 :: w)[j]?.getD 0 = (1 :: v)[j]?.getD 0)
    (hne : (1 :: w)[i]?.getD 0 ≠ (1 :: v)[i]?.getD 0) :
    ((integralInput p w + teichmuller p X).coeff n -
      (integralInput p v + teichmuller p X).coeff n).natDegree = D p n i := by
  obtain ⟨hd,hc⟩ := integral_difference (p := p) w v hi hin hpre
  apply natDegree_eq_of_le_of_coeff_ne_zero hd
  rw [hc]
  exact mul_ne_zero
    (pow_ne_zero _ (neg_ne_zero.mpr (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))))
    (sub_ne_zero.mpr hne)

private def liftWord (w : List (ZMod p)) : List ℤ := w.map fun a => a.val

private theorem reduce_sum (w : List (ZMod p)) (n : ℕ) :
    ((integralInput p (liftWord w) + teichmuller p X).coeff n).map (Int.castRingHom (ZMod p)) =
      (input w + teichmuller p X).coeff n := by
  have h : (liftWord w).map (Int.castRingHom (ZMod p)) = w := by
    simp [liftWord, List.map_map, Function.comp_def]
  rw [← coe_mapRingHom, ← WittVector.map_coeff, map_add, reduce_integralInput, h,
    map_teichmuller, coe_mapRingHom, Polynomial.map_X]

/-- A list index `k` represents Witt slot `k+1`. Agreement below `k` suffices,
even when the two letters at `k` agree or either one is zero. -/
theorem prefix_coefficient {w v : List (ZMod p)} (hl : w.length = v.length)
    {k : ℕ} (hk : k < w.length) (hpre : ∀ j < k, w[j]? = v[j]?) :
    let d := D p (w.length+1) (k+1)
    (A w - A v).natDegree ≤ d ∧
    (A w - A v).coeff d = (-1 : ZMod p)^(w.length-k) * (w[k] - v[k]'(by omega)) := by
  have hv : k < v.length := by omega
  have hr (j : ℕ) (hj : j < k+1) :
      (1 :: liftWord w)[j]?.getD 0 = (1 :: liftWord v)[j]?.getD 0 := by
    cases j with
    | zero => rfl
    | succ j => simp only [List.getElem?_cons_succ, liftWord, List.getElem?_map, hpre j (by omega)]
  obtain ⟨hd,hc⟩ := integral_difference (p := p) (liftWord w) (liftWord v)
    (Nat.succ_pos k) (show k+1 ≤ w.length+1 by omega) hr
  let φ := Int.castRingHom (ZMod p)
  have hm : A w - A v =
      ((integralInput p (liftWord w) + teichmuller p X).coeff (w.length+1) -
        (integralInput p (liftWord v) + teichmuller p X).coeff (w.length+1)).map φ := by
    rw [Polynomial.map_sub, reduce_sum, reduce_sum, A, A, U_eq_coeff, U_eq_coeff, hl]
  dsimp only
  rw [hm]
  refine ⟨natDegree_map_le.trans hd, ?_⟩
  rw [coeff_map, hc, map_mul, map_pow, map_neg, map_pow, map_neg, map_one,
    ZMod.pow_card_sub_one_eq_one (neg_ne_zero.mpr one_ne_zero), Nat.add_sub_add_right]
  simp [liftWord, List.getElem?_eq_getElem hk, List.getElem?_eq_getElem hv, φ]

/-- Read one digit by comparing with any known continuation that has zero
at the next slot, for instance the recovered prefix padded with zeros. -/
theorem recover_digit {w v : List (ZMod p)} (hl : w.length = v.length)
    {k : ℕ} (hk : k < w.length) (hpre : ∀ j < k, w[j]? = v[j]?)
    (hz : v[k]'(by omega) = 0) :
    let d := D p (w.length+1) (k+1)
    w[k] = (-1 : ZMod p)^(w.length-k) * ((A w).coeff d - (A v).coeff d) := by
  dsimp only
  rw [← coeff_sub, (prefix_coefficient hl hk hpre).2, hz, sub_zero,
    ← mul_assoc, ← mul_pow, neg_mul_neg, one_mul, one_pow, one_mul]

/-- Exact first difference for genuine words of any common length. -/
theorem first_difference {w v : List (ZMod p)} (hl : w.length = v.length)
    {k : ℕ} (hk : k < w.length) (hpre : ∀ j < k, w[j]? = v[j]?)
    (hne : w[k] ≠ v[k]'(by omega)) :
    let d := D p (w.length+1) (k+1)
    (A w - A v).natDegree = d ∧
    (A w - A v).coeff d = (-1 : ZMod p)^(w.length-k) * (w[k] - v[k]'(by omega)) ∧
    A w - A v ≠ 0 := by
  obtain ⟨hd,hc⟩ := prefix_coefficient hl hk hpre
  have hn := hc.trans_ne (mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))
    (sub_ne_zero.mpr hne))
  exact ⟨natDegree_eq_of_le_of_coeff_ne_zero hd hn, hc, fun e => hn (by rw [e, coeff_zero])⟩

/-- Reverse the difference at the common response degree `p^n-1`. -/
theorem infinity_order {w v : List (ZMod p)} (hl : w.length = v.length)
    {k : ℕ} (hk : k < w.length) (hpre : ∀ j < k, w[j]? = v[j]?)
    (hne : w[k] ≠ v[k]'(by omega)) :
    HasOrder (reflect (p^(w.length+1)-1) (A w - A v))
      (p^(k+1)-1 + (p-1)*(w.length-k)) := by
  obtain ⟨hd,_,hn⟩ := first_difference hl hk hpre hne
  have ha := accounting (p := p) (show 0 < k+1 by omega) (show k+1 ≤ w.length+1 by omega)
  rw [Nat.add_sub_add_right] at ha
  have := Nat.one_lt_pow (by omega : k+1 ≠ 0) hp.out.one_lt
  apply hasOrder_iff.mpr
  constructor
  · intro j hj
    rw [coeff_reflect, revAt_le (by omega)]
    exact coeff_eq_zero_of_natDegree_lt (by omega)
  · rw [coeff_reflect, revAt_le (by omega),
      show p^(w.length+1)-1 - (p^(k+1)-1 + (p-1)*(w.length-k)) =
          (A w - A v).natDegree by omega]
    exact leadingCoeff_ne_zero.mpr hn

/-- One selected coefficient per digit suffices, including the empty word. -/
theorem selected_injective {w v : List (ZMod p)} (hl : w.length = v.length)
    (h : ∀ k < w.length, (A w).coeff (D p (w.length+1) (k+1)) =
      (A v).coeff (D p (w.length+1) (k+1))) : w = v := by
  apply List.ext_getElem hl
  intro k hk hv
  induction k using Nat.strong_induction_on with
  | h k ih =>
    have hpre (j : ℕ) (hj : j < k) : w[j]? = v[j]? := by
      rw [List.getElem?_eq_getElem (hj.trans hk), List.getElem?_eq_getElem (hj.trans hv),
        ih j hj (hj.trans hk) (hj.trans hv)]
    have hc := (prefix_coefficient hl hk hpre).2
    rw [coeff_sub, h k hk, sub_self, eq_comm, mul_eq_zero] at hc
    exact sub_eq_zero.mp (hc.resolve_left (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)))

/-- At known length the selected coefficient vector is a bijection.
This is an information count, independent of the cost of evaluating A. -/
theorem selected_bijective (m : ℕ) :
    Function.Bijective (fun (w : Fin m → ZMod p) (k : Fin m) =>
      (A (List.ofFn w)).coeff (D p (m+1) (k.val+1))) := by
  apply Finite.injective_iff_bijective.mp
  intro w v h
  apply List.ofFn_injective
  apply selected_injective (by simp)
  intro k hk
  rw [List.length_ofFn] at hk ⊢
  exact congrFun h ⟨k,hk⟩

/-- Any injective transcript of q field elements for all m-digit words
requires at least m readings. This concerns only the information count. -/
theorem transcript_lower_bound {m q : ℕ}
    (f : (Fin m → ZMod p) → (Fin q → ZMod p)) (hf : Function.Injective f) : m ≤ q := by
  have hc := Fintype.card_le_of_injective f hf
  simp only [Fintype.card_fun, Fintype.card_fin, ZMod.card] at hc
  exact le_of_not_gt fun h => hc.not_gt (Nat.pow_lt_pow_right hp.out.one_lt h)

end WittCarryAtlas.Geometry.Reconstruction
