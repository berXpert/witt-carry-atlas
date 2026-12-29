# RR7 forecast and budget

Base `e02749d102b709394038424bce61d38ccfeb5df5`. Before extending
the RR6 collision, predict that A with both signs separates depth
by offset 729 but that A alone loses a sign. Expect three adaptive
and four fixed linear readings without signs at the RR6 joint cut.

Start with all 56 silent histories and A through offset 729. Allow
extension through offset 2187 (absolute 8748), holding B through
offset 26 for the joint comparison. Use sparse triangular substitution
or explicit certificates, with at most one million live states per
comparison. Stop and report a finite bound if lifting exceeds that
budget. Allow exact formal arguments beyond the numerical window.
For the linear problem use small witness subsets and linear algebra
instead of enumerating every ambient matrix.
