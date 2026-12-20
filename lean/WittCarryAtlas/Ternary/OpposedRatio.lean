import WittCarryAtlas.Ternary.OpposedContext

/-! # The two exact families and the narrow interval -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

variable {w M R : List 𝔽} {a b x : 𝔽} {n r j : ℕ} {digs : Steps}

def narrow (w : List 𝔽) : Prop := ↑(9*W w : ℕ) < 8*d w ∧ 6*d w < ↑(7*W w : ℕ)

def familyRatio (w : List 𝔽) (r j : ℕ) : Prop :=
  32*3^j*(A w).natTrailingDegree = (37*3^j - 2/r)*W w

def longOpposed (l : List (List 𝔽)) : Prop :=
  ∃ more R S pre, l = more ++ R::S::pre ∧ (∀ T ∈ pre, survives T) ∧
    ¬survives S ∧ survives R ∧ (∀ T ∈ more, survives T) ∧
    paired S pre ∧ paired R (S::pre) ∧ mu R = S.headD 0 ∧ 4 ≤ S.length

theorem narrow_nat (w : List 𝔽) : narrow w ↔
    9*W w < 8*(A w).natTrailingDegree ∧ 6*(A w).natTrailingDegree < 7*W w := by
  rw [narrow, d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
    show (6 : ℕ∞) = ↑(6 : ℕ) by rfl, ← ENat.coe_mul, ← ENat.coe_mul, ENat.coe_lt_coe,
    ENat.coe_lt_coe]

theorem First.index (h : First (A w) n x) : (A w).natTrailingDegree = n :=
  ENat.coe_inj.mp ((d_eq_natTrailingDegree w).symm.trans h.order)

theorem signedRatio.even {D T : ℕ} (h : signedRatio w D T x) : 2 ∣ (A w).natTrailingDegree := by
  obtain ⟨k,_,he,_,hf⟩ := h
  rw [hf.index]
  exact dvd_mul_of_dvd_right he _

theorem short_ratio (h : signedRatio w 38 32 x) :
    16*(A w).natTrailingDegree = 19*W w ∧ ¬narrow w := by
  obtain ⟨k,hk,_,hw,hf⟩ := h
  rw [narrow_nat,hw,hf.index]; omega

theorem long_ratio (hd : digs ≠ []) (h : survivor a b digs r j x) {y : 𝔽}
    (hs : signedRatio w (27*3^digs.length + correctionSize digs.length r j)
      (32*3^digs.length) y) :
    (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧ j ≤ digs.length ∧ familyRatio w r j ∧ narrow w := by
  obtain ⟨hl,_,hu⟩ := survivor_size h
  specialize hu hd
  rw [survivor,if_neg hd] at h
  obtain ⟨hj,hj',_,_,hf⟩ := h
  have hr : r = 1 ∨ r = 2 := hf.imp And.left And.left
  obtain ⟨k,hk,_,hw,he⟩ := hs
  refine ⟨hr,hj,hj',?_,?_⟩
  · rw [familyRatio, hw, he.index, correctionSize, if_neg (List.length_pos_iff.mpr hd).ne']
    have hq : 3^digs.length = 3^j * 3^(digs.length-j) := by rw [← pow_add,Nat.add_sub_of_le hj']
    rw [hq]
    have hp : 0 < 3^j := by positivity
    generalize 3^(digs.length-j) = m
    rcases hr with rfl|rfl
    · rw [if_pos rfl, Nat.div_one, ← mul_assoc 10, ← Nat.sub_mul, ← mul_assoc 27, ← Nat.add_mul, show 27*3^j+(10*3^j-2) = 37*3^j-2 by omega]
      ring
    · rw [if_neg (by decide), show 2/2 = (1:ℕ) by decide, ← mul_assoc 10, ← Nat.sub_mul,
        ← mul_assoc 27, ← Nat.add_mul, show 27*3^j+(10*3^j-1) = 37*3^j-1 by omega]
      ring
  · have hh := Nat.mul_lt_mul_of_pos_right hl hk
    have ht := Nat.mul_lt_mul_of_pos_right hu hk
    rw [narrow_nat,hw,he.index]
    ring_nf at hh ht ⊢
    omega

theorem middle_of_even (h : posEven M.length) : ∃ a b digs, M = middle a b digs := by
  suffices ∀ n : ℕ, ∀ L : List 𝔽, L.length = 2*n+2 → ∃ a b digs, L = middle a b digs by
    exact this (M.length/2-1) _ (by unfold posEven at h; omega)
  intro n
  induction n with
  | zero =>
    intro L hl
    match L with
    | [a,b] => exact ⟨a,b,[],rfl⟩
    | [] | [_] | _::_::_::_ => simp at hl
  | succ n ih =>
    intro L
    induction L using List.reverseRec with
    | nil => simp
    | append_singleton L c _ =>
      induction L using List.reverseRec with
      | nil => simp
      | append_singleton L e _ =>
        intro hl
        simp only [List.length_append,List.length_singleton] at hl
        obtain ⟨a,b,digs,rfl⟩ := ih L (by omega)
        exact ⟨a,b,(e,c)::digs,by simp [middle]⟩


theorem opposed_cases {more pre : List (List 𝔽)} (he : blocks w = more ++ R::M::pre)
    (hp : ∀ T ∈ pre, survives T) (hc : ¬survives M) (hs : ∀ T ∈ more, survives T)
    (hl : paired M pre) (hr : paired R (M::pre)) (hm : mu R = M.headD 0) :
    2 ∣ (A w).natTrailingDegree ∧
    ((M.length = 2 ∧ 16*(A w).natTrailingDegree = 19*W w ∧ ¬narrow w) ∨
      (4 ≤ M.length ∧ narrow w ∧ ∃ r j, (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧
        2*j+2 ≤ M.length ∧ familyRatio w r j)) := by
  obtain ⟨a,b,digs,rfl⟩ := middle_of_even hl.2
  rw [(middle_spec a b digs).2.1] at hm
  rw [survives, middle_mu, not_or, not_not] at hc
  obtain ⟨hv,hw,_⟩ := blocks_spec w
  rw [he] at hv hw
  obtain ⟨ha,hb,hd⟩ := (middle_spec a b digs).2.2.1.mp (hv _ (by simp))
  obtain ⟨r,j,x,h⟩ := survivor_exists ha hb hd
  cases pre with
  | nil => simp [paired,posEven] at hl
  | cons S l =>
    have hS : posEven S.length := hl.1
    have hh := opposed_ratio hw hv hp hS hr.2 hc.2 hm hs h
    refine ⟨hh.even,?_⟩
    rw [(middle_spec a b digs).1]
    by_cases hn : digs = []
    · subst digs
      exact .inl ⟨rfl,short_ratio hh⟩
    · have hlen := List.length_pos_iff.mpr hn
      obtain ⟨hf,hj,hj',he',hN⟩ := long_ratio hn h hh
      exact .inr ⟨by omega,hN,r,j,hf,hj,by omega,he'⟩

theorem narrow_classification (hn : narrow w) :
    longOpposed (blocks w) ∧ 2 ∣ (A w).natTrailingDegree ∧
      ∃ r j, (r = 1 ∨ r = 2) ∧ 1 ≤ j ∧ familyRatio w r j := by
  obtain ⟨more,R,M,pre,he,hp,hc,hu,hs,hl,hr,hm⟩ := narrow_interval w hn.1 hn.2
  obtain ⟨hd,hh⟩ := opposed_cases he hp hc hs hl hr hm
  obtain ⟨hlen,_,r,j,hf,hj,_,he'⟩ := hh.resolve_left (fun h => h.2.2 hn)
  exact ⟨⟨more,R,M,pre,he,hp,hc,hu,hs,hl,hr,hm,hlen⟩,hd,r,j,hf,hj,he'⟩

theorem narrow_iff (w : List 𝔽) : narrow w ↔ longOpposed (blocks w) := by
  refine ⟨fun h => (narrow_classification h).1,?_⟩
  rintro ⟨more,R,M,pre,he,hp,hc,_,hs,hl,hr,hm,hlen⟩
  exact ((opposed_cases he hp hc hs hl hr hm).2.resolve_left (by rintro ⟨hh,_⟩; omega)).2.1

theorem narrow_no_power (hn : narrow w) (n : ℕ) : d w ≠ 3^n := by
  rw [d_eq_natTrailingDegree,show (3 : ℕ∞) = ↑(3 : ℕ) by rfl,← Nat.cast_pow]
  intro he
  have hd := (narrow_classification hn).2.1
  rw [ENat.coe_inj.mp he] at hd
  exact (by decide : ¬2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow hd)

theorem flanked (digs : Steps) (hd : validSteps digs) (hc : balance 1 1 digs = 0)
    (h : survivor 1 1 digs r j x) :
    signedRatio ([1,2,0] ++ middle 1 1 digs ++ [0,2,1])
      (27*3^digs.length + correctionSize digs.length r j) (32*3^digs.length)
      (1*((-1)*(if r = 1 then x else x*(-1)))) := by
  have hm : 0 ∉ middle 1 1 digs := (middle_spec _ _ _).2.2.1.mpr ⟨one_ne_zero,one_ne_zero,hd⟩
  have hp : mu [1,2] ≠ 0 := by
    rw [show [1,2] = middle 1 2 [] by rfl, middle_mu,balance]; decide
  have hr : mu [2,1] = 1 := by
    rw [show [2,1] = middle 2 1 [] by rfl, middle_mu,balance]; decide
  apply opposed_ratio (more := []) (l := []) (R := [2,1]) (S := [1,2])
    (a := 1) (b := 1) (by simp [baseWord]) _
    (by simp [survives,hp]) (by decide) (by decide) hc hr (by simp) h
  simp [validBlocks,hm]
  decide

theorem order_12011021 : First (A [1,2,0,1,1,0,2,1]) 76 1 := by
  obtain ⟨k,_,_,hw,hf⟩ := flanked [] (by simp [validSteps]) (by simp [balance])
    (r := 0) (j := 0) (x := 1) (by simp [survivor])
  change 64 = 32*k at hw
  rw [show k = 2 by omega] at hf
  exact hf

end WittCarryAtlas.Ternary
