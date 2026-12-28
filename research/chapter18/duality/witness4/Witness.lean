import Std

namespace Witness
set_option maxRecDepth 10000
set_option maxHeartbeats 4000000

abbrev Jet := List (Nat × Nat)
-- BEGIN INPUTS
def e5 : Jet := [(42, 2), (45, 1), (46, 2), (49, 2), (50, 1), (51, 2), (53, 2)]
def h5 : Jet := [(126, 1), (132, 1), (135, 2), (136, 2), (139, 2), (140, 2), (141, 2), (142, 2), (143, 1)]
def u5 : Jet := [(42, 1), (46, 2), (47, 1), (48, 2), (49, 1), (51, 2), (53, 1)]
def v5 : Jet := [(132, 1), (135, 1), (136, 2), (137, 1), (138, 1), (139, 1), (141, 2), (142, 2), (143, 2)]
def e7 : Jet := [(126, 2), (138, 2), (142, 1), (143, 2), (145, 1), (146, 2), (151, 2), (153, 1), (155, 1), (157, 2), (158, 1), (160, 2), (161, 1)]
def h7 : Jet := [(396, 1), (405, 1), (408, 1), (412, 2), (413, 1), (414, 1), (415, 2), (416, 1), (421, 1), (423, 1), (425, 2), (427, 1), (428, 2), (430, 1)]
def u7 : Jet := [(135, 1), (141, 1), (142, 1), (143, 1), (144, 2), (147, 1), (148, 2), (149, 2), (150, 1), (151, 2), (152, 1), (153, 2), (154, 1), (155, 1), (156, 2), (157, 2), (158, 2), (159, 1), (160, 1), (161, 2)]
def v7 : Jet := [(378, 1), (405, 1), (411, 2), (412, 2), (413, 2), (414, 1), (417, 2), (418, 1), (419, 1), (420, 2), (421, 1), (422, 2), (423, 1), (424, 2), (425, 2), (427, 1), (428, 1), (430, 2)]
-- END INPUTS

-- Compute the low 20 coefficients by integer polynomial evaluation.
-- Each base-B digit is one coefficient before reduction modulo three.
def B : Nat := 2^64

def evalUnit (u : List Nat) (step : Nat) : Nat :=
  u.foldr (fun c acc => c + B^step * acc) 0

-- In F₃, U(t)^27 = U(t^27) = U(0) modulo t^20.
def unitPow (u : List Nat) (i : Nat) : Nat :=
  (evalUnit u 1)^(i%3) * (evalUnit u 3)^(i/3%3) *
  (evalUnit u 9)^(i/9%3) * (u.headD 0)^(i/27)

def proj (m : Nat) (p : Jet) : Jet := p.filter fun (i,_) => i%m != 0

-- Pack degrees [lo,lo+20), substituting f=tU. The inputs below
-- are supported on this interval after projection.
def pack (lo : Nat) (u : List Nat) (p : Jet) : Nat :=
  (p.map fun (i,c) => c * B^(i-lo) * unitPow u i).sum

def terms (lo len m x : Nat) : Jet :=
  (List.range len).filterMap fun d =>
    let a := x / B^d % B % 3
    if a == 0 || (lo+d)%m == 0 then none else some (lo+d,a)

def defect (lo len m : Nat) (u : List Nat) (p q : Jet) : Jet :=
  terms lo len m (pack lo u (proj m p) + 2 * pack lo [1] (proj m q))

def residual (lo len k c : Nat) (e h : Jet) : Jet :=
  terms lo len 3 (pack lo [1] (proj 3 h) +
    c * pack (lo-k) [1] (proj 3 e))

def f : List Nat := [1,2,0,1,0,0,2,1]
def f' : List Nat := [1,2,0,1,0,2,2,1]
def g : List Nat := [1,2,0,1,2,0,1,2]
def neg : List Nat := [2,0,0,2,1,0,0,1,0,2,0,0,0,0,0,2,0,0,2,2]

def fits (lo len : Nat) (p : Jet) : Bool :=
  p.length ≤ 20 && p.all fun (i,c) =>
    lo ≤ i && i < lo+len && i < 432 && 0 < c && c ≤ 2

-- Every retained input lies inside its declared packing interval.
theorem bounds :
    ([f,f',g,neg,[1]].all fun u =>
      u.sum ≤ 40 && 0 < u.headD 0 && u.headD 0 ≤ 2) = true ∧
    3 * 20 * 2 * 40^6 * 2^15 < B ∧
    ([h5,v5].all (fits 126 18)) = true ∧
    ([h5,v5].all fun p => fits 136 8 (proj 3 p)) = true ∧
    ([e5,u5].all fun p => fits 46 8 (proj 3 p)) = true ∧
    ([h7,v7].all fun p => fits 412 20 (proj 3 p)) = true ∧
    ([e7,u7].all fun p => fits 142 20 (proj 3 p)) = true := by decide +kernel

theorem fiveHeads :
    [h5.head?,v5.head?] = [some (126,1),some (132,1)] ∧
    [3,9,27].map (fun m => ((proj m h5).head?,(proj m v5).head?)) =
      [(some (136,2),some (136,2)),(some (132,1),some (132,1)),
       (some (126,1),some (132,1))] := by decide +kernel

theorem fiveOrbit :
    defect 126 18 3 f h5 v5 = [] ∧
    defect 126 18 9 f h5 v5 = [(141,2)] ∧
    defect 126 18 9 f' h5 v5 = [] ∧
    (defect 126 18 27 f' h5 v5).head? = some (126,1) := by decide +kernel

theorem fiveJoint :
    defect 46 8 3 f' e5 u5 = [(50,2),(52,2)] ∧
    defect 46 8 3 g e5 u5 = [] ∧
    defect 126 18 3 g h5 v5 = [(140,1),(142,1)] ∧
    residual 136 8 90 2 e5 h5 = [(140,1),(142,2),(143,2)] ∧
    residual 136 8 90 2 u5 v5 = [(142,2),(143,1)] := by decide +kernel

theorem sevenOrbit :
    neg.head? = some 2 ∧
    defect 142 20 3 neg e7 u7 = [] ∧
    defect 412 20 3 neg h7 v7 = [] := by decide +kernel

theorem sevenDifference :
    [h7.head?,v7.head?] = [some (396,1),some (378,1)] ∧
    residual 412 20 270 1 e7 h7 = [(431,1)] ∧
    residual 412 20 270 1 u7 v7 = [(431,2)] := by decide +kernel

#print axioms bounds
#print axioms fiveHeads
#print axioms fiveOrbit
#print axioms fiveJoint
#print axioms sevenOrbit
#print axioms sevenDifference
end Witness
