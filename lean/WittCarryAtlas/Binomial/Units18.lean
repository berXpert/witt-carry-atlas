import WittCarryAtlas.Binomial.Transfer18

/-! # Two earlier units and the fifth term of the tie obstruction -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Units18
open Transfer18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x n A B g e u v r f b : 𝒫} {c a : 𝔽} {D i j : ℕ}

def Low (f : 𝒫) (i : ℕ) := X^i ∣ f
private theorem Low.cut (h : Low f i) (hij : j ≤ i) : Low f j :=
  (pow_dvd_pow _ hij).trans h
private theorem Low.mul (h : Low f i) (k : Low b j) : Low (f*b) (i+j) := by
  rw [Low, pow_add]
  exact mul_dvd_mul h k
private theorem Low.pow (h : Low f i) (m : ℕ) : Low (f^m) (i*m) := by
  rw [Low, pow_mul]
  exact pow_dvd_pow_of_dvd h m
private theorem Low.left (h : Low f i) (b : 𝒫) : Low (b*f) i := dvd_mul_of_dvd_right h _
private theorem Low.add (h : Low f i) (k : Low b i) : Low (f+b) i := dvd_add h k
private theorem Low.sub (h : Low f i) (k : Low b i) : Low (f-b) i := dvd_sub h k
private theorem Low.asEq (h : Low f i) (he : b = f) : Low b i := he.symm ▸ h
private theorem cube (f : 𝒫) : expand 𝔽 3 f = f^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map, frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _
private theorem twice (f : 𝒫) : 2*f = -f := by
  have h : (2:𝒫) = -1 := by
    simpa using congrArg (C : 𝔽 →+* 𝒫) (show (2:𝔽) = -1 by decide)
  rw [h, neg_one_mul]

def corr (x n : 𝒫) (c a : 𝔽) := C (c-a)*x^4 + C a*n*x^2

def five (x n : 𝒫) (c a : 𝔽) :=
  n^9 + C (c-a+1)*x^21 + C (a+1)*n^3*x^15 - C (c-a)*x^22 - C a*n*x^20

/-- A,B are the two responses at T=Rca. In normalized signs A(Rc)=x²+n.
The first window incorporates A=B(Rc)-a A(Rc)² exactly. -/
structure Steps (x n A B : 𝒫) (c a : 𝔽) (D : ℕ) : Prop where
  xlow : Low x (2*D)
  nlow : Low n ((14*D+2)/3)
  first : Low (A+C a*(x^2+n)^2-(x^3+C c*x^4)) (9*D)
  second : Low (B-((x^2+n)^3+C a*(x^2+n)^4)) (18*D)

private theorem square (hx : Low x (2*D)) (hr : Low r (8*D))
    (hw : Low (g-(x^3+r)) (9*D)) :
    Low g (6*D) ∧ Low (g^2-(x^6-x^3*r)) (15*D) := by
  have hy : Low (x^3+r) (6*D) := ((hx.pow 3).cut (by omega)).add (hr.cut (by omega))
  have hg : Low g (6*D) := ((hw.cut (by omega)).add hy).asEq (by ring)
  refine ⟨hg, ?_⟩
  apply (((hw.mul (hg.add hy)).cut (by omega : 15*D ≤ 9*D+6*D)).add
    ((hr.pow 2).cut (by omega))).asEq
  rw [show (g-(x^3+r))*(g+(x^3+r))+r^2 = g^2-x^6-2*(x^3*r) by ring, twice]
  ring

/-- Recover both tie windows from the two unit-step approximations. -/
theorem Steps.tie (hw : Steps x n A B c a D) :
    let r := corr x n c a
    Low r (8*D) ∧ Low (A+B-(x^3+r)) (9*D) ∧ Low (B-A^2-(n^3+x^3*r)) (15*D) := by
  have hx := hw.xlow
  have hn := hw.nlow
  let r := corr x n c a
  have hr : Low r (8*D) :=
    (((hx.pow 4).left (C (c-a))).cut (by omega)).add
      ((((hn.left (C a)).mul (hx.pow 2))).cut (by omega))
  have ha : Low (A-(x^3+r)) (9*D) := by
    apply (hw.first.sub (((hn.pow 2).left (C a)).cut (by omega))).asEq
    rw [show (x^2+n)^2 = x^4+2*(n*x^2)+n^2 by ring, twice]
    unfold r corr
    rw [map_sub]
    ring
  have hy : Low (x^2+n) (4*D) := ((hx.pow 2).cut (by omega)).add (hn.cut (by omega))
  have hb : Low (B-(x^6+n^3)) (15*D) := by
    apply ((hw.second.cut (by omega : 15*D ≤ 18*D)).add
      (((hy.pow 4).left (C a)).cut (by omega))).asEq
    rw [← cube (x^2+n), map_add, cube, cube]
    ring
  have hl : Low B (12*D) :=
    ((hb.cut (by omega)).add (((hx.pow 6).cut (by omega)).add
      ((hn.pow 3).cut (by omega)))).asEq (by ring)
  exact ⟨hr, (ha.add (hl.cut (by omega))).asEq (by ring),
    (hb.sub (square hx hr ha).2).asEq (by ring)⟩

private theorem combine (hx : Low x (2*D)) (hn : Low n ((14*D+2)/3))
    (hr : Low r (8*D)) (hw : Low (g-(x^3+r)) (9*D))
    (he : Low (e-(n^3+x^3*r)) (15*D)) :
    Low (H g e - ((n^3+x^3*r)^3 + x^21 + x^15*n^3 - x^18*r)) (45*D) := by
  obtain ⟨hg,hs⟩ := square hx hr hw
  have hc : Low (g^3-x^9) (24*D) := by
    have h : Low (g-x^3) (8*D) := ((hw.cut (by omega)).add hr).asEq (by ring)
    apply ((h.pow 3).cut (by omega)).asEq
    rw [← cube (g-x^3), map_sub, cube, cube]
    ring
  have hf : Low (g^5-(x^15-x^12*r)) (33*D) := by
    apply (((hc.mul (hg.pow 2)).cut (by omega : 33*D ≤ 24*D+6*D*2)).add
      (((hx.pow 9).mul hs).cut (by omega))).asEq
    ring
  have ht : Low (e+g^2-(n^3+x^6)) (15*D) := (he.add hs).asEq (by ring)
  have h3 : Low (e^3-(n^3+x^3*r)^3) (45*D) := by
    apply ((he.pow 3).cut (by omega)).asEq
    rw [← cube (e-_), map_sub, cube, cube]
  have hl : Low (n^3+x^6) (12*D) := ((hn.pow 3).cut (by omega)).add ((hx.pow 6).cut (by omega))
  have hb : Low (x^12*r*n^3) (45*D) :=
    ((((hx.pow 12).mul hr).mul (hn.pow 3)).cut (by omega))
  apply (((h3.add (((hg.pow 5).mul ht).cut (by omega))).add
    ((hf.mul hl).cut (by omega))).sub hb).asEq
  unfold H
  ring

/-- The fifth term is retained through the entire transfer interval. -/
theorem Steps.expansion (hw : Steps x n A B c a D) :
    Low (H (A+B) (B-A^2) - five x n c a) (45*D) := by
  obtain ⟨hr,hg,he⟩ := hw.tie
  apply (combine hw.xlow hw.nlow hr hg he).asEq
  have hC (b : 𝔽) : (C b : 𝒫)^3 = C b := by
    rw [← map_pow, (show ∀ i : 𝔽, i^3=i by decide) b]
  have ha (p q : 𝒫) : (p+q)^3 = p^3+q^3 := by
    rw [← cube (p+q), map_add, cube, cube]
  unfold corr five
  rw [ha, mul_pow, ha, mul_pow, mul_pow, mul_pow, hC, hC, map_add, map_add, map_one]
  ring

theorem Steps.read (hw : Steps x n A B c a D) (hi : i < 45*D) :
    (H (A+B) (B-A^2)).coeff i = (five x n c a).coeff i := by
  have he := X_pow_dvd_iff.mp hw.expansion i hi
  rwa [coeff_sub, sub_eq_zero] at he

/-- Recover the depth and leading sign of the tie from the earlier response. -/
theorem Steps.leading (hw : Steps x n A B c a D) (hD : 0 < D)
    (hx : HasOrder x (2*D)) :
    HasOrder (A+B) (6*D) ∧ (A+B).coeff (6*D) = x.coeff (2*D) := by
  obtain ⟨hr,hg,_⟩ := hw.tie
  have he : Low (A+B-x^3) (8*D) :=
    ((hg.cut (by omega)).add hr).asEq (by ring)
  have hc (j : ℕ) (hj : j ≤ 6*D) : (A+B).coeff j = (x^3).coeff j := by
    have hh := X_pow_dvd_iff.mp he j (by omega)
    rwa [coeff_sub, sub_eq_zero] at hh
  have hp : HasOrder (x^3) (6*D) := by
    rw [pow_succ, show 6*D = 2*(2*D)+2*D by omega]
    exact hx.sq.mul hx
  refine ⟨hasOrder_iff.mpr ⟨fun i hi => (hc i hi.le).trans ((hasOrder_iff.mp hp).1 i hi),
    by rw [hc _ le_rfl]; exact hp.coeff_ne_zero⟩, ?_⟩
  rw [hc _ le_rfl, ← cube, show 6*D = 3*(2*D) by omega,
    coeff_expand_mul' (by decide : 0 < 3)]

/-- The exact order may be read in the preceding two-unit data. -/
theorem Steps.exact_iff (hw : Steps x n A B c a D)
    (ht : Windows (A+B) (B-A^2) u v D) (hi : i < 27*D) :
    HasOrder (u^26-v^24) i ↔ HasOrder (five x n c a) (18*D+i) := by
  rw [ht.exact_iff hi, hasOrder_iff, hasOrder_iff, hw.read (by omega : 18*D+i < 45*D)]
  apply and_congr_left
  intro _
  exact forall_congr' fun j => forall_congr' fun hj => by rw [hw.read (by omega : j < 45*D)]

/-- In addition to the order, recover the coefficient with the transfer sign. -/
theorem Steps.coefficient (hw : Steps x n A B c a D)
    (ht : Windows (A+B) (B-A^2) u v D) (hi : i < 27*D)
    (hx : HasOrder x (2*D)) (ho : HasOrder (u^26-v^24) i) :
    (five x n c a).coeff (18*D+i) = -(x.coeff (2*D) * (u^26-v^24).coeff i) := by
  rw [← (hw.leading (by omega) hx).2, ← hw.read (by omega : 18*D+i < 45*D)]
  exact ht.coefficient hi ho

/-- The strict ratio test needs every coefficient through the indicated floor. -/
theorem Steps.scaled_iff (hw : Steps x n A B c a D)
    (ht : Windows (A+B) (B-A^2) u v D) (hD : 0 < D)
    {J d : ℕ} (hj : HasOrder (u^26-v^24) J) (hd : d = 1134*D) :
    5103*J > 121*d ↔ ∀ i ≤ 18*D+242*D/9, (five x n c a).coeff i = 0 := by
  rw [ht.scaled_iff hD hj hd]
  exact forall_congr' fun i => forall_congr' fun hi => by rw [hw.read (by omega : i < 45*D)]

end WittCarryAtlas.Binomial.Units18
