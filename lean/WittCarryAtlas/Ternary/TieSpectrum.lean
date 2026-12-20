import WittCarryAtlas.Ternary.FirstException

/-! # Constructing the safe tie spectrum -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def safeTie (w : List 𝔽) := Safe w ∧ unitEnd w ∧ tied w

def doubleWord (w : List 𝔽) := w++[0]++[1]
def declineWord (w : List 𝔽) := w++[-trigger w]
def tripleWord (w : List 𝔽) := declineWord w++[1]

theorem Safe.double (hs : Safe w) (hh : 2*depth w ≤ secondDepth w) :
    safeTie (doubleWord w) ∧ depth (doubleWord w) = 2*depth w := by
  have hp := depth_pos w
  have hz : Safe (w++[0]) := safe_zero.mpr ⟨hs,fun h => by have := h.2.1; omega⟩
  have hd := zero_unequal (w := w) (by omega)
  have ho : opens (w++[0]) 1 := by
    by_cases hu : unitEnd w
    · exact hu.regular.short_open (by omega) one_ne_zero
    rcases hz.zero_class (no_unit_zero w) with ⟨hc,_⟩|⟨_,_,_,_,_,v,he,hv,_⟩|⟨_,ho,hl,_⟩
    · exact hc.opening one_ne_zero
    · exact (hu ((List.append_singleton_inj.mp he).1.symm ▸ hv)).elim
    · exact ho.opening one_ne_zero hl
  exact ⟨⟨hz.unit one_ne_zero,⟨_,_,one_ne_zero,rfl⟩,ho.2.1⟩,ho.1.trans (by omega)⟩

theorem safeTie.double (ht : safeTie w) :
    safeTie (doubleWord w) ∧ depth (doubleWord w) = 2*depth w :=
  ht.1.double ht.2.2.ge

private theorem decline_ne (ht : tied w) : -trigger w ≠ trigger w :=
  (by decide : ∀ a : 𝔽, a ≠ 0 → -a ≠ a) _ ht.trigger_ne

theorem safeTie.decline (ht : safeTie w) :
    Safe (declineWord w) ∧ unitEnd (declineWord w) ∧
    depth (declineWord w) = 2*depth w ∧ secondDepth (declineWord w) = 3*depth w ∧
    secondDepth (declineWord w) < 2*depth (declineWord w) ∧
    (declineWord w).length = w.length+1 := by
  obtain ⟨hs,hu,h⟩ := ht
  have hb := neg_ne_zero.mpr h.trigger_ne
  have hd := (depth_decline h hb (decline_ne h)).1
  obtain ⟨he,hl,_⟩ := hu.regular.two_depth h.ge hb one_ne_zero
  exact ⟨hs.unit hb,⟨_,_,hb,rfl⟩,hd,he,hl,by simp [declineWord]⟩

theorem safeTie.triple (ht : safeTie w) :
    safeTie (tripleWord w) ∧ depth (tripleWord w) = 3*depth w := by
  obtain ⟨hf,hd,_⟩ := ht.2.1.regular.decline_return ht.2.2
    (neg_ne_zero.mpr ht.2.2.trigger_ne) one_ne_zero (decline_ne ht.2.2)
  refine ⟨⟨ht.decline.1.unit one_ne_zero,⟨_,_,one_ne_zero,rfl⟩,?_⟩,hd⟩
  simpa only [tripleWord,declineWord,List.append_assoc,List.cons_append,List.nil_append] using hf.2.1

private theorem seed : safeTie [1] ∧ depth [1] = 2 := by
  have ho := stateC.initial.opening one_ne_zero
  exact ⟨⟨safe_nil.unit one_ne_zero,⟨[],1,one_ne_zero,rfl⟩,ho.2.1⟩,
    ho.1.trans (by rw [initial_depth])⟩

/-- Recurse only on dropping two positions. The length is a sufficient budget. -/
private def buildTie : ℕ → List 𝔽 → List 𝔽
  | 0, _ => [1]
  | k+1, z =>
    if z = [] then [1]
    else if z.getLast? = some 0 then
      if depth z ≤ depth z.dropLast then doubleWord z
      else tripleWord (doubleWord z.dropLast.dropLast)
    else if 2*depth z ≤ secondDepth z then doubleWord z
    else tripleWord (buildTie k z.dropLast.dropLast)

def tieWitness (w : List 𝔽) := buildTie w.length w

private theorem double_length (w : List 𝔽) : (doubleWord w).length = w.length+2 := by
  simp [doubleWord]

private theorem triple_length (w : List 𝔽) : (tripleWord w).length = w.length+2 := by
  simp [tripleWord,declineWord]


private theorem build_spec (n : ℕ) (hs : Safe w) (hn : w.length ≤ n) :
    safeTie (buildTie n w) ∧ depth (buildTie n w) = Q w ∧
      (buildTie n w).length ≤ w.length+2 := by
  induction n generalizing w with
  | zero =>
    have he := List.length_eq_zero_iff.mp (Nat.eq_zero_of_le_zero hn)
    subst w
    exact ⟨seed.1,seed.2,by decide⟩
  | succ n ih =>
    rcases w.eq_nil_or_concat with rfl|⟨p,b,hp⟩
    · rw [buildTie,if_pos rfl]
      exact ⟨seed.1,seed.2,by decide⟩
    rw [List.concat_eq_append] at hp
    subst w
    rw [buildTie,if_neg (by simp),List.getLast?_concat,List.dropLast_concat]
    by_cases hb : b = 0
    · subst b
      rw [if_pos rfl]
      have hq := (zero_scales p).2
      split
      · rename_i hx
        have hd : min (depth p) (secondDepth p) = depth (p++[0]) := by
          by_cases he : depth p = secondDepth p
          · have := zero_min p; omega
          · exact (zero_unequal he).symm
        obtain ⟨ht,hh⟩ := hs.double hs.high_zero.le
        exact ⟨ht,hh.trans (by rw [hq,hd]),(double_length _).le⟩
      · rename_i hx
        have he := zero_rise (lt_of_not_ge hx)
        obtain ⟨v,a,hp,hv,hu,ht,_,_,hd⟩ := hs.prefix.equal_parent he
        have hT : safeTie v := ⟨hv,hu,ht⟩
        obtain ⟨ht',hd'⟩ := hT.double
        obtain ⟨ht'',hd''⟩ := ht'.triple
        have hl : p.length = v.length+1 := by rw [hp]; simp
        have hi : p.dropLast = v := by rw [hp,List.dropLast_concat]
        rw [hi]
        exact ⟨ht'',by rw [hd'',hd',hq,← he,min_self,hd]; omega,
          by rw [triple_length,double_length,List.length_append,hl]; simp⟩
    · rw [if_neg (by exact fun e => hb (Option.some.inj e))]
      split
      · rename_i hh
        obtain ⟨ht,hd⟩ := hs.double hh
        exact ⟨ht,hd.trans (by rw [(unit_scales p hb).2,min_eq_left hh]),(double_length _).le⟩
      · rename_i hh
        obtain ⟨v,a,hp⟩ := (p.eq_nil_or_concat).resolve_left (by
          intro he
          subst p
          exact hh (stateC.initial.opening hb).2.1.ge)
        rw [List.concat_eq_append] at hp
        subst p
        rw [List.dropLast_concat]
        simp only [List.length_append,List.length_singleton] at hn ⊢
        obtain ⟨ht,hd,hl⟩ := ih hs.prefix.prefix (by omega)
        obtain ⟨ht',hd'⟩ := ht.triple
        have hx := lt_of_not_ge hh
        exact ⟨ht',by rw [hd',hd,hs.low_Q hx,hs.two_source hx],by rw [triple_length]; omega⟩

theorem Safe.witness (hs : Safe w) :
    safeTie (tieWitness w) ∧ depth (tieWitness w) = Q w ∧
    (tieWitness w).length ≤ w.length+2 :=
  build_spec _ hs le_rfl

theorem Safe.low_witness (hs : Safe w) (hl : secondDepth w < 2*depth w) :
    ∃ z, safeTie z ∧ secondDepth w = 3*depth z ∧ z.length ≤ w.length := by
  obtain ⟨p,a,b,hp,hv,_,he⟩ := hs.low_source hl
  obtain ⟨ht,hd,hn⟩ := hv.witness
  exact ⟨_,ht,by rw [he,hd],by rw [hp]; simpa using hn⟩

/-- Equality of the two sets of natural numbers, with safety on both sides. -/
theorem tie_spectrum :
    {m : ℕ | ∃ w, Safe w ∧ secondDepth w < 2*depth w ∧ secondDepth w = m} =
    {m : ℕ | ∃ w, safeTie w ∧ 3*depth w = m} := by
  ext m
  constructor
  · rintro ⟨w,hs,hl,rfl⟩
    obtain ⟨z,ht,he,_⟩ := hs.low_witness hl
    exact ⟨z,ht,he.symm⟩
  · rintro ⟨w,ht,rfl⟩
    obtain ⟨hs,_,_,he,hl,_⟩ := ht.decline
    exact ⟨_,hs,hl,he⟩


theorem Safe.declining_pair (hs : Safe w) (hl : secondDepth w < 2*depth w) :
    ∃ z, safeTie z ∧ z.length ≤ w.length ∧ Safe (declineWord z) ∧
      depth (declineWord z) = 2*depth z ∧ secondDepth (declineWord z) = 3*depth z ∧
      secondDepth (declineWord z) = secondDepth w ∧ (declineWord z).length ≤ w.length+1 := by
  obtain ⟨z,ht,he,hn⟩ := hs.low_witness hl
  obtain ⟨hv,_,hd,hy,_,hx⟩ := ht.decline
  exact ⟨z,ht,hn,hv,hd,hy,hy.trans he.symm,by omega⟩

theorem tie_spectrum_of_no_exception : (∀ v, ¬exceptionalStep v) →
    {m : ℕ | ∃ w, secondDepth w < 2*depth w ∧ secondDepth w = m} =
    {m : ℕ | ∃ w, unitEnd w ∧ tied w ∧ 3*depth w = m} := by
  intro hn
  have hh : ∀ w, Safe w := safe_of_no_exception hn
  simpa only [safeTie,hh,true_and,and_assoc] using tie_spectrum

private theorem one_depth (hb : b ≠ 0) : depth [b] = 2 :=
  (stateC.initial.opening hb).1.trans (by rw [initial_depth])

private theorem short_tie (ht : safeTie w) (hl : w.length ≤ 2) : depth w = 2 := by
  obtain ⟨hs,⟨p,b,hb,rfl⟩,hh⟩ := ht
  rcases p.eq_nil_or_concat with rfl|⟨q,a,hp⟩
  · exact one_depth hb
  rw [List.concat_eq_append] at hp
  subst p
  simp only [List.length_append,List.length_singleton] at hl
  have hq : q = [] := List.length_eq_zero_iff.mp (by omega)
  subst q
  by_cases ha : a = 0
  · subst a
    exact (stateC.initial.zero.2.opening hb).1.trans
      (by rw [stateC.initial.zero.1,initial_depth])
  · have hd : depth ([]++[a]) = 2 := one_depth ha
    have he := ((after_unit [] ha).at_tie hb (stateC.initial.opening ha).2.1).1
    have hu : unitEnd ([]++[a]++[b]) := ⟨_,_,hb,rfl⟩
    unfold tied at hh
    have := hs.even_depth hu (by omega)
    omega

/-- Q([1]) = 4 requires three digits. The additive allowance of two is sharp. -/
theorem witness_length_sharp :
    Safe [1] ∧ Q [1] = 4 ∧ (tieWitness [1]).length = 3 ∧
    ∀ z, safeTie z → depth z = Q [1] → 3 ≤ z.length := by
  have hs := seed.1.1
  have hd := seed.2
  have ht := seed.1.2.2
  have hq : Q [1] = 4 := by
    rw [seed.1.2.1.scales.2,min_eq_left ht.ge,hd]
  have lower (z : List 𝔽) (hz : safeTie z) (he : depth z = Q [1]) : 3 ≤ z.length := by
    by_contra! h
    have := short_tie hz (by omega)
    omega
  obtain ⟨hz,he,hl⟩ := hs.witness
  have := lower _ hz he
  rw [List.length_singleton] at hl
  exact ⟨hs,hq,by omega,lower⟩

end WittCarryAtlas.Ternary
