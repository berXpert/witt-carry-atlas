import Lift

namespace Chapter14.Matrix
open Projection

def U (x : Vec (Fin 6)) : Vec (Fin 6)
  | 0 => 0 + x 1 + x 4 - x 5
  | 1 => 0 - x 0 + x 2 - x 4 - x 5
  | 2 => 0 - x 1 - x 3
  | 3 => 0 - (0 - x 2 + x 4 - x 5)
  | 4 => 0 - x 0 + x 1 + x 3 - x 5
  | 5 => 0 - (0 - x 0 - x 1 + x 3 - x 4)

def T (x : Vec (Fin 6)) : Vec (Fin 6)
  | 0 => 0 + x 1 + x 2 - x 3 + x 4
  | 1 => 0 - x 0 + x 4 + x 5
  | 2 => 0 - x 0 + x 3 - x 4 - x 5
  | 3 => 0 + x 0 - x 2 - x 4 - x 5
  | 4 => 0 - x 0 - x 1 + x 2 + x 3 - x 5
  | 5 => 0 - x 1 + x 2 + x 3 + x 4

def C17306 (x : Vec (Fin 4)) : Vec (Fin 6)
  | 0 => 0 + x 1 - x 3
  | 1 => 0 + x 0 - x 1 + x 2 - x 3
  | 2 => 0 - x 0 - x 2 + x 3
  | 3 => 0 - (0 + x 0 + x 1 + x 3)
  | 4 => 0 + x 2
  | 5 => 0 - (0 + x 0 + x 1 + x 2)

def D17306 (x : Vec (Fin 6)) : Vec (Fin 4)
  | 0 => 0 - x 1 + x 2 + x 3 + x 5
  | 1 => 0 - (0 + x 0 - x 1 - x 3 - x 5)
  | 2 => 0 - x 1 + x 2 - x 4 + x 5
  | 3 => 0 + x 0 + x 1 - x 2 + x 3

def W17306 (x : Vec (Fin 4)) : Vec (Fin 4)
  | 0 => 0 + x 3
  | 1 => 0 - (0 + x 2 + x 3)
  | 2 => 0 + x 1 + x 3
  | 3 => 0 - x 0 + x 1 - x 2

def C12334 (x : Vec (Fin 4)) : Vec (Fin 6)
  | 0 => 0 + x 1 + x 2 + x 3
  | 1 => 0 + x 0 + x 1 + x 3
  | 2 => 0 - x 1 + x 2 + x 3
  | 3 => 0 - (0 - x 0 + x 1 + x 3)
  | 4 => 0 + x 0 + x 1 + x 2 + x 3
  | 5 => 0 - (0 + x 0 - x 2)

def D12334 (x : Vec (Fin 6)) : Vec (Fin 4)
  | 0 => 0 - (0 + x 1 + x 3 + x 4 - x 5)
  | 1 => 0 - (0 + x 0 + x 1 - x 2 - x 3 + x 4)
  | 2 => 0 - (0 + x 0 + x 2 + x 4 + x 5)
  | 3 => 0 - (0 + x 0 + x 1 + x 2 - x 3 + x 4)

def W12334 (x : Vec (Fin 4)) : Vec (Fin 4)
  | 0 => 0 - (0 - x 1 + x 2 + x 3)
  | 1 => 0 - (0 + x 0 + x 3)
  | 2 => 0 - (0 - x 0 - x 3)
  | 3 => 0 - (0 - x 0 - x 1 + x 2)

end Chapter14.Matrix
