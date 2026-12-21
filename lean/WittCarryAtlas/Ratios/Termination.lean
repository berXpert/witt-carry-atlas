import WittCarryAtlas.Ratios.LocalBound

/-! # Termination of bounded local descent

The recursion records successful paths, not the running time of an
implementation. Its measure is the supplied base followed by the
dyadic exponent. The next exponent may grow when the base decreases.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

theorem dyadic_cost (hb : 0 < b) (hx : Central (frac a (b*2))) :
    Within (fun y => End y ∨ ∃ z, y = frac z b) (1+2*(b*2).toNat) (frac a (b*2)) := by
  have ht : 0 < b*2 := by omega
  refine increasing_phase ht (Q := fun _ => True) ?_ trivial hx
  intro z _ hc
  by_cases h : End (frac z (b*2))
  · exact .inl (done_in (.inl h) _)
  obtain ⟨e,k,he,hy,_⟩ := next_move hc h
  obtain ⟨hu,hm⟩ := num_move ht he hy
  cases k with
  | zero =>
    have he' : e = false := he.resolve_right (by decide)
    subst e
    have hh := (frac_bounds (P := fun _ => False) (a := z) ht ⟨hc,id⟩).1
    exact .inr ⟨_,by norm_num [num,offset]; omega,trivial,hu,hm⟩
  | succ k =>
    let c := 8*b-2^k*(offset e*(b*2)-3*z)
    have h₁ : num e (k+1) z (b*2) = c*2 := by unfold num c; rw [pow_succ]; ring
    have h₂ : frac (num e (k+1) z (b*2)) (b*2) = frac c b := by
      rw [h₁]; unfold frac; push_cast; field_simp
    exact .inl ((done_in (.inr ⟨c,h₂⟩) 0).step hm)

theorem Within.map {G H : ℚ → Prop} {n : ℕ} (hx : Within G n x) (hc : Central x)
    (f : ∀ y, Central y → G y → H y) : Within H n x := by
  induction n generalizing x with
  | zero => exact f _ hc hx
  | succ n ih =>
    rw [Within] at hx
    rcases hx with hg|⟨y,hm,hy⟩
    · exact done_in (f _ hc hg) _
    apply Within.step _ hm
    apply ih hy
    rcases hm with ⟨hs,rfl⟩|⟨ht,_⟩
    · obtain ⟨⟨hl,hu⟩,_⟩ := switch_pair hs
      exact ⟨by linarith,hu.le⟩
    exact ht

def budget (b : ℤ) (i : ℕ) :=
  if 2 ∣ b then 0 else if i = 0 then 10*b.toNat+34 else 1+2*(b*2^i).toNat

def Bounded (b : ℤ) (i : ℕ) (x : ℚ) : Prop :=
  Within (fun y => End y ∨ ∃ (c : ℤ) (j : ℕ) (z : ℤ),
    ∃ _ : 0 < c ∧ (c < b ∨ (c = b ∧ j < i)), y = frac z (c*2^j) ∧ Bounded c j y)
    (budget b i) x
termination_by (b.toNat,i)
decreasing_by all_goals omega

theorem bounded_descent (b : ℤ) (i : ℕ) (a : ℤ) (hb : 0 < b)
    (hx : Central (frac a (b*2^i))) : Bounded b i (frac a (b*2^i)) := by
  rw [Bounded,budget]
  by_cases he : 2 ∣ b
  · rw [if_pos he]
    obtain ⟨c,hc⟩ := he
    have hd : frac a (b*2^i) = frac a (c*2^(i+1)) := by
      rw [hc,show 2*c*2^i = c*2^(i+1) by rw [pow_succ]; ring]
    refine done_in (.inr ⟨c,i+1,a,⟨by omega,.inl (by omega)⟩,hd,?_⟩) _
    rw [hd]
    exact bounded_descent c (i+1) a (by omega) (hd ▸ hx)
  rw [if_neg he]
  cases i with
  | zero =>
    rw [if_pos rfl]
    rw [pow_zero,mul_one] at hx ⊢
    apply Within.map ((odd_cost hb he hx).mono (by omega : _ ≤ 10*b.toNat+34)) hx
    rintro y hy (ht|⟨c,j,z,hc,hl,rfl⟩)
    · exact .inl ht
    exact .inr ⟨c,j,z,⟨hc,.inl hl⟩,rfl,bounded_descent c j z hc hy⟩
  | succ i =>
    rw [if_neg (by omega : i+1 ≠ 0)]
    rw [pow_succ,← mul_assoc] at hx ⊢
    apply Within.map (dyadic_cost (b := b*2^i) (by positivity) hx) hx
    rintro y hy (ht|⟨z,rfl⟩)
    · exact .inl ht
    exact .inr ⟨b,i,z,⟨hb,.inr ⟨rfl,by omega⟩⟩,rfl,bounded_descent b i z hb hy⟩
termination_by (b.toNat,i)
decreasing_by all_goals omega


theorem Bounded.sound (b : ℤ) (i : ℕ) (x : ℚ) (ht : Bounded b i x) (hp : Closed P) :
    P x := by
  rw [Bounded] at ht
  apply ht.closure hp
  rintro y ((rfl|rfl)|⟨c,j,z,hc,_,hy⟩)
  · exact hp.1
  · exact hp.special
  · exact Bounded.sound c j y hy hp
termination_by (b.toNat,i)
decreasing_by all_goals omega

theorem local_budget (b : ℤ) : budget b 0 ≤ 12*b.toNat+64 := by
  unfold budget
  split <;> simp; omega

end WittCarryAtlas.Ratios.Descent
