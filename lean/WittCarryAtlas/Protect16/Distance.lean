import WittCarryAtlas.Fiber16.Labels

/-! Label recovery under any number of known coordinate erasures. -/
namespace WittCarryAtlas.Protect16
open Fiber16

variable {W O A : Type} {n : Nat}

def keep (read : W → Fin n → O) (lost : List (Fin n)) (w : W) :
    {i : Fin n // i ∉ lost} → O := fun i => read w i.val

def Safe (r : Nat) (read : W → Fin n → O) (target : W → A) : Prop :=
  ∀ lost : List (Fin n), lost.length ≤ r → Recovers (keep read lost) target

theorem size {l m : List (Fin n)} (hd : l.Nodup) (hs : ∀ i ∈ l, i ∈ m) :
    l.length ≤ m.length := by
  induction l generalizing m with
  | nil => simp
  | cons i l ih =>
    obtain ⟨hi,hl⟩ := List.nodup_cons.mp hd
    have mem : i ∈ m := hs i (by simp)
    have h : l.length ≤ (m.erase i).length := by
      apply ih hl
      intro j hj
      have ne : j ≠ i := by intro eq; subst j; contradiction
      exact (List.mem_erase_of_ne ne).mpr (hs j (by simp [hj]))
    rw [List.length_erase_of_mem mem] at h
    have pos : 0 < m.length := by cases m <;> simp_all
    simp only [List.length_cons]
    omega

variable [DecidableEq O]

def support (a b : Fin n → O) : List (Fin n) :=
  (List.finRange n).filter (fun i => decide (a i ≠ b i))

def dist (a b : Fin n → O) : Nat := (support a b).length

theorem mem {a b : Fin n → O} {i : Fin n} :
    i ∈ support a b ↔ a i ≠ b i := by
  simp [support,List.mem_finRange]

theorem distinct (a b : Fin n → O) : (support a b).Nodup := by
  apply List.Pairwise.sublist List.filter_sublist
  apply List.pairwise_iff_getElem.mpr
  intro i j hi hj lt
  intro h
  have e := congrArg Fin.val h
  simp at e
  omega

variable {read : W → Fin n → O} {target : W → A} {r : Nat}

theorem distance [Inhabited A] :
    Safe r read target ↔ ∀ x y, target x ≠ target y → r < dist (read x) (read y) := by
  constructor
  · intro h x y ne
    apply Nat.lt_of_not_le
    intro le
    apply collision (x:=x) (y:=y) _ ne (h (support (read x) (read y)) le)
    funext i
    exact Classical.byContradiction (fun e => i.property (mem.mpr e))
  · intro h lost le
    apply fibers.mpr
    intro x y eq
    apply Classical.byContradiction
    intro ne
    have sub : ∀ i ∈ support (read x) (read y), i ∈ lost := by
      intro i hi
      apply Classical.byContradiction
      intro keepi
      exact mem.mp hi (congrFun eq ⟨i,keepi⟩)
    exact Nat.not_lt_of_ge (Nat.le_trans (size (distinct _ _) sub) le) (h x y ne)

theorem two {a b : Fin n → O} : 1 < dist a b ↔
    ∃ i j, i ≠ j ∧ a i ≠ b i ∧ a j ≠ b j := by
  constructor
  · intro h
    unfold dist at h
    refine ⟨(support a b)[0],(support a b)[1],?_,mem.mp (List.getElem_mem _),
      mem.mp (List.getElem_mem _)⟩
    exact fun e => Nat.zero_ne_one ((List.getElem_inj (distinct a b)).mp e)
  · rintro ⟨i,j,ne,hi,hj⟩
    have nd : [i,j].Nodup := by simp [ne]
    have sub : ∀ k ∈ [i,j], k ∈ support a b := by
      intro k hk
      simp at hk
      rcases hk with rfl|rfl
      · exact mem.mpr hi
      · exact mem.mpr hj
    exact size nd sub

theorem one [Inhabited A] :
    Safe 1 read target ↔ ∀ x y, target x ≠ target y →
      ∃ i j, i ≠ j ∧ read x i ≠ read y i ∧ read x j ≠ read y j := by
  simp only [distance,two]

end WittCarryAtlas.Protect16
