import WittCarryAtlas.High16.Correction

/-! Keeping the degree 14r term, including the boundary where it vanishes. -/
namespace WittCarryAtlas.High16
open Descent16 Companion16

variable {a f x j u S H R E D P G X J U : Series} {r : Nat} {b c : F}

theorem inherited (hp : 0 < r) (hb : b ≠ 0) (hs : Head S (2*r) (-b))
    (he : Head (sub H (scale b (sq S))) (6*r) c) :
    Stem S H (2*r) ∧ H (2*(2*r)) = b := by
  have hz := hs.sq.scale b
  rw [(show ∀ y : F, y ≠ 0 → y*((-y)*(-y)) = y by decide) b hb] at hz
  have hh : Head H (2*(2*r)) b := by
    apply hz.transfer
    intro i hi
    exact (show ∀ v w : F, v-w = 0 → v = w by decide) _ _ (he.1 i (by omega))
  have hn := (show ∀ y : F, y ≠ 0 → -y ≠ 0 by decide) b hb
  exact ⟨⟨by omega,⟨hs.1,fun h => hn (hs.2.symm.trans h)⟩,
    ⟨hh.1,fun h => hb (hh.2.symm.trans h)⟩⟩,hh.2⟩

def expansion (S E R : Series) (b : F) :=
  sub (plus (plus (mul (fourth S) E) (cube E)) (scale b (mul (fifth S) E)))
    (mul (sq S) (plus R (fifth S)))

theorem transfer (hp : 0 < r) (hb : b ≠ 0) (hs : Head S (2*r) (-b))
    (he : Head E (6*r) c) (hr : High (plus R (fifth S)) (10*r)) :
    Head (expansion S E R b) (14*r) c := by
  have hn := (show ∀ z : F, z ≠ 0 → -z ≠ 0 by decide) b hb
  have h₁ := (pow4 hs hn).mul he
  rw [show 4*(2*r)+6*r = 14*r by omega,(show ∀ z : F, 1*z = z by decide) c] at h₁
  have h₂ := h₁.perturb (g:=cube E) (fun i hi => he.cube.1 i (by omega))
  have h₃ := ((pow5 hs hn).mul he).scale b
  have h₄ := h₂.perturb (g:=scale b (mul (fifth S) E)) (fun i hi => h₃.1 i (by omega))
  have h₅ := hs.sq.mul (show Head (plus R (fifth S)) (10*r) 0 from
    ⟨fun i hi => hr i (by omega),hr _ (by omega)⟩)
  rw [show 2*(2*r)+10*r = 14*r by omega,
    (show ∀ z : F, z*0 = 0 by decide) _] at h₅
  have q := h₄.sub h₅
  rw [(show ∀ z : F, z-0 = z by decide) c] at q
  exact q

theorem signed_heads (h : Stem a f r) (w : Window a f x j u r)
    (hb : b ≠ 0) (hs : S = sub j (scale b (sq x)))
    (he : Approx (sub H (scale b (sq S))) (response x j u b) (6*r))
    (hr : Scalar R x r b)
    (hd : Approx D (expansion S (sub H (scale b (sq S))) R b) (14*r))
    (hw : Window S H X J U (2*r)) (br : Branches J X D P G (2*r) b) :
    Head D (14*r) (-(f (2*r))-b) ∧ Head G (14*r) (-(f (2*r))+b) := by
  obtain ⟨hx,hS⟩ := shift h w hs
  have hE := (leading h w b).transfer he
  obtain ⟨stem,coef⟩ := inherited h.pos hb hS hE
  have rem := (cancel hx h.first.2 hS hb hr).2
  have headD := (transfer h.pos hb hS hE rem).transfer hd
  rw [← coef] at br
  have hg := signed stem hw br
  rw [show 7*(2*r) = 14*r by omega,hS.2] at hg
  have g := headD.plus hg
  rw [(show ∀ z y : F, -z-y + -y = -z+y by decide) _ _] at g
  refine ⟨headD,g.transfer ?_⟩
  intro i _
  exact (show ∀ z y : F, z = y+(z-y) by decide) _ _

theorem orders {d g : Nat} (heads : Head D (14*r) (-c-b) ∧ Head G (14*r) (-c+b))
    (hd : Order D d) (hg : Order G g) :
    14*r ≤ d ∧ 14*r ≤ g ∧ (14*r < d ↔ b = -c) ∧ (14*r < g ↔ b = c) := by
  obtain ⟨h₁,h₂⟩ := heads.1.compare hd
  obtain ⟨h₃,h₄⟩ := heads.2.compare hg
  exact ⟨h₁,h₃,h₂.trans ((show ∀ x y : F, -x-y = 0 ↔ y = -x by decide) _ _),
    h₄.trans ((show ∀ x y : F, -x+y = 0 ↔ y = x by decide) _ _)⟩

/-- Exactly one high branch, with the other order known exactly. -/
theorem exchange {d g : Nat} (hc : c ≠ 0) (hb : b ≠ 0)
    (heads : Head D (14*r) (-c-b) ∧ Head G (14*r) (-c+b))
    (hd : Order D d) (hg : Order G g) :
    (b = -c ∧ 14*r < d ∧ g = 14*r) ∨ (b = c ∧ d = 14*r ∧ 14*r < g) := by
  obtain ⟨ld,lg,td,tg⟩ := orders heads hd hg
  have split : ∀ z y : F, z ≠ 0 → y ≠ 0 → (y = -z ∧ y ≠ z) ∨ (y = z ∧ y ≠ -z) := by
    decide
  rcases split c b hc hb with ⟨e,ne⟩|⟨e,ne⟩
  · exact .inl ⟨e,td.mpr e,Nat.le_antisymm (Nat.le_of_not_lt (fun t => ne (tg.mp t))) lg⟩
  · exact .inr ⟨e,Nat.le_antisymm (Nat.le_of_not_lt (fun t => ne (td.mp t))) ld,tg.mpr e⟩

end WittCarryAtlas.High16
