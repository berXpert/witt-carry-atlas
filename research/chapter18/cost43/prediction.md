# Independent restart and scale audit

Base `1b3f59581c2189e2aa73400ba966b4a021628b6a`.
Move the direct ghost restart to 21 units on the same 64 cases,
then recompute the terminal functional forward. Expect unchanged
first hits 1595052 and 4782969, with only the stage-four first
error still due on the latter path. Check inherited derivative
bounds at 57 and the numerical margins at 59 separately.
