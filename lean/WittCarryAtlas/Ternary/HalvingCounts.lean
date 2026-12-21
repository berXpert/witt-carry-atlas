import WittCarryAtlas.Ternary.HalvingFamily

/-! # Distinct words, terminal run length and signed counts -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev WordSet := Finset (List 𝔽)

def extendBy (S T : WordSet) : WordSet :=
  (S ×ˢ T).image fun p => p.1 ++ p.2

def halvingWords : ℕ → WordSet
  | 0 => {halvingSeed}
  | n+1 => extendBy (halvingWords n) eightBlocks

theorem mem_extendBy {S T : WordSet} :
    w ∈ extendBy S T ↔ ∃ v ∈ S, ∃ l ∈ T, w = v++l := by
  simp only [extendBy,Finset.mem_image,Prod.exists,Finset.mem_product]
  constructor
  · rintro ⟨v,l,⟨hv,hl⟩,h⟩; exact ⟨v,hv,l,hl,h.symm⟩
  · rintro ⟨v,hv,l,hl,rfl⟩; exact ⟨v,l,⟨hv,hl⟩,rfl⟩

theorem mem_halvingWords :
    w ∈ halvingWords n ↔ ∃ ls, validReturns ls ∧ ls.length = n ∧ w = fromSeed ls := by
  induction n generalizing w with
  | zero => simp [halvingWords,fromSeed,validReturns]
  | succ n ih =>
    rw [halvingWords,mem_extendBy]
    constructor
    · rintro ⟨v,hv,l,hl,rfl⟩
      obtain ⟨ls,hs,hlen,rfl⟩ := ih.mp hv
      exact ⟨ls++[l],validReturns_snoc.mpr ⟨hs,hl⟩,by simp [hlen],(fromSeed_snoc _ _).symm⟩
    · rintro ⟨ls,hs,hlen,rfl⟩
      obtain ⟨p,l,rfl⟩ := (List.eq_nil_or_concat ls).resolve_left (by rintro rfl; simp at hlen)
      rw [List.concat_eq_append] at hs hlen ⊢
      obtain ⟨hp,hl⟩ := validReturns_snoc.mp hs
      exact ⟨fromSeed p,ih.mpr ⟨p,hp,by simpa using hlen,rfl⟩,l,hl,fromSeed_snoc _ _⟩

theorem extendBy_card (S : WordSet) {T : WordSet} (ht : T ⊆ eightBlocks) :
    (extendBy S T).card = S.card*T.card := by
  unfold extendBy
  rw [Finset.card_image_of_injOn,Finset.card_product]
  rintro ⟨u,l⟩ hu ⟨v,r⟩ hv h
  have hl := block_length (ht (Finset.mem_product.mp hu).2)
  have hr := block_length (ht (Finset.mem_product.mp hv).2)
  obtain ⟨rfl,rfl⟩ := List.append_inj' (show u++l = v++r from h) (hl.trans hr.symm)
  rfl

theorem halving_count (n : ℕ) : (halvingWords n).card = 8^n := by
  induction n with
  | zero => simp [halvingWords]
  | succ n ih =>
    rw [halvingWords,extendBy_card _ (Finset.Subset.refl eightBlocks),ih,
      show eightBlocks.card = 8 by decide +kernel,pow_succ]

def terminalUnits (w : List 𝔽) := (w.reverse.takeWhile (· != 0)).length

def returnSign (l : List 𝔽) : 𝔽 :=
  if l.headD 0 = 0 then -l[1]?.getD 0 else l[2]?.getD 0

theorem block_class (hw : Crossing w) (hl : l ∈ eightBlocks) :
    terminalUnits (w++l) = terminalUnits l ∧ lowSign (w++l) = returnSign l := by
  rcases Finset.mem_union.mp hl with h|h
  · obtain ⟨i,c,hi,hc,rfl⟩ := block_one h
    constructor
    · simp [terminalUnits,hc]
    · simpa [returnOne,turn,repeatAt,entryOne,entryTwo,returnSign,hi] using
        (hw.return_one hi hc).2.2
  · obtain ⟨b,c,hb,hc,rfl⟩ := block_two h
    constructor
    · simp [terminalUnits,hb,hc]
    · simpa [returnTwo,repeatAt,entryOne,entryTwo,returnSign] using
        (hw.return_two hb hc).2.2


theorem halving_word (hw : w ∈ halvingWords n) :
    OppCross w ∧ w.length = 9+6*n ∧ depth w = 108*18^n ∧ J w = 4*9^n ∧
    lowSign w*discSign w = (-1)^n ∧ discWeight w = 1/(3*2^n) := by
  obtain ⟨ls,hs,rfl,rfl⟩ := mem_halvingWords.mp hw
  obtain ⟨hz,_,hl,hd,hj,ha⟩ := hs.family
  exact ⟨hz,hl,hd,hj,ha,hs.weight⟩

theorem halving_filter (n : ℕ) (p : ℕ → 𝔽 → Prop) [∀ r s, Decidable (p r s)] :
    ((halvingWords (n+1)).filter fun w => p (terminalUnits w) (lowSign w)).card =
      8^n * (eightBlocks.filter fun l => p (terminalUnits l) (returnSign l)).card := by
  let T := eightBlocks.filter fun l => p (terminalUnits l) (returnSign l)
  have he : ((halvingWords (n+1)).filter fun w => p (terminalUnits w) (lowSign w)) =
      extendBy (halvingWords n) T := by
    ext w
    rw [Finset.mem_filter,halvingWords,mem_extendBy,mem_extendBy]
    constructor
    · rintro ⟨⟨v,hv,l,hl,rfl⟩,hp⟩
      obtain ⟨ht,hs⟩ := block_class (halving_word hv).1.1 hl
      rw [ht,hs] at hp
      exact ⟨v,hv,l,Finset.mem_filter.mpr ⟨hl,hp⟩,rfl⟩
    · rintro ⟨v,hv,l,hl,rfl⟩
      obtain ⟨hb,hp⟩ := Finset.mem_filter.mp hl
      obtain ⟨ht,hs⟩ := block_class (halving_word hv).1.1 hb
      exact ⟨⟨v,hv,l,hb,rfl⟩,by rw [ht,hs]; exact hp⟩
  rw [he,extendBy_card _ (show T ⊆ eightBlocks from Finset.filter_subset _ _),halving_count]

theorem halving_runs (n : ℕ) (hr : s = 1 ∨ s = 2) :
    ((halvingWords (n+1)).filter fun w => terminalUnits w = s).card = 4*8^n := by
  refine (halving_filter n (fun r _ => r = s)).trans ?_
  rw [mul_comm]
  congr 1
  rcases hr with rfl|rfl <;> decide +kernel

theorem halving_signed (n : ℕ) (hr : s = 1 ∨ s = 2) (hb : b ≠ 0) :
    ((halvingWords (n+1)).filter fun w => terminalUnits w = s ∧ lowSign w = b).card =
      2*8^n := by
  refine (halving_filter n (fun r a => r = s ∧ a = b)).trans ?_
  rw [mul_comm]
  congr 1
  rcases hr with rfl|rfl <;> rcases sq_eq_one_iff.mp (unit_sq hb) with rfl|rfl <;> decide +kernel

end WittCarryAtlas.Ternary
