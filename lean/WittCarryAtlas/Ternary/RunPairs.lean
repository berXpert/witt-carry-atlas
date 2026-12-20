import WittCarryAtlas.Ternary.TieReturns

/-! # All binary continuations and the two-step order law -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {l : List 𝔽}

/-- Binary strings indexed by their actual digits, built from the right. -/
def unitWords : ℕ → Finset (List 𝔽)
  | 0 => {[]}
  | n+1 => (unitWords n).image (· ++ [1]) ∪ (unitWords n).image (· ++ [-1])

theorem mem_unitWords_succ : l ∈ unitWords (n+1) ↔
    ∃ p ∈ unitWords n, ∃ b : 𝔽, b ≠ 0 ∧ l = p++[b] := by
  rw [unitWords,Finset.mem_union,Finset.mem_image,Finset.mem_image]
  constructor
  · rintro (⟨p,hp,rfl⟩|⟨p,hp,rfl⟩)
    · exact ⟨p,hp,1,one_ne_zero,rfl⟩
    · exact ⟨p,hp,-1,by simp,rfl⟩
  · rintro ⟨p,hp,b,hb,rfl⟩
    rcases sq_eq_one_iff.mp (unit_sq hb) with rfl|rfl
    · exact Or.inl ⟨p,hp,rfl⟩
    · exact Or.inr ⟨p,hp,rfl⟩

theorem mem_unitWords : l ∈ unitWords n ↔ l.length = n ∧ 0 ∉ l := by
  induction n generalizing l with
  | zero => simp [unitWords]; grind
  | succ n ih =>
    rw [mem_unitWords_succ]
    constructor
    · rintro ⟨p,hp,b,hb,rfl⟩
      obtain ⟨hl,hz⟩ := ih.mp hp
      simp [hl,hz,Ne.symm hb]
    · intro hh
      rcases l.eq_nil_or_concat with rfl|⟨p,b,rfl⟩
      · simp at hh
      · simp [List.concat_eq_append] at hh
        exact ⟨p,ih.mpr ⟨hh.1,hh.2.1⟩,b,Ne.symm hh.2.2,List.concat_eq_append⟩

theorem sum_unitWords (n : ℕ) (f : List 𝔽 → ℕ) :
    ∑ l ∈ unitWords (n+1), f l = ∑ l ∈ unitWords n, (f (l++[1]) + f (l++[-1])) := by
  have hd : Disjoint ((unitWords n).image (· ++ [1])) ((unitWords n).image (· ++ [-1])) := by
    rw [Finset.disjoint_left]
    intro x hp hn
    obtain ⟨p,_,rfl⟩ := Finset.mem_image.mp hp
    obtain ⟨q,_,he⟩ := Finset.mem_image.mp hn
    have hh := congrArg List.getLast? he
    rw [List.getLast?_concat,List.getLast?_concat] at hh
    exact (by decide : (-1 : 𝔽) ≠ 1) (Option.some.inj hh)
  rw [unitWords,Finset.sum_union hd,Finset.sum_image,Finset.sum_image,Finset.sum_add_distrib]
  all_goals exact fun _ _ _ _ h => List.append_cancel_right h

theorem card_unitWords (n : ℕ) : (unitWords n).card = 2^n := by
  induction n with
  | zero => simp [unitWords]
  | succ n ih => simpa [ih,pow_succ] using sum_unitWords n (fun _ => 1)

theorem stateR.pair (hr : stateR w) (hh : 2*depth w ≤ secondDepth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    depth (w++[b]++[c]) = 3*depth w ∧ 2*depth (w++[b]++[c]) ≤ secondDepth (w++[b]++[c]) ∧
    (tied (w++[b]++[c]) ↔ ¬cancelsAt w b) := by
  refine ⟨(hr.two_depth hh hb hc).2.2,?_⟩
  by_cases hx : cancelsAt w b
  · have hu := (hr.cancel_pair hx hc).2.2
    exact ⟨hu.le,iff_of_false hu.ne' (not_not.mpr hx)⟩
  have ht : tied (w++[b]++[c]) := by
    rcases hh.eq_or_lt with he|hu
    · have hn : b ≠ trigger w := fun h => hx (cancelsAt_iff.mpr ⟨he.symm,h⟩)
      simpa using (hr.decline_return he.symm hb hc hn).1.2.1
    · simpa using (hr.high_return hu hb hc).1.2.1
  exact ⟨ht.ge,iff_of_true ht hx⟩

theorem stateR.even_units (hr : stateR w) (hh : 2*depth w ≤ secondDepth w)
    (hl : l.length = 2*s) (hz : 0 ∉ l) :
    stateR (w++l) ∧ depth (w++l) = 3^s * depth w ∧ 2*depth (w++l) ≤ secondDepth (w++l) := by
  have hm := mem_unitWords.mpr ⟨hl,hz⟩
  clear hl hz
  induction s generalizing l with
  | zero =>
    simp [unitWords] at hm
    subst l
    simpa using And.intro hr hh
  | succ s ih =>
    rw [Nat.mul_succ] at hm
    obtain ⟨_,hp₁,c,hc,rfl⟩ := mem_unitWords_succ.mp hm
    obtain ⟨p,hp,b,hb,rfl⟩ := mem_unitWords_succ.mp hp₁
    obtain ⟨hr',hd,hh'⟩ := ih hp
    obtain ⟨hd',hu,_⟩ := hr'.pair hh' hb hc
    rw [← List.append_assoc,← List.append_assoc]
    refine ⟨after_unit _ hc,?_,hu⟩
    rw [hd',hd,pow_succ',mul_assoc]

theorem stateR.not_power_after_pairs (hr : stateR w) (hh : 2*depth w ≤ secondDepth w)
    (hl : l.length = 2*s) (hz : 0 ∉ l) {p : ℕ} (hp : p.Prime)
    (hn : p ≠ 3) (hd : p ∣ depth w) (k : ℕ) : depth (w++l) ≠ 3^k := by
  rw [(hr.even_units hh hl hz).2.1]
  intro he
  have h3 := hp.dvd_of_dvd_pow (he ▸ (dvd_mul_of_dvd_right hd (3^s)) : p ∣ 3^k)
  exact hn ((Nat.prime_dvd_prime_iff_eq hp (by decide : Nat.Prime 3)).mp h3)

end WittCarryAtlas.Ternary
