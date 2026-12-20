import WittCarryAtlas.Witt.Normalized

/-!
# Additive coefficient comparison

A rational difference is negligible if clearing a denominator prime to p
gives a multiple of p. The subgroup need not absorb arbitrary rational factors.
-/

noncomputable section

open Polynomial

namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime]

/-- The additive subgroup p ℤ_(p) of ℚ. -/
def negligible (p : ℕ) [h : Fact p.Prime] : AddSubgroup ℚ where
  carrier := {q | ∃ d : ℕ, ¬p ∣ d ∧ ∃ a : ℤ, q * d = (p : ℚ) * a}
  zero_mem' := ⟨1, h.out.not_dvd_one, 0, by simp⟩
  add_mem' := by
    rintro x y ⟨d, hd, a, ha⟩ ⟨e, he, b, hb⟩
    refine ⟨d*e, fun hde => (h.out.dvd_mul.mp hde).elim hd he, a*e+b*d, ?_⟩
    push_cast
    calc
      _ = (x*d)*e + (y*e)*d := by ring
      _ = _ := by rw [ha, hb]; ring
  neg_mem' := by
    rintro x ⟨d, hd, a, ha⟩
    exact ⟨d, hd, -a, by rw [neg_mul, ha, Int.cast_neg, mul_neg]⟩

/-- Agreement through degree N inclusive. No integrality of either operand is assumed. -/
def AgreeThrough (p N : ℕ) [Fact p.Prime] (f g : ℚ[X]) : Prop :=
  ∀ i ≤ N, f.coeff i - g.coeff i ∈ negligible p

variable {N M : ℕ} {f g h k : ℚ[X]}

theorem AgreeThrough.refl (p N : ℕ) [Fact p.Prime] (f : ℚ[X]) : AgreeThrough p N f f :=
  fun i _ => by rw [sub_self]; exact (negligible p).zero_mem

theorem AgreeThrough.symm (a : AgreeThrough p N f g) : AgreeThrough p N g f :=
  fun i hi => by simpa only [neg_sub] using (negligible p).neg_mem (a i hi)

theorem AgreeThrough.trans (a : AgreeThrough p N f g) (b : AgreeThrough p N g h) :
    AgreeThrough p N f h :=
  fun i hi => by simpa only [sub_add_sub_cancel] using (negligible p).add_mem (a i hi) (b i hi)

theorem AgreeThrough.mono (a : AgreeThrough p N f g) (hm : M ≤ N) :
    AgreeThrough p M f g := fun i hi => a i (hi.trans hm)

theorem AgreeThrough.add (a : AgreeThrough p N f g) (b : AgreeThrough p N h k) :
    AgreeThrough p N (f+h) (g+k) := by
  intro i hi
  rw [coeff_add, coeff_add, add_sub_add_comm]
  exact (negligible p).add_mem (a i hi) (b i hi)

theorem AgreeThrough.sub (a : AgreeThrough p N f g) (b : AgreeThrough p N h k) :
    AgreeThrough p N (f-h) (g-k) := by
  intro i hi
  rw [coeff_sub, coeff_sub, sub_sub_sub_comm]
  exact (negligible p).sub_mem (a i hi) (b i hi)

theorem AgreeThrough.neg (a : AgreeThrough p N f g) : AgreeThrough p N (-f) (-g) := by
  simpa only [zero_sub] using (AgreeThrough.refl p N 0).sub a

theorem AgreeThrough.sum {ι : Type*} (s : Finset ι) {u v : ι → ℚ[X]}
    (a : ∀ i ∈ s, AgreeThrough p N (u i) (v i)) :
    AgreeThrough p N (∑ i ∈ s, u i) (∑ i ∈ s, v i) := by
  intro j hj
  rw [finsetSum_coeff, finsetSum_coeff, ← Finset.sum_sub_distrib]
  exact (negligible p).sum_mem fun i hi => a i hi j hj

/-- For integer coefficients agreement is ordinary reduction modulo p. -/
theorem negligible_int (a : ℤ) : (a : ℚ) ∈ negligible p ↔ (a : ZMod p) = 0 := by
  constructor
  · rintro ⟨d, hd, b, hb⟩
    have hi : a * (d : ℤ) = (p : ℤ) * b := by exact_mod_cast hb
    have hz := congrArg (Int.castRingHom (ZMod p)) hi
    simp only [map_mul, map_natCast, ZMod.natCast_self, zero_mul, Int.coe_castRingHom] at hz
    exact (mul_eq_zero.mp hz).resolve_right (fun h => hd ((ZMod.natCast_eq_zero_iff _ _).mp h))
  · intro ha
    obtain ⟨b, hb⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd a p).mp ha
    exact ⟨1, hp.out.not_dvd_one, b, by simp [hb]⟩

/-- An exact multiple of p over integer polynomials, stronger than any cutoff. -/
def LiftEq (p : ℕ) (f g : ℚ[X]) : Prop := ∃ z : ℤ[X], f - g = rational (p * z)

omit hp in
theorem LiftEq.refl (p : ℕ) (f : ℚ[X]) : LiftEq p f f := ⟨0, by simp⟩

omit hp in
theorem LiftEq.symm (a : LiftEq p f g) : LiftEq p g f := by
  obtain ⟨x,hx⟩ := a
  exact ⟨-x, by rw [mul_neg, map_neg, ← hx, neg_sub]⟩

omit hp in
theorem LiftEq.trans (a : LiftEq p f g) (b : LiftEq p g h) : LiftEq p f h := by
  obtain ⟨x,hx⟩ := a
  obtain ⟨y,hy⟩ := b
  exact ⟨x+y, by rw [mul_add, map_add, ← hx, ← hy, sub_add_sub_cancel]⟩

omit hp in
theorem LiftEq.add (a : LiftEq p f g) (b : LiftEq p h k) : LiftEq p (f+h) (g+k) := by
  obtain ⟨x,hx⟩ := a
  obtain ⟨y,hy⟩ := b
  exact ⟨x+y, by rw [add_sub_add_comm, hx, hy, mul_add, map_add]⟩

omit hp in
theorem LiftEq.sub (a : LiftEq p f g) (b : LiftEq p h k) : LiftEq p (f-h) (g-k) := by
  obtain ⟨x,hx⟩ := a
  obtain ⟨y,hy⟩ := b
  exact ⟨x-y, by rw [sub_sub_sub_comm, hx, hy, mul_sub, map_sub]⟩

omit hp in
theorem LiftEq.sum {ι : Type*} (s : Finset ι) {u v : ι → ℚ[X]}
    (a : ∀ i ∈ s, LiftEq p (u i) (v i)) :
    LiftEq p (∑ i ∈ s, u i) (∑ i ∈ s, v i) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨x, hx⟩ := a i (by simp)
    obtain ⟨y, hy⟩ := ih fun j hj => a j (Finset.mem_insert_of_mem hj)
    exact ⟨x+y, by rw [Finset.sum_insert hi, Finset.sum_insert hi, add_sub_add_comm,
      hx, hy, mul_add, map_add]⟩

theorem LiftEq.agree (a : LiftEq p f g) (N : ℕ) : AgreeThrough p N f g := by
  obtain ⟨z,hz⟩ := a
  intro i _
  rw [← coeff_sub, hz, rational, coe_mapRingHom, coeff_map, Int.coe_castRingHom,
    negligible_int, coeff_natCast_mul]
  simp

end WittCarryAtlas.Witt
