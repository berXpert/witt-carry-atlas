import Placement

open Chapter15.Increments

-- Use the Cycle 2 comparison format of exact numerator and denominator.
def main : IO Unit := do
  for k in [2:101] do
    for h in [1:k] do
      let order : Rat := p h (k-h)
      IO.println s!"{k} {h} {order.num} {order.den}"
