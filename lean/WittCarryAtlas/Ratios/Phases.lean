import WittCarryAtlas.Ratios.RouteCost

/-! # Increasing phases and the two remaining letters -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

theorem eight_cost (hb : 0 < b) (ha : 8 ∣ a) (hx : Central (frac a b)) :
    Within (Exit b) (1+2*b.toNat) (frac a b) := by
  refine increasing_phase hb (Q := fun z => 8 ∣ z) ?_ ha hx
  intro z hz hc
  by_cases h : End (frac z b)
  · exact .inl (done_in (.inl h) _)
  have ht := frac_bounds (P := fun _ => False) (a := z) hb ⟨hc,id⟩
  by_cases hs : Switch (frac z b)
  · obtain ⟨c,hc'⟩ := hz
    left
    have hg : Exit b (27/frac z b) := by
      right
      refine ⟨c,3,27*b,by omega,by omega,?_⟩
      rw [show c*2^3 = z by omega]
      unfold frac
      push_cast
      rw [div_div_eq_mul_div]
    exact (done_in hg 0).step (.inl ⟨hs,rfl⟩)
  obtain ⟨e,k,he,hy,hh⟩ := next_move hc h
  obtain ⟨hu,hm⟩ := num_move hb he hy
  have hk : k = 0 := Nat.eq_zero_of_not_pos (fun h => hs (hh h))
  subst k
  have he' : e = false := he.resolve_right (by decide)
  subst e
  right
  refine ⟨_,?_,?_,hu,hm⟩ <;> norm_num [num,offset] <;> omega

theorem four_cases (hb : 0 < b) (ha : 4 ∣ a) (hx : Central (frac a b)) :
    Within (Exit b) (2+2*b.toNat) (frac a b) ∨
    ∃ e, 4 ∣ jump e a b ∧ Central (frac (jump e a b) b) ∧ Move (frac a b) (frac (jump e a b) b) := by
  by_cases h : End (frac a b)
  · exact .inl (done_in (.inl h) _)
  obtain ⟨e,k,he,hy,_⟩ := next_move hx h
  obtain ⟨hu,hm⟩ := num_move hb he hy
  by_cases hd : 8 ∣ num e k a b
  · exact .inl (((eight_cost hb hd hu).step hm).mono (by omega))
  right
  have hj : num e k a b = jump e a b := by
    match k with
    | 0 =>
      have he' : e = false := he.resolve_right (by decide)
      subst e
      norm_num [jump,num,offset]; ring
    | 1 =>
      cases e
      · norm_num [num,offset] at hd; omega
      · norm_num [jump,num,offset]; ring
    | t+2 =>
      have ht : 2 ∣ offset e*b-3*a := by cases e <;> norm_num [offset] <;> omega
      have hv := dvd_mul_of_dvd_right ht ((2:ℤ)^t)
      unfold num at hd
      rw [pow_add,mul_comm ((2:ℤ)^t),mul_assoc] at hd
      norm_num at hd
      omega
  rw [hj] at hu hm
  exact ⟨e,by cases e <;> simp [jump] <;> omega,hu,hm⟩

theorem high_cost (hb : 0 < b) (ha : 4 ∣ a) (hx : Central (frac a b)) (hh : 28*b < 5*a) :
    Within (Exit b) (2+4*b.toNat) (frac a b) := by
  rw [show 2+4*b.toNat = 2+2*b.toNat+2*b.toNat by omega]
  refine increasing_phase hb (Q := fun z => 4 ∣ z ∧ 28*b < 5*z) ?_ ⟨ha,hh⟩ hx
  rintro z ⟨hd,ht⟩ hc
  rcases four_cases hb hd hc with hg|⟨e,he,hy,hm⟩
  · exact .inl hg
  have hi : z < jump e z b := by cases e <;> simp [jump] <;> omega
  exact .inr ⟨_,hi,⟨he,by omega⟩,hy,hm⟩

def Band (b a : ℤ) := 4 ∣ a ∧ Central (frac a b) ∧ 5*a ≤ 28*b
def Hard (b a : ℤ) := Band b a ∧ ¬Within (Exit b) (16+4*b.toNat) (frac a b)

theorem Hard.step (ha : Hard b a) (hb : 0 < b) :
    ∃ e, Band b (jump e a b) ∧ Move (frac a b) (frac (jump e a b) b) := by
  rcases four_cases hb ha.1.1 ha.1.2.1 with ht|⟨e,he,hx,hm⟩
  · exact (ha.2 (ht.mono (by omega))).elim
  refine ⟨e,⟨he,hx,?_⟩,hm⟩
  by_contra! hh
  exact ha.2 (((high_cost hb he hx hh).step hm).mono (by omega))

theorem hard_walk (hb : 0 < b) (ha : Band b a) (n : ℕ)
    (hh : ¬Within (Exit b) (16+4*b.toNat+n) (frac a b)) :
    ∃ w, List.length w = n ∧ Walk (Hard b) b a w := by
  induction n generalizing a with
  | zero => exact ⟨[],rfl,ha,hh⟩
  | succ n ih =>
    have ht : Hard b a := ⟨ha,fun h => hh (h.mono (by omega))⟩
    obtain ⟨e,he,hm⟩ := ht.step hb
    obtain ⟨w,hw,hs⟩ := ih he (fun h => hh (h.step hm))
    exact ⟨e::w,by simp [hw],ht,hs⟩

end WittCarryAtlas.Ratios.Descent
