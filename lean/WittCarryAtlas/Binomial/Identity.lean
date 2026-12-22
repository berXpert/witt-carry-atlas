import WittCarryAtlas.Binomial.IdentityValues
import WittCarryAtlas.Binomial.Examples
import WittCarryAtlas.Ternary.RunLaw
import WittCarryAtlas.Ternary.Children

/-! # Exact signed binomial identities on ternary words

At each rational root of A the identity forces at least half its degree in
multiplicity. Two roots already exist, so evaluation at 1 forces an all-ones
word. The odd run law, applied directly or after one more unit, excludes
every positive length. This does not require reflection.
-/

open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3

variable {w : List 𝔽} {a b : ℕ} {s : 𝔽}

private theorem degrees (hs : s ≠ 0) (h : B w ^ b = C s * A w ^ a) :
    b * (B w).natDegree = a * (A w).natDegree := by
  simpa only [natDegree_C_mul hs, natDegree_pow, Nat.mul_comm] using congrArg natDegree h

private theorem large_root (hb : 0 < b) (hs : s ≠ 0) (h : B w ^ b = C s * A w ^ a)
    (x : 𝔽) (hx : (A w).IsRoot x) :
    (A w).natDegree ≤ 2 * (A w).rootMultiplicity x ∧
      2 * (A w).rootMultiplicity x < (B w).rootMultiplicity x := by
  have hm := (rootMultiplicity_pos (A_ne_zero w)).mpr hx
  have he : (B w).natDegree = 3 * (A w).natDegree + 2 := by
    rw [(B_top w).1, (A_top w).1, pow_succ]
    have hp : 0 < 3 ^ (w.length+1) := by positivity
    omega
  have hmul : b * (B w).rootMultiplicity x = a * (A w).rootMultiplicity x := by
    have hr := congrArg (fun p : 𝔽[X] => p.roots.count x) h
    simpa only [roots_C_mul _ hs, roots_pow, Multiset.count_nsmul, count_roots] using hr
  have hc : (A w).natDegree * (B w).rootMultiplicity x =
      (A w).natDegree * (3 * (A w).rootMultiplicity x) + 2 * (A w).rootMultiplicity x := by
    apply Nat.mul_left_cancel hb
    calc
      _ = (A w).natDegree * (b * (B w).rootMultiplicity x) := by ring
      _ = b * (B w).natDegree * (A w).rootMultiplicity x := by rw [hmul, degrees hs h]; ring
      _ = _ := by rw [he]; ring
  constructor
  · apply Nat.le_of_dvd (by omega : 0 < 2 * (A w).rootMultiplicity x)
    exact (Nat.dvd_add_right (dvd_mul_right _ _)).mp (hc ▸ dvd_mul_right _ _)
  · by_contra! hle
    have := Nat.mul_le_mul_left (A w).natDegree
      (show (B w).rootMultiplicity x ≤ 3 * (A w).rootMultiplicity x by omega)
    omega

private theorem three_roots (p : 𝔽[X]) :
    p.rootMultiplicity 0 + p.rootMultiplicity (-1) + p.rootMultiplicity 1 ≤ p.natDegree := by
  have hc : ∑ x ∈ ({0,-1,1} : Finset 𝔽), p.roots.count x = p.roots.card :=
    Multiset.sum_count_eq_card fun x _ => (by decide : ∀ x : 𝔽, x ∈ ({0,-1,1} : Finset 𝔽)) x
  rw [Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton,
    ← add_assoc, count_roots, count_roots, count_roots] at hc
  exact hc.trans_le (card_roots' p)

private theorem odd_depth {k : ℕ} (hu : 0 ∉ w) (hl : w.length = 2*k+1) :
    d w = ↑(2 * 3^k : ℕ) := by
  have hn : w ≠ [] := by intro h; simp [h] at hl
  have hr := runs_run [] w rfl hn hu
  have hw := W_run [] w rfl hu
  rw [List.nil_append, show W [] = 1 by rfl, one_mul, hl, H_odd] at hw
  rw [List.nil_append, show runs [] = [] by rfl, List.nil_append] at hr
  rw [← hw, d_eq_W_iff, hr]
  intro R hR
  obtain rfl := List.mem_singleton.mp hR
  omega

private theorem small_run (hw : w ≠ []) (hu : 0 ∉ w)
    (he : 2 * (A w).natTrailingDegree < (B w).natTrailingDegree) :
    2 * (A w).natTrailingDegree < (A w).natDegree := by
  let k := w.length / 2
  have hn : 0 < w.length := List.length_pos_iff.mpr hw
  have hbound : 2 * (A w).natTrailingDegree ≤ 4 * 3^k := by
    by_cases ho : w.length = 2*k+1
    · have ht := odd_depth hu ho
      rw [d_eq_natTrailingDegree, ENat.coe_inj] at ht
      omega
    have hsq : ↑(2 * (A w).natTrailingDegree : ℕ) < e w := by
      rw [e_eq_natTrailingDegree, ENat.coe_lt_coe]; exact he
    have ht := (first_of_square_lt (d_eq_natTrailingDegree w) hsq (b := 1) (Or.inl rfl)).1
    rw [odd_depth (k := k) (by simp [hu]) (by simp; unfold k at *; omega), ENat.coe_inj] at ht
    omega
  have hp := Nat.pow_le_pow_right (by decide : 0 < 3) (show k + 2 ≤ w.length + 1 by
    unfold k; omega)
  have hq : 0 < 3^k := by positivity
  rw [pow_succ, pow_succ] at hp
  rw [(A_top w).1]
  omega

/-- No nonempty ternary word gives an exact power identity with positive b.
This includes a = 0 and does not require coprime exponents. -/
theorem no_identity (hw : w ≠ []) (hb : 0 < b) (hs : s ≠ 0) :
    B w ^ b ≠ C s * A w ^ a := by
  intro h
  have hz : (A w).IsRoot 0 := by
    rw [IsRoot, ← coeff_zero_eq_eval_zero]
    exact response_coeff_zero _ _
  obtain ⟨h0, he⟩ := large_root hb hs h 0 hz
  have hneg := (large_root hb hs h (-1) (A_eval_neg_one w)).1
  have hu : 0 ∉ w := by
    intro hm
    have hn : ¬ ∀ x ∈ w, x = 1 := fun hh => zero_ne_one (hh 0 hm)
    have hr : (A w).IsRoot 1 := by rw [IsRoot, A_eval_one, if_neg hn]
    have h1 := (large_root hb hs h 1 hr).1
    have ht := three_roots (A w)
    have hp := (rootMultiplicity_pos (A_ne_zero w)).mpr hz
    omega
  rw [rootMultiplicity_eq_natTrailingDegree'] at h0 he
  rw [rootMultiplicity_eq_natTrailingDegree'] at he
  exact (small_run hw hu he).not_ge h0

/-- All exact identities, with no restriction on a and positive b. -/
theorem identity_iff (hb : 0 < b) (hs : s ≠ 0) :
    B w ^ b = C s * A w ^ a ↔ w = [] ∧ a = 4*b ∧ s = (-1)^b := by
  have hnil : B ([] : List 𝔽) ^ b = C ((-1 : 𝔽)^b) * A ([] : List 𝔽) ^ (4*b) := by
    rw [empty_identity, ← neg_one_mul, mul_pow, map_pow, map_neg, map_one, pow_mul]
  constructor
  · intro h
    have hw : w = [] := by_contra fun hn => no_identity hn hb hs h
    subst w
    have hd := degrees hs h
    rw [(B_top _).1, (A_top _).1, List.length_nil] at hd
    have ha : a = 4*b := by norm_num at hd; omega
    subst a
    refine ⟨rfl, rfl, C_injective ?_⟩
    exact mul_right_cancel₀ (pow_ne_zero _ (A_ne_zero _)) (h.symm.trans hnil)
  · rintro ⟨rfl, rfl, rfl⟩
    exact hnil

end WittCarryAtlas.Binomial
