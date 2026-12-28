# Y boundary continuation

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41`. Replay all
640 prior controls, compare direct ghosts and the 403 reduced
starts. Expect no new first hit before lattice index 1215.
Use the row-11 guarantee through 652 for the shifted terms
through index 1229. At 1215 add the slot-two by slot-three
square cross terms, slot-one by slot-two in the adjusted
second input and the propagated first error at stage two.
Predict at least one remaining silence. Do not infer sharpness
from the local tests.
