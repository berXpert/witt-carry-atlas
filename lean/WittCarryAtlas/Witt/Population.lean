import WittCarryAtlas.Witt.DigitCounts

/-! # Populations of genuine responses, including both endpoint digits -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

open Finset

abbrev DigitWord (p : ℕ) := ZMod p × List (ZMod p) × ZMod p

def digitWords (p : ℕ) [Fact p.Prime] (n : ℕ) : Finset (DigitWord p) :=
  univ ×ˢ (interiors p n ×ˢ univ)

theorem mem_digitWords {v : DigitWord p} : v ∈ digitWords p n ↔ v.2.1.length = n := by
  simp [digitWords,mem_interiors]

def readWord (v : DigitWord p) : (ZMod p)[X] :=
  response (WittVector.mk p fun
    | 0 => C v.1
    | i+1 => C ((v.2.1 ++ [v.2.2])[i]?.getD 0)) X (v.2.1.length+1)

variable {v : DigitWord p}

theorem readWord_silent (ha : v.1 = 0) : readWord v = 0 := by
  apply response_silent _ _ _ (Nat.succ_pos _)
  change C v.1 = 0
  rw [ha,map_zero]

theorem readWord_active (h : 5 ≤ p) (ha : v.1 ≠ 0) :
    HasOrder (readWord v) (2^nonzeroDigits v.2.1) ∧
    (readWord v).trailingCoeff = firstValue v.2.1 := by
  let x : WittVector p (ZMod p)[X] := WittVector.mk p fun
    | 0 => C v.1
    | i+1 => C ((v.2.1 ++ [v.2.2])[i]?.getD 0)
  obtain ⟨ho,hc⟩ := response_doubling (w := v.2.1) h x ha rfl (fun i hi => by
    change C ((v.2.1 ++ [v.2.2])[i]?.getD 0) = _
    rw [List.getElem?_append_left hi])
  refine ⟨ho,?_⟩
  rw [trailingCoeff,natTrailingDegree_eq_of_trailingDegree_eq_some
    (show HasOrder (readWord v) (2^nonzeroDigits v.2.1) from ho)]
  exact hc

theorem readWord_zero_iff (h : 5 ≤ p) : readWord v = 0 ↔ v.1 = 0 := by
  refine ⟨fun he => by_contra fun ha => ?_,readWord_silent⟩
  have ho := (readWord_active h ha).1
  rw [HasOrder,he,trailingDegree_zero] at ho
  exact ENat.coe_ne_top _ ho.symm

theorem readWord_order_iff (h : 5 ≤ p) (k : ℕ) :
    (readWord v).trailingDegree = ↑(2^k : ℕ) ↔ v.1 ≠ 0 ∧ nonzeroDigits v.2.1 = k := by
  by_cases ha : v.1 = 0
  · rw [readWord_silent ha,trailingDegree_zero]
    exact iff_of_false (fun he => ENat.coe_ne_top _ he.symm) (fun he => he.1 ha)
  rw [(readWord_active h ha).1,ENat.coe_inj]
  simp only [ha,ne_eq,not_false_eq_true,true_and]
  exact (pow_right_strictMono₀ (by decide : (1:ℕ) < 2)).injective.eq_iff

theorem readWord_signed_iff (h : 5 ≤ p) (k : ℕ) (z : ZMod p) :
    (readWord v).trailingDegree = ↑(2^k : ℕ) ∧ (readWord v).trailingCoeff = z ↔
      v.1 ≠ 0 ∧ nonzeroDigits v.2.1 = k ∧ firstValue v.2.1 = z := by
  rw [readWord_order_iff h,and_assoc]
  exact and_congr_right fun ha => by rw [(readWord_active h ha).2]

theorem active_population (n : ℕ) (P : DigitWord p → Prop) [DecidablePred P]
    (Q : List (ZMod p) → Prop) [DecidablePred Q]
    (he : ∀ v, P v ↔ v.1 ≠ 0 ∧ Q v.2.1) :
    ((digitWords p n).filter P).card =
    (p-1)*((∑ w ∈ interiors p n, if Q w then 1 else 0)*p) := by
  have hs (a : ZMod p) :
      (∑ w ∈ interiors p n, ∑ _b : ZMod p, if a ≠ 0 ∧ Q w then 1 else 0) =
      if a = 0 then 0 else (∑ w ∈ interiors p n, if Q w then 1 else 0)*p := by
    by_cases ha : a = 0
    · simp [ha]
    rw [if_neg ha,sum_mul]
    apply sum_congr rfl
    intro w _
    by_cases hw : Q w <;> simp [hw,ha,ZMod.card]
  rw [show ((digitWords p n).filter P).card =
    ∑ v ∈ digitWords p n, if P v then 1 else 0 by simp,digitWords,sum_product]
  simp only [sum_product,he,hs,sum_zero_units,zero_add]

theorem order_population (h : 5 ≤ p) (n k : ℕ) :
    ((digitWords p n).filter fun v => (readWord v).trailingDegree = ↑(2^k : ℕ)).card =
      p*(p-1)*n.choose k*(p-1)^k := by
  rw [active_population n _ (fun w => nonzeroDigits w = k) (fun _ => readWord_order_iff h k),
    support_count]
  ring

theorem signed_population (h : 5 ≤ p) (n k : ℕ) {z : ZMod p} (hz : z ≠ 0) :
    ((digitWords p n).filter fun v =>
      (readWord v).trailingDegree = ↑(2^(k+1) : ℕ) ∧ (readWord v).trailingCoeff = z).card =
      p*n.choose (k+1)*(p-1)^(k+1) := by
  rw [active_population n _ (fun w => nonzeroDigits w = k+1 ∧ firstValue w = z)
      (fun _ => readWord_signed_iff h (k+1) z),firstValue_count h hz,pow_succ]
  ring

theorem firstValue_no_units (w : List (ZMod p)) (hw : nonzeroDigits w = 0) :
    firstValue w = -1 := by
  induction w using List.reverseRec with
  | nil => rfl
  | append_singleton w b ih =>
    rw [digits_snoc] at hw
    by_cases hb : b = 0
    · simp [hb] at hw
      simp [firstValue_snoc,ih hw,hb,nextLow]
    · simp [hb] at hw

theorem unit_order_population (h : 5 ≤ p) (n : ℕ) (z : ZMod p) :
    ((digitWords p n).filter fun v =>
      (readWord v).trailingDegree = 1 ∧ (readWord v).trailingCoeff = z).card =
      if z = -1 then p*(p-1) else 0 := by
  have he (v : DigitWord p) (ho : (readWord v).trailingDegree = 1) :
      (readWord v).trailingCoeff = -1 := by
    obtain ⟨ha,hw⟩ := (readWord_order_iff (v := v) h 0).mp (by simpa using ho)
    exact (readWord_active h ha).2.trans (firstValue_no_units _ hw)
  by_cases hz : z = -1
  · rw [if_pos hz]
    have he' (v : DigitWord p) : ((readWord v).trailingDegree = 1 ∧
        (readWord v).trailingCoeff = z) ↔ (readWord v).trailingDegree = 1 :=
      ⟨And.left,fun ho => ⟨ho,(he v ho).trans hz.symm⟩⟩
    simp only [he']
    simpa using order_population h n 0
  · rw [if_neg hz,card_eq_zero,filter_eq_empty_iff]
    exact fun v _ hv => hz (hv.2.symm.trans (he v hv.1))

theorem silent_population (h : 5 ≤ p) (n : ℕ) :
    ((digitWords p n).filter fun v => readWord v = 0).card = p^(n+1) := by
  rw [show ((digitWords p n).filter fun v => readWord v = 0).card =
    ∑ v ∈ digitWords p n, if readWord v = 0 then 1 else 0 by simp,digitWords,sum_product]
  simp only [sum_product,readWord_zero_iff h]
  rw [sum_eq_single_of_mem (0 : ZMod p) (mem_univ _)]
  · simp [interiors_card,ZMod.card,pow_succ]
  · intro a _ ha; simp [ha]

theorem single_population (p : ℕ) [Fact p.Prime] :
    ((univ : Finset (ZMod p)).filter fun a =>
      response (teichmuller p (C a)) X 0 = X).card = p := by
  simp [response_at_zero,ZMod.card]


theorem normalized_signed_population (h : 5 ≤ p) (n k : ℕ) {z : ZMod p} (hz : z ≠ 0) :
    ((interiors p n).filter fun w =>
      d w = ↑(2^(k+1) : ℕ) ∧ (A w).trailingCoeff = z).card =
      n.choose (k+1)*(p-1)^k := by
  have he (w : List (ZMod p)) :
      (d w = ↑(2^(k+1) : ℕ) ∧ (A w).trailingCoeff = z) ↔
      nonzeroDigits w = k+1 ∧ firstValue w = z := by
    rw [(doubling h w).1,(doubling h w).2,ENat.coe_inj,
      (pow_right_strictMono₀ (by decide : (1:ℕ) < 2)).injective.eq_iff]
  simp only [he]
  simpa using firstValue_count h hz n k

/-- Even with the prefix and trailing zeros fixed, there is a unique last unit. -/
theorem last_unit_iff (h : 5 ≤ p) (w : List (ZMod p)) (n : ℕ) {b z : ZMod p}
    (hb : b ≠ 0) (hz : z ≠ 0) :
    (A (w ++ [b] ++ List.replicate n 0)).trailingCoeff = z ↔
    b = (A w).trailingCoeff^2/(2*z) := by
  induction n with
  | zero =>
    simp only [List.replicate_zero,List.append_nil,(doubling h _).2,firstValue_snoc]
    exact nextLow_iff h hb hz _
  | succ n ih =>
    rw [List.replicate_succ',← List.append_assoc,(doubling_zero h _).2]
    exact ih

end WittCarryAtlas.Witt
