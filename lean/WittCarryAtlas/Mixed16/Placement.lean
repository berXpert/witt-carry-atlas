import WittCarryAtlas.Mixed16.Bound

/-! Three placements and the seven-digit application with explicit rank inputs. -/
noncomputable section
namespace WittCarryAtlas.Mixed16
open EarlySite16 Probes16

variable {p : ℕ} [Fact p.Prime] {X Y U V : Type}

/-- Fixing all other output coordinates at their constant entries selects
a reading by changing either the row selector or the column selector. -/
def LeftRead (M : U → V → ZMod p) (v : Y → V) (F : X → Y → ZMod p) :=
  ∃ a : X → U, ∀ x y, M (a x) (v y) = F x y

def RightRead (M : U → V → ZMod p) (u : X → U) (F : X → Y → ZMod p) :=
  ∃ b : Y → V, ∀ x y, M (u x) (b y) = F x y

def augmented (F : X → Y → ZMod p) : Option X → Y → ZMod p
  | none => fun _ => 1
  | some x => F x

def paired (F G : X → Y → ZMod p) (x : X) : Bool × Y → ZMod p
  | (false,y) => F x y
  | (true,y) => G x y

variable [Fintype Y] [Fintype V] {M : U → V → ZMod p} {u : X → U} {v : Y → V}
  {F G : X → Y → ZMod p}

theorem on_left [Nonempty X] (hc : ∀ x y, M (u x) (v y) = 1) (hf : LeftRead M v F) :
    rk (augmented F) ≤ rk M := by
  obtain ⟨x₀⟩ := ‹Nonempty X›
  obtain ⟨a,ha⟩ := hf
  let rows : Option X → U := fun i => i.elim (u x₀) a
  have e : augmented F = fun i y => M (rows i) (v y) := by
    funext i y
    cases i with
    | none => exact (hc x₀ y).symm
    | some x => exact (ha x y).symm
  rw [e]
  exact project M rows v

theorem on_right (hf : RightRead M u F) (hg : RightRead M u G) :
    rk (paired F G) ≤ rk M := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  let cols : Bool × Y → V := fun t => if t.1 then b t.2 else a t.2
  have e : paired F G = fun x t => M (u x) (cols t) := by
    funext x t
    rcases t with ⟨_|_,y⟩
    · exact (ha x y).symm
    · exact (hb x y).symm
  rw [e]
  exact project M u cols

theorem separated (hc : ∀ x y, M (u x) (v y) = 1)
    (hf : RightRead M u F) (hg : LeftRead M v G) :
    rk F + rk G ≤ rk M + 1 := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  simpa only [ha,hb] using mixed M u b v a hc

theorem all_sites [Nonempty X] (hc : ∀ x y, M (u x) (v y) = 1)
    (hf : LeftRead M v F ∨ RightRead M u F) (hg : LeftRead M v G ∨ RightRead M u G) :
    min (rk (augmented F)) (min (rk (paired F G)) (rk F + rk G - 1)) ≤ rk M := by
  rcases hf with a|a
  · exact (min_le_left _ _).trans (on_left hc a)
  rcases hg with b|b
  · have h := separated hc a b
    omega
  · exact (min_le_right _ _).trans ((min_le_left _ _).trans (on_right a b))

def reading (k : ℕ) (x : Words 3 3) (y : Words 3 4) := col y k x

theorem seven {N : U → V → ZMod 3} {a : Words 3 3 → U} {b : Words 3 4 → V}
    (hc : ∀ x y, N (a x) (b y) = 1)
    (hf : LeftRead N b (reading 6) ∨ RightRead N a (reading 6))
    (hg : LeftRead N b (reading 5) ∨ RightRead N a (reading 5))
    (hr : rk (reading 6) = 26) (hs : rk (reading 5) = 10)
    (hl : rk (augmented (reading 6)) = 27)
    (ht : rk (paired (reading 6) (reading 5)) = 27) :
    27 ≤ rk N ∧
      ((RightRead N a (reading 6) ∧ LeftRead N b (reading 5)) ∨
       (RightRead N a (reading 5) ∧ LeftRead N b (reading 6)) → 35 ≤ rk N) := by
  constructor
  · have h := all_sites hc hf hg
    rw [hr,hs,hl,ht] at h
    exact h
  · rintro (⟨f,g⟩ | ⟨g,f⟩)
    · have h := separated hc f g
      omega
    · have h := separated hc g f
      omega

end WittCarryAtlas.Mixed16
