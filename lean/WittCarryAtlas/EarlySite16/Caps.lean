import WittCarryAtlas.EarlySite16.Late

/-! The scalar submatrix lower bound is common to all three placements. -/
noncomputable section
namespace WittCarryAtlas.EarlySite16
open Module Probes16
variable {p j s : ℕ} [Fact p.Prime] {I J : Type} [Fintype I] [Fintype J]

theorem scalar (L : Words p j → Words p s → Option I → ZMod p)
    (R : Words p j → Words p s → Option J → ZMod p)
    (i : Option I) (k : Option J) :
    let d := rk (fun x y => L x y i * R x y k)
    d ≤ rk (both L R) ∧ d ≤ rk (apart L R) ∧ d ≤ rk (afterBoth L R) :=
  ⟨project (both L R) id (fun y => (i,y,k)),
   project (apart L R) (fun x => (x,i)) (fun y => (y,k)),
   project (afterBoth L R) (fun x => (x,i,k)) id⟩

theorem last_lower (p j s : ℕ) [Fact p.Prime] (l : I → ℕ) (r : J → ℕ)
    (hlast : (∃ i, l i = j+s) ∨ (∃ k, r k = j+s)) :
    let L := block p j (s+1) l
    let R := block p j (s+1) r
    let d := rk (fun (x : Words p j) (y : Words p (s+1)) => col y (j+s) x)
    d ≤ rk (both L R) ∧ d ≤ rk (apart L R) ∧ d ≤ rk (afterBoth L R) := by
  dsimp only
  rcases hlast with ⟨i,h⟩ | ⟨k,h⟩
  · simpa only [block,h,mul_one] using
      scalar (block p j (s+1) l) (block p j (s+1) r) (some i) none
  · simpa only [block,h,one_mul] using
      scalar (block p j (s+1) l) (block p j (s+1) r) none (some k)

omit [Fintype I] [Fintype J] in
theorem before (p j s : ℕ) [Fact p.Prime] (l : I → ℕ) (r : J → ℕ) :
    rk (both (block p j s l) (block p j s r)) ≤ p^j := by
  refine (row_count _).trans ?_
  simp [Words,ZMod.card]

theorem between (p j s : ℕ) [Fact p.Prime] (l : I → ℕ) (r : J → ℕ)
    (hl : ∀ i, l i < j) :
    rk (apart (block p j s l) (block p j s r)) ≤ p^j := by
  rw [(placement p j s l r hl).1]
  refine (row_count _).trans ?_
  simp [Words,ZMod.card]

omit [Fintype I] [Fintype J] in
theorem final_cut (p j : ℕ) [Fact p.Prime] (l : I → ℕ) (r : J → ℕ) :
    rk (afterBoth (block p j 0 l) (block p j 0 r)) = 1 := by
  let m := afterBoth (block p j 0 l) (block p j 0 r)
  have he : Submodule.span (ZMod p) (Set.range m) = ⊤ := by
    apply top_unique
    intro f _
    have h : f = f 0 • m (0,none,none) := by
      funext x
      rw [Subsingleton.elim x 0]
      simp [m,afterBoth,block]
    rw [h]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨_,rfl⟩)
  change rk m = 1
  unfold rk
  rw [he]
  simp [Words]

end WittCarryAtlas.EarlySite16
