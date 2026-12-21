import WittCarryAtlas.Ternary.Family17
import Mathlib.Data.List.FinRange
import Mathlib.Data.Finset.Powerset

/-! # Unique parsing and counts at fixed weight -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

private theorem sign_inj : Function.Injective digit17 := by
  intro a b
  cases a <;> cases b <;> decide

theorem parse17 : Function.Injective (List.flatMap block17) := by
  intro ls
  induction ls with
  | nil =>
    rintro (_ | ⟨⟨_|_,s,t⟩,rs⟩) h <;> simp [block17] at *
  | cons a ls ih =>
    rintro (_ | ⟨b,rs⟩) h
    · rcases a with ⟨_|_,s,t⟩ <;> simp [block17] at h
    rcases a with ⟨_|_,s,t⟩ <;> rcases b with ⟨_|_,u,v⟩ <;>
      simp [block17,digit17_ne,Ne.symm (digit17_ne _),sign_inj.eq_iff] at h
    all_goals grind

abbrev Plan17 (m : ℕ) := Finset (Fin m) × (Fin m → Bool × Bool)

def moves17 (p : Plan17 m) : List Move17 :=
  List.ofFn fun j => (decide (j ∈ p.1),p.2 j)

theorem moves17_inj : Function.Injective (moves17 (m := m)) := by
  rintro ⟨s,f⟩ ⟨t,g⟩ h
  have hh := List.ofFn_inj.mp h
  have he (j : Fin m) := congrFun hh j
  simp only [Prod.mk.injEq,decide_eq_decide] at he
  exact Prod.ext (Finset.ext fun j => (he j).1) (funext fun j => (he j).2)

theorem moves17_count (p : Plan17 m) : halves17 (moves17 p) = p.1.card := by
  let f := fun j : Fin m => (decide (j ∈ p.1),p.2 j)
  let l := (List.finRange m).filter fun j => decide (j ∈ p.1)
  have hh : l.toFinset = p.1 := by ext; simp [l]
  have hn : l.Nodup := (List.nodup_finRange _).filter _
  have he : moves17 p = (List.finRange m).map f := by
    simp [moves17,f,List.finRange,List.map_ofFn,Function.comp_def]
  rw [halves17,he,List.filter_map,List.length_map,← hh, List.toFinset_card_of_nodup hn]
  rfl

theorem moves17_all (ls : List Move17) : ∃ p : Plan17 ls.length, moves17 p = ls := by
  refine ⟨(Finset.univ.filter fun j => (ls.get j).1,fun j => (ls.get j).2),?_⟩
  simp [moves17]

theorem input_length17 (ls : List Move17) :
    (input17 ls).length = 11+2*ls.length+4*halves17 ls := by
  have he : seed17.length = 11 := rfl
  simp only [input17,List.length_append,he,halves17]
  induction ls with
  | nil => rfl
  | cons a ls ih =>
    rcases a with ⟨_|_,s,t⟩ <;> simp [block17] at ih ⊢ <;> omega

def entry17 (b : 𝔽) (p : Plan17 m) := end17 (input17 (moves17 p)) b

theorem entry17_inj (b : 𝔽) : Function.Injective (entry17 (m := m) b) := by
  intro p q h
  simp only [entry17,end17,source17,mid17,start17,zz,twoZeros,repeatAt,entryTwo,
    entryOne,input17,List.append_cancel_right_eq,List.append_cancel_left_eq] at h
  exact moves17_inj (parse17 h)

def entries17 (m n : ℕ) (b : 𝔽) : Finset (List 𝔽) :=
  ((Finset.univ.powersetCard n) ×ˢ (Finset.univ : Finset (Fin m → Bool × Bool))).image
    (entry17 (m := m) b)

theorem entries17_card (m n : ℕ) (b : 𝔽) :
    (entries17 m n b).card = m.choose n * 4^m := by
  rw [entries17,Finset.card_image_of_injective _ (entry17_inj b),Finset.card_product,
    Finset.card_powersetCard]
  simp

theorem mem_entries17 :
    w ∈ entries17 m n b ↔ ∃ ls, ls.length = m ∧ halves17 ls = n ∧ w = end17 (input17 ls) b := by
  simp only [entries17,Finset.mem_image,Finset.mem_product,Finset.mem_powersetCard,
    Finset.subset_univ,true_and,Finset.mem_univ,and_true]
  constructor
  · rintro ⟨p,hp,rfl⟩
    exact ⟨moves17 p,by simp [moves17],(moves17_count p).trans hp,rfl⟩
  · rintro ⟨ls,rfl,hn,rfl⟩
    obtain ⟨p,hp⟩ := moves17_all ls
    exact ⟨p,by rw [← moves17_count,hp,hn],by rw [entry17,hp]⟩


theorem entries17_spec (hb : b ≠ 0) (hw : w ∈ entries17 m n b) :
    OppCross w ∧ w.length = 20+2*m+4*n ∧ lowSign w = b ∧
    discSign w = b*(-1)^n ∧ discWeight w = 4+1/(16*2^n) := by
  obtain ⟨ls,rfl,rfl,rfl⟩ := mem_entries17.mp hw
  obtain ⟨ho,ha,hf⟩ := (family17 ls).finish hb
  refine ⟨ho,?_,ha,hf⟩
  simp only [end17,source17,mid17,start17,zz,twoZeros,repeatAt,entryTwo,entryOne,
    List.length_append,List.length_cons,List.length_nil,input_length17]
  omega

theorem signed_count17 (m n : ℕ) :
    Disjoint (entries17 m n 1) (entries17 m n (-1)) ∧
    (entries17 m n 1 ∪ entries17 m n (-1)).card = 2*(m.choose n*4^m) := by
  have hd : Disjoint (entries17 m n 1) (entries17 m n (-1)) := by
    apply Finset.disjoint_left.mpr
    intro w hp hq
    have hx := (entries17_spec one_ne_zero hp).2.2.1
    have hy := (entries17_spec (by decide) hq).2.2.1
    exact (show (1:𝔽) ≠ -1 by decide) (hx.symm.trans hy)
  exact ⟨hd,by rw [Finset.card_union_of_disjoint hd,entries17_card,entries17_card,two_mul]⟩

end WittCarryAtlas.Ternary
