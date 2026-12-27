import WittCarryAtlas.Binomial.Aux18
import WittCarryAtlas.Ternary.EntryWindows

/-! # Reconstruct the two delayed responses from shorter jets -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Delay19
open Witt Ternary Transport18 Response18 List18 Last18 Inner18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b x β : 𝔽} {p q : 𝒫} {m k t : ℕ}

def stepA (a : 𝔽) (p q : 𝒫) := q-C a*p^2
def outA (a b : 𝔽) (p q : 𝒫) :=
  p^3+C a*p^4+p^5-C b*(stepA a p q)^2
def outB (a b : 𝔽) (p q : 𝒫) :=
  (stepA a p q)^3+C b*(stepA a p q)^4

private theorem first (w : List 𝔽) (ha : a ≠ 0) :
    A (w++[a]) = B w-C a*A w^2 := U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha))

theorem pair (h : Start w m x β) (ha : a ≠ 0) (hb : b ≠ 0)
    (hl : 27*m ≤ k) (hu : k ≤ 36*m) (ht : t ≤ 54*m) (ht' : t ≤ 3*(k-12*m))
    (hp : Van (A w-p) (k-18*m)) (hq : Van (B w-q) (k-12*m)) :
    Van (A (w++[a]++[b])-outA a b p q) k ∧
    Van (B (w++[a]++[b])-outB a b p q) t := by
  have pl : Van p (6*m) := by simpa using h.low.1.sub (hp.cut (by omega : 6*m ≤ k-18*m))
  have hy : Van (A (w++[a])-stepA a p q) (k-12*m) := by
    rw [first w ha,stepA]
    convert hq.sub (((hp.squares h.low.1 pl).left (C a)).cut (by omega : k-12*m ≤ k-18*m+6*m)) using 1
    ring
  have yl : Van (stepA a p q) (12*m) := by
    simpa using (h.first_low ha).sub (hy.cut (by omega : 12*m ≤ k-12*m))
  constructor
  · rw [first _ hb,outA]
    have h3 := hp.cube.cut (show k ≤ 3*(k-18*m) by omega)
    have h4 := ((hp.raise pl (by omega) 3).left (C a)).cut (show k ≤ k-18*m+3*(6*m) by omega)
    have h5 := (hp.raise pl (by omega) 4).cut (show k ≤ k-18*m+4*(6*m) by omega)
    have h2 := ((hy.squares (h.first_low ha) yl).left (C b)).cut (show k ≤ k-12*m+12*m by omega)
    convert ((h.z ha).cut hu).add (((h3.add h4).add h5).sub h2) using 1
    ring
  · apply ((h.v ha hb).cut ht).trans
    have h4 := ((hy.raise yl (by omega) 3).left (C b)).cut (show t ≤ k-12*m+3*(12*m) by omega)
    unfold outB
    convert (hy.cube.cut ht').add h4 using 1
    ring

def short (z : ℕ) := run (seed z 2 1 1 1 1) [(2,1),(2,2),(1,1)]
def predict (p q : 𝒫) := stepA 2 (outA 2 1 p q) (outB 2 1 p q)
private theorem two : (2:𝔽) ≠ 0 := by decide

theorem reconstruct (z : ℕ) (hp : Van (A (short z)-p) 974) (hq : Van (B (short z)-q) 1460) :
    Van (A (prior z++[2])-predict p q) 3890 := by
  let l : Pairs := [(2,1),(2,2),(1,1)]
  have hl : List18.Units l := by simp [List18.Units,l]; decide
  have hs := word_start z two one_ne_zero one_ne_zero one_ne_zero one_ne_zero hl
  rw [show 3*3^l.length = 81 by decide] at hs
  have h : Start (short z) 81 (-(2:𝔽)) (trit (2-1-1) l) := hs
  obtain ⟨hu,hv⟩ := pair (k:=2432) (t:=3890) h two one_ne_zero
    (by decide) (by decide) (by decide) (by decide) hp hq
  have low := (h.next two one_ne_zero).low.1
  have low' : Van (outA 2 1 p q) 1458 := by
    simpa using low.sub (hu.cut (show 1458 ≤ 2432 by decide))
  rw [show prior z = short z++[2]++[1] by simp [prior,short,run],first _ two,predict,stepA]
  convert hv.sub ((hu.squares low low').left (C (2:𝔽))) using 1
  ring

theorem noPrefix (hp : Van (A (short 0)-p) 974) (hq : Van (B (short 0)-q) 1460)
    (hf : First (predict p q) 3889 (-1)) :
    Read (innerQ 1 1 (A (stem 0)^2) (B (stem 0))) 22846 1 ∧
    Read (terminal 0 1) 101578 (-1) :=
  Aux18.unprefixed (hf.congr (reconstruct 0 hp hq) (by decide))

theorem withPrefix (hp : Van (A (short 1)-p) 974) (hq : Van (B (short 1)-q) 1460)
    (hf : First (predict p q) 3807 (-1)) (hr : Read (predict p q) 3889 (-1)) :
    Read (innerQ 1 1 (A (stem 1)^2) (B (stem 1))) 22600 1 ∧
    Read (terminal 1 1) 101332 (-1) := by
  have h := reconstruct 1 hp hq
  exact Aux18.prefixed (hf.congr h (by decide)) (hr.congr ⟨0,by simpa using h⟩)

end WittCarryAtlas.Binomial.Delay19
