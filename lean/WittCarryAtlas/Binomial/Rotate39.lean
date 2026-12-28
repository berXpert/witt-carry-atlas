import WittCarryAtlas.Binomial.Swap38

/-! # Rotating complementary products in a truncated algebra -/
noncomputable section
namespace WittCarryAtlas.Binomial.Rotate39
open Offset37 Swap38
variable {S₀ R : Type} [CommRing S₀] [Ring R] [Algebra S₀ R]
variable {x : S₀} {n d t u q : ℕ} {A B A' B' D F W Z : R}

def Small (x : S₀) (d : ℕ) (A : R) : Prop := ∃ G : R, A = x^d • G
def Near (x : S₀) (d : ℕ) (A : R) : Prop := Small x d (A-1)

theorem small_of_at (h : At x d D A) : Small x d A := by
  obtain ⟨G,hG⟩ := h
  exact ⟨_,hG⟩

theorem Small.cut (h : Small x d A) (ht : t ≤ d) : Small x t A := by
  obtain ⟨G,rfl⟩ := h
  exact ⟨x^(d-t) • G, by rw [smul_smul,← pow_add,Nat.add_sub_of_le ht]⟩

theorem Small.right (h : Small x d A) (B : R) : Small x d (A*B) := by
  obtain ⟨G,rfl⟩ := h
  exact ⟨G*B,smul_mul_assoc _ _ _⟩

theorem Small.left (h : Small x d B) (A : R) : Small x d (A*B) := by
  obtain ⟨G,rfl⟩ := h
  exact ⟨A*G,mul_smul_comm _ _ _⟩

theorem Small.add (h : Small x d A) (g : Small x d B) : Small x d (A+B) := by
  obtain ⟨G,rfl⟩ := h
  obtain ⟨H,rfl⟩ := g
  exact ⟨G+H,(smul_add _ _ _).symm⟩

theorem Small.kill (h : Small x d A) (g : Small x t B) (hx : x^(n+1)=0)
    (hn : n < d+t) : A*B=0 := by
  obtain ⟨G,rfl⟩ := h
  obtain ⟨H,rfl⟩ := g
  rw [smul_mul_smul_comm,← pow_add,pow_eq_zero_of_le hn hx,zero_smul]

theorem Near.cut (h : Near x d A) (ht : t ≤ d) : Near x t A :=
  Small.cut h ht

theorem Near.mul (h : Near x d A) (g : Near x d B) : Near x d (A*B) := by
  have he := (Small.right h B).add g
  rwa [sub_mul,one_mul,sub_add_sub_cancel] at he

theorem Near.leading (h : Near x d A) (hd : 0 < d) : At x 0 1 A := by
  obtain ⟨G,hG⟩ := h.cut hd
  exact ⟨G, by rw [pow_one] at hG; rw [pow_zero,one_smul,← hG,add_sub_cancel]⟩

variable [CharP R 3]

theorem Near.frob (h : Near x d A) (j : ℕ) : Near x (d*3^j) (A^(3^j)) := by
  obtain ⟨G,hG⟩ := h
  have hA : A = 1+x^d • G := by rw [← hG]; abel
  refine ⟨G^(3^j),?_⟩
  rw [hA,(Commute.one_left _).add_pow_prime_pow_eq (by decide : Nat.Prime 3),
    CharP.cast_eq_zero R 3,zero_mul,zero_mul,zero_mul,add_zero,one_pow,
    add_sub_cancel_left,smul_pow,← pow_mul]

theorem positive_inverse (hx : x^(n+1)=0) (h : Near x d A) (j : ℕ) (hj : n < d*3^j) :
    A^(3^j-1)*A = 1 ∧ A*A^(3^j-1) = 1 := by
  obtain ⟨G,hG⟩ := h.frob j
  rw [pow_eq_zero_of_le hj hx,zero_smul,sub_eq_zero] at hG
  have hp : 0 < 3^j := by positivity
  rw [← pow_succ,← pow_succ',Nat.sub_add_cancel hp,hG]
  exact ⟨rfl,rfl⟩

private theorem inv_aux (hx : x^(n+1)=0) (h : Near x d A) (hd : 0 < d) :
    ∃ I : R, I*A=1 ∧ Near x d I := by
  obtain ⟨hI,_⟩ := positive_inverse hx (h.cut hd) n
    (by change n < 1*3^n; rw [one_mul]; exact Nat.lt_pow_self (by decide : 1 < 3))
  refine ⟨_,hI,?_⟩
  generalize 3^n-1 = k
  induction k with
  | zero => exact ⟨0,by simp⟩
  | succ k ih => rw [pow_succ]; exact ih.mul h

structure Pair (x : S₀) (u : ℕ) (A B : R) : Prop where
  a : Near x u A
  b : Near x u B
  ab : Near x (3*u) (A*B)

theorem Pair.reverse (h : Pair x u A B) (hx : x^(n+1)=0) (hu : 0 < u) :
    Near x (3*u) (B*A) := by
  obtain ⟨I,hI,_⟩ := inv_aux hx h.a hu
  have e := (Small.left h.ab I).right A
  rw [show I*(A*B-1)*A = B*A-1 by rw [mul_sub,← mul_assoc,hI,one_mul,mul_one,
    sub_mul,hI]] at e
  exact e

theorem complement (hx : x^(n+1)=0) (hu : 0 < u)
    (g : Pair x u A B) (g' : Pair x u A' B') (hp : A'*B'=A*B)
    (ha : At x q F (A'-A)) : At x q (-F) (B'-B) := by
  obtain ⟨I,hI,hi⟩ := inv_aux hx g.a hu
  have e := ((hi.leading hu).mul ha).mul (g'.b.leading hu)
  rw [Nat.zero_add,Nat.add_zero,one_mul,mul_one] at e
  obtain ⟨G,hG⟩ := e
  refine ⟨-G,?_⟩
  rw [smul_neg,← neg_add,smul_neg,← hG,mul_sub,sub_mul,mul_assoc I A',hp,
    ← mul_assoc,hI,one_mul,one_mul,neg_sub]

theorem reverse_equal (hx : x^(n+1)=0) (hu : 0 < u) (hn : n < q+3*u)
    (g : Pair x u A B) (g' : Pair x u A' B') (hp : A'*B'=A*B)
    (ha : At x q F (A'-A)) : B'*A'=B*A := by
  obtain ⟨I,hI,_⟩ := inv_aux hx g'.a hu
  have hz : A'*(B'*A'-B*A) = 0 := by
    calc
      _ = (A*B-1)*(A'-A) - (A'-A)*(B*A-1) := by
        rw [mul_sub,← mul_assoc A' B',hp]
        noncomm_ring
      _ = 0 := by
        rw [Small.kill g.ab (small_of_at ha) hx (by omega),
          (small_of_at ha).kill (g.reverse hx hu) hx hn,sub_zero]
  rw [← sub_eq_zero,← one_mul (B'*A'-B*A),← hI,mul_assoc,hz,mul_zero]

omit [CharP R 3] in
private theorem same (hx : x^(n+1)=0) (hn : n < q+d)
    (ha : At x q F (A'-A)) (hb : At x q (-F) (B'-B)) (hz : Small x d Z) :
    A'*Z*B'=A*Z*B := by
  rw [← sub_eq_zero,show A'*Z*B'-A*Z*B = (A'-A)*Z*B'+A*(Z*(B'-B)) by noncomm_ring,
    (small_of_at ha).kill hz hx hn,hz.kill (small_of_at hb) hx (by omega),
    zero_mul,mul_zero,add_zero]

omit [CharP R 3] in
theorem expansion (A B W : R) :
    (A*W*B)*(A*W^2*B) = A*B + A*(W^3-1)*B + A*(W*(B*A-1)*W^2)*B := by
  noncomm_ring

theorem Pair.insert (g : Pair x u A B) (hx : x^(n+1)=0) (ht : 0 < t)
    (htu : t < u) (hw : Lift x t D W) : Pair x t (A*W*B) (A*W^2*B) := by
  have hw' : Near x t W := small_of_at (of_lift hw)
  have ha := g.a.cut htu.le
  have hb := g.b.cut htu.le
  refine ⟨(ha.mul hw').mul hb,(ha.mul (by rw [sq]; exact hw'.mul hw')).mul hb,?_⟩
  have hc : Near x (3*t) (W^3) := by simpa [Nat.mul_comm] using hw'.frob 1
  have hr := (g.reverse hx (by omega)).cut (show 3*t ≤ 3*u by omega)
  have h := ((Small.cut g.ab (show 3*t ≤ 3*u by omega)).add
    ((Small.left hc A).right B)).add ((((Small.left hr W).right (W^2)).left A).right B)
  unfold Near
  rw [expansion]
  convert h using 1
  abel

theorem insertion (hx : x^(n+1)=0) (ht : 0 < t) (htu : t < u) (hn : n < q+3*t)
    (g : Pair x u A B) (g' : Pair x u A' B') (hp : A'*B'=A*B)
    (ha : At x q F (A'-A)) (hw : Lift x t D W) :
    Pair x t (A*W*B) (A*W^2*B) ∧ Pair x t (A'*W*B') (A'*W^2*B') ∧
      (A'*W*B')*(A'*W^2*B')=(A*W*B)*(A*W^2*B) ∧
      At x (q+t) (F*D-D*F) (A'*W*B'-A*W*B) := by
  have hu : 0 < u := by omega
  have hb := complement hx hu g g' hp ha
  refine ⟨g.insert hx ht htu hw,g'.insert hx ht htu hw,?_,?_⟩
  · have hw' : Near x t W := small_of_at (of_lift hw)
    have hc : Near x (3*t) (W^3) := by simpa [Nat.mul_comm] using hw'.frob 1
    have hr := (g.reverse hx hu).cut (show 3*t ≤ 3*u by omega)
    rw [expansion,expansion,hp,reverse_equal hx hu (by omega) g g' hp ha,
      same hx hn ha hb hc,same hx hn ha hb ((Small.left hr W).right (W^2))]
  · have h := (ha.mul (of_lift hw)).mul (g'.b.leading hu)
    have k := ((g.a.leading hu).mul (of_lift hw)).mul hb
    rw [Nat.add_zero,mul_one] at h
    rw [Nat.zero_add,Nat.add_comm t q,one_mul,mul_neg] at k
    have eq : A'*W*B'-A*W*B = (A'-A)*(W-1)*B'+A*(W-1)*(B'-B) := by
      calc
        _ = (A'-A)*(W-1)*B'+A*(W-1)*(B'-B) + (A'*B'-A*B) := by noncomm_ring
        _ = _ := by rw [hp,sub_self,add_zero]
    rw [eq,sub_eq_add_neg (F*D)]
    exact h.add k

omit [CharP R 3] in
private theorem wrap (h : Near x d A) (hv : Near x d (B*W)) :
    Near x d (B*A*W) := by
  have e := ((Small.left h B).right W).add hv
  rw [show B*(A-1)*W+(B*W-1)=B*A*W-1 by noncomm_ring] at e
  exact e

theorem rotate (hu : Lift x u D A) (hv : Near x (3*u) (W^n)) (h : ℕ) (hh : h ≤ n) :
    Pair x u (W^h*A*W^(n-h)) (W^h*A^2*W^(n-h)) := by
  have e : Near x (3*u) (W^h*W^(n-h)) := by rw [← pow_add,Nat.add_sub_of_le hh]; exact hv
  have hA : Near x u A := small_of_at (of_lift hu)
  have hc : Near x (3*u) (A^3) := by simpa [Nat.mul_comm] using hA.frob 1
  refine ⟨wrap hA (e.cut (by omega)),wrap (by rw [sq]; exact hA.mul hA) (e.cut (by omega)),?_⟩
  have eq : W^(n-h)*W^h = W^n := by rw [← pow_add,Nat.sub_add_cancel hh]
  have hmid : Near x (3*u) (A*W^n*A^2) := wrap hv (by rw [← pow_succ']; exact hc)
  rw [show W^h*A*W^(n-h)*(W^h*A^2*W^(n-h)) = W^h*(A*W^n*A^2)*W^(n-h) by
    conv_rhs => rw [← eq]
    simp only [mul_assoc]]
  exact wrap hmid e

omit [CharP R 3] in
private theorem unit_pow (h : Near x 1 W) (i : ℕ) : Near x 1 (W^i) := by
  induction i with
  | zero => exact ⟨0,by simp⟩
  | succ i ih => rw [pow_succ]; exact ih.mul h

omit [CharP R 3] in
private theorem moving (W A : R) {h m s : ℕ} (hs : h+s ≤ m) :
    W^(h+s)*A*W^(m-(h+s)) - W^h*A*W^(m-h) =
    W^h*((W^s-1)*(A-1)-(A-1)*(W^s-1))*W^(m-(h+s)) := by
  rw [pow_add W h s,show m-h=s+(m-(h+s)) by omega,pow_add W s]
  noncomm_ring

omit [CharP R 3] in
private theorem combine (W A : R) {h m : ℕ} (hh : h ≤ m) :
    W^h*A*W^(m-h)*(W^h*A^2*W^(m-h)) = W^h*(A*W^m*A^2)*W^(m-h) := by
  have eq : W^(m-h)*W^h = W^m := by rw [← pow_add,Nat.sub_add_cancel hh]
  conv_rhs => rw [← eq]
  simp only [mul_assoc]

/-- Compare the two rotations in increasing order. The direction F
is supplied by the first changed digit through the lift of W^s. -/
theorem rotation_change (hx : x^(n+1)=0) {h m s b : ℕ}
    (hs : h+s ≤ m) (hn : n < b+3*u)
    (hu : Lift x u D A) (hw : Near x 1 W) (hv : Near x (3*u) (W^m))
    (hf : Lift x b F (W^s)) :
    At x (u+b) (F*D-D*F) (W^(h+s)*A*W^(m-(h+s))-W^h*A*W^(m-h)) ∧
    W^(h+s)*A*W^(m-(h+s))*(W^(h+s)*A^2*W^(m-(h+s))) =
      W^h*A*W^(m-h)*(W^h*A^2*W^(m-h)) := by
  constructor
  · have a := (of_lift hf).mul (of_lift hu)
    rw [Nat.add_comm b u] at a
    have h₀ := a.sub ((of_lift hu).mul (of_lift hf))
    have z := (((unit_pow hw h).leading (by decide)).mul h₀).mul
      ((unit_pow hw (m-(h+s))).leading (by decide))
    rw [Nat.zero_add,Nat.add_zero,one_mul,mul_one] at z
    rw [moving W A hs]
    exact z
  · have hA : Near x u A := small_of_at (of_lift hu)
    have hc : Near x (3*u) (A^3) := by simpa [Nat.mul_comm] using hA.frob 1
    have hz : Near x (3*u) (A*W^m*A^2) := wrap hv (by rw [← pow_succ']; exact hc)
    rw [combine W A hs,combine W A (by omega : h ≤ m),← sub_eq_zero,moving W _ hs,
      (small_of_at (of_lift hf)).kill hz hx hn,Small.kill hz
        (small_of_at (of_lift hf)) hx (by omega),sub_zero,mul_zero,zero_mul]

omit [CharP R 3] in
private theorem leading_power (hw : At x 1 D W) (j : ℕ) : At x j (D^j) (W^j) := by
  induction j with
  | zero => exact ⟨0,by simp⟩
  | succ j ih =>
    rw [pow_succ,pow_succ]
    exact ih.mul hw

omit [CharP R 3] in
private theorem repeated (h : At x d D (W-1)) (hd : 0 < d) (j : ℕ) :
    At x d (j • D) (W^j-1) := by
  induction j with
  | zero => exact ⟨0,by simp⟩
  | succ j ih =>
    rw [pow_succ,succ_nsmul]
    exact product ih h hd

theorem digit_lift (hw : Lift x 1 D W) (j c : ℕ) :
    Lift x (3^j) (c • D^(3^j)) (W^(3^j*c)) := by
  have h := leading_power (of_lift hw) (3^j)
  have e : W^(3^j) = 1 + (W-1)^(3^j) := by
    calc
      _ = (1+(W-1))^(3^j) := by rw [add_sub_cancel]
      _ = _ := by
        rw [(Commute.one_left _).add_pow_prime_pow_eq (by decide : Nat.Prime 3),
          CharP.cast_eq_zero R 3,zero_mul,zero_mul,zero_mul,add_zero,one_pow]
  rw [← show W^(3^j)-1 = (W-1)^(3^j) by rw [e,add_sub_cancel_left]] at h
  obtain ⟨G,hG⟩ := repeated h (by positivity) c
  exact ⟨G,by rw [pow_mul,← hG,add_sub_cancel]⟩
end WittCarryAtlas.Binomial.Rotate39
