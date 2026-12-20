import WittCarryAtlas.Ternary.FiniteRows

/-! # Soundness of the executable whole-state checker -/
namespace WittCarryAtlas.Ternary.Rows

/-- Capped d, capped e, three target indices and the entire packed state. -/
abbrev Vertex := ℕ × ℕ × ℕ × ℕ × ℕ × ℕ
abbrev Table := ℕ → Vertex

def label (g : Table) (i : ℕ) := ((g i).1,(g i).2.1)

def target (g : Table) (i b : ℕ) :=
  let v := (g i).2.2
  if b = 0 then v.1 else if b = 1 then v.2.1 else v.2.2.1

def state (g : Table) (i : ℕ) := (g i).2.2.2.2.2

def checkVertex (K L N : ℕ) (g : Table) (i : ℕ) : Bool :=
  let edge := fun b => decide (target g i b < N) &&
    (step K L (state g i) b == state g (target g i b))
  edge 0 && edge 1 && edge 2 &&
    (label g i == labels K L (state g i) (state g (target g i 0)))

def screenVertex (K P : ℕ) (g : Table) (i : ℕ) : Bool :=
  let test := fun b => edgePass K P (label g i).1
    (label g (target g i b)).1 (label g (target g (target g i b) 0)).1
  test 1 && test 2

/-- A block can be checked independently even when some edges leave it. -/
def block (f : ℕ → Bool) (start len : ℕ) := (List.range len).all (fun i => f (start+i))

def check (K L N : ℕ) (g : Table) :=
  decide (0 < N) && (initial K L == state g 0) && block (checkVertex K L N g) 0 N

variable {g : Table} {K L N P : ℕ} {f : ℕ → Bool}

theorem block_iff {start len : ℕ} :
    block f start len = true ↔ ∀ i, start ≤ i → i < start+len → f i = true := by
  simp only [block,List.all_eq_true,List.mem_range]
  constructor
  · intro h i hi hil
    simpa [Nat.add_sub_of_le hi] using h (i-start) (by omega)
  · exact fun h i hi => h _ (by omega) (by omega)

theorem block_join {start m n : ℕ}
    (ha : block f start m = true) (hb : block f (start+m) n = true) :
    block f start (m+n) = true := by
  rw [block_iff] at *
  intro i hi hil
  by_cases h : i < start+m
  · exact ha i hi h
  · exact hb i (by omega) (by omega)

theorem check_sound (hl : 0 < L) (hk : K < H L) (hc : check K L N g = true) :
    Covers K N (label g) (target g) := by
  simp only [check,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq,block_iff,zero_add] at hc
  obtain ⟨⟨hn,hr⟩,ha⟩ := hc
  have hv (i : ℕ) (hi : i < N) := ha i (Nat.zero_le _) hi
  simp only [checkVertex,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at hv
  refine simulation_covers (Sim K L) (fun s i => i < N ∧ s = state g i) (step K L)
    (fun s => labels K L s (step K L s 0)) ⟨_,initial_sim K L,hn,hr⟩
    (fun _ _ h => h.step hl hk) (fun _ _ h => h.labels (h.step hl hk 0) hl) ?_ ?_
  · rintro _ i ⟨hi,rfl⟩
    exact ⟨hi,by dsimp only; rw [(hv i hi).1.1.1.2]; exact (hv i hi).2⟩
  · rintro _ i ⟨hi,rfl⟩ b hb
    obtain ⟨⟨⟨h₀,h₁⟩,h₂⟩,_⟩ := hv i hi
    rcases (show b = 0 ∨ b = 1 ∨ b = 2 by omega) with rfl | rfl | rfl
    · exact h₀
    · exact h₁
    · exact h₂

theorem screen_sound (hs : block (screenVertex K P g) 0 N = true) :
    Screens K N P (label g) (target g) := by
  intro i hi b hp hb
  have h := block_iff.mp hs i (by omega) (by omega)
  simp only [screenVertex,Bool.and_eq_true] at h
  rcases (show b = 1 ∨ b = 2 by omega) with rfl | rfl
  · exact h.1
  · exact h.2

end WittCarryAtlas.Ternary.Rows
