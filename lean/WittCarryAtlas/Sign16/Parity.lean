import WittCarryAtlas.Sign16.Rule
import WittCarryAtlas.First16.Horizon

/-! Parity and digit negation for zero-free words. -/
open Polynomial
namespace WittCarryAtlas.Sign16
open Witt Ternary
open First16 (mirror)

variable {w : Word} {p : ZMod 3} {k : ℕ}

theorem even_child (hw : 0 ∉ w) (hl : w.length = 2*k) (hp : IsSign p) :
    HasOrder (A (w++[p])) (2*3^k) := by
  have hn : p ≠ 0 := by rcases hp with rfl|rfl <;> simp
  exact (odd_head (w:=w++[p]) (k:=k) (by simp [hw,hn.symm]) (by simp [hl])).1

/-- A tie means B has exactly twice the finite order of A. -/
def Tie (v : Word) := ∃ n : ℕ, HasOrder (A v) n ∧ HasOrder (B v) (2*n)

theorem tie_test (hw : 0 ∉ w) :
    Tie w ↔ w.length % 2 = 1 ∧ beta w ≠ 0 := by
  by_cases h : w.length % 2 = 1
  · obtain ⟨j,hj⟩ : ∃ j, w.length = 2*j+1 := ⟨w.length / 2,by omega⟩
    have ha := (odd_head hw hj).1
    refine ⟨?_,fun t => ⟨_,ha,(odd_tie hw hj).mpr t.2⟩⟩
    rintro ⟨n,hn,hb⟩
    have he := ENat.coe_inj.mp (hn.symm.trans ha)
    subst n
    exact ⟨h,(odd_tie hw hj).mp hb⟩
  · have he : w.length = 2*(w.length/2) := by omega
    have hp := even_child hw he (p:=1) (Or.inl rfl)
    have hm := even_child hw he (p:=-1) (Or.inr rfl)
    rw [show A (w++[1]) = _ from U_append_sign w (Or.inl rfl)] at hp
    rw [show A (w++[-1]) = _ from U_append_sign w (Or.inr rfl)] at hm
    refine ⟨?_,fun t => False.elim (h t.1)⟩
    rintro ⟨n,hn,hb⟩
    exact False.elim (((tie_iff_orders_ne hn hb).mp rfl) (hp.trans hm.symm))

theorem mirror_sum (w : Word) : evenSum (mirror w) = -evenSum w := by
  induction w using List.reverseRecOn with
  | nil => simp [mirror,evenSum]
  | append_singleton w a ih =>
    rw [show mirror (w++[a]) = mirror w ++ [-a] by simp [mirror],
      evenSum_append, evenSum_append, ih, show (mirror w).length = w.length by simp [mirror]]
    split <;> ring

theorem mirror_beta (w : Word) : beta (mirror w) = -beta w := by
  have e : (mirror w).headD 0 = -w.headD 0 := by cases w <;> simp [mirror,List.headD]
  rw [beta,beta,e,mirror_sum]
  ring

theorem mirror_clean (hw : 0 ∉ w) : 0 ∉ mirror w := by
  simpa [mirror] using hw

theorem mirror_tie (hw : 0 ∉ w) : Tie (mirror w) ↔ Tie w := by
  rw [tie_test (mirror_clean hw),tie_test hw,mirror_beta]
  simp [mirror]

theorem mirror_delay (hw : 0 ∉ w) (hl : w.length = 2*k+1) (hp : IsSign p) :
    ((4*3^k : ℕ) : ℕ∞) < (A (mirror w ++ [-p])).trailingDegree ↔
      ((4*3^k : ℕ) : ℕ∞) < (A (w++[p])).trailingDegree := by
  rw [delayed (mirror_clean hw) (k:=k) (by simp [mirror,hl]) (First16.opposite hp),
    delayed hw hl hp,mirror_beta,neg_inj]

theorem necessary (hw : 0 ∉ w) (hp : IsSign p)
    (hne : (A (w++[p])).trailingDegree ≠ (A (mirror w ++ [-p])).trailingDegree) :
    Tie w ∧ p = beta w := by
  by_cases h : w.length % 2 = 1
  · obtain ⟨j,hj⟩ : ∃ j, w.length = 2*j+1 := ⟨w.length / 2,by omega⟩
    have he : p = beta w := by
      by_contra ne
      exact hne ((ordinary hw hj hp ne).trans (ordinary (mirror_clean hw) (k:=j)
        (by simp [mirror,hj]) (First16.opposite hp) (by rwa [mirror_beta,Ne,neg_inj])).symm)
    have hu : p ≠ 0 := by rcases hp with rfl|rfl <;> simp
    exact ⟨(tie_test hw).mpr ⟨h,he ▸ hu⟩,he⟩
  · have he : w.length = 2*(w.length/2) := by omega
    have hm : (mirror w).length = 2*(w.length/2) := by simpa [mirror] using he
    exact False.elim (hne ((even_child hw he hp).trans
      (even_child (mirror_clean hw) hm (First16.opposite hp)).symm))

end WittCarryAtlas.Sign16
