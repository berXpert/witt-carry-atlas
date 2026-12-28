# K5 freeze

Integrated base 9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8.
D5 6a6eb0a is a reference for test cases only. No orbit extension.

1. Start with K4's three seeds and suffix. Move the cut to nine
   units. Given x and the full sparse ratio there, test whether
   the remaining K2 signed state needs just one extra trit.
   Compare exact recognition and promised eligibility by future
   conflicts. No access to the past digits at decoding time.
2. Add every 13, 15 and 17-unit tie with 0 through 4 initial zeros.
   Use H below 15M+460 for silent words (only need positive offsets
   0..459, censor absence), check D5 offsets and both D5 last pairs.
   Negative hits follow from R. Try to reuse K2's later state for
   these extra stops. Measure required additional colors per ratio
   for recognition and promise. Test linear readings of the nine-unit
   responses in word coordinates below degrees 3*81+460 and
   5*81+460 respectively, reducing precision where possible. Seek
   a sharp common surplus by testing indistinguishable inputs.
   Conflicting answers refute a state. Keep the sample and the
   all-length eligible theorem separate.
3. For negative probes on width m fix a nonadaptive set of suffixes
   and read only the final response per suffix. Predict sharp counts
   ceil(3^m/2) signed and 3^m unsigned for m>=3 via simultaneous
   steering of two prefixes with distinct constants. Test the joint
   action by reverse search through width 4. Compare maximum shortest
   length with the K4 results. Include controls for unknown x.

## Refinement after the nine-unit comparison

The first pass gives nine joint futures over one signed ratio,
refuting the one-trit guess. Inclusive surplus 11 appears sharp.
At that cut, find an exact minimum fixed coordinate subset by
hitting all conflicting supports. Test whether a linear compression
of the subset improves it. Predict at least three linear trits
are necessary. Separate this from arbitrary encodings, which
can index nine labels by two trits. Count smaller ratio widths.
