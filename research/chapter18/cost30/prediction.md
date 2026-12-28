# Seventeenth endpoint forecast

Base e4728979bf40f90815ada9cd5251f99e771cf546.
I expect 485825293210 to be sharp. I predict the 2736 previous
residuals return at matching depth one and some new midpoint
tests cross the five-thirds cutoff.

## Third admissible term

Use the notation of the cycle 29 error table. After the second
slot 4n/9, the next positive input slot is 13n/27. Write v3,j3
for the first response and intermediate response there. In a square
the next sum after 7n/9 is n/3+13n/27=22n/27, before 8n/9.
Thus the first error at n/6 can next contribute at 17n/54,
and the second at n/2 can next contribute at 17n/18.
The cubic shift in the second error multiplies the slot by three.
The fourth power there is still linear at 4n/9. The two coefficients
at 17/9 of their original cutoffs are b(t*j3+za*u*v3)
and a*u*v3+bz*j. Here j is the second intermediate slot at 4n/9.

## Precision

Use the previous composed rule, cap the plus test at 177147 and
the minus test at 3^15 divided by 3^depth. To pass 5K/3 after a
tie at K, require any competing unknown first input term at
410 times a power of three to lie later than the index used.
In particular 410/243 is less than 17/9. Also the row-15 second
array needs input through 1188 at row 13 for the full third term,
exceeding the plain bound 1138 for the first input. Check
dependence or improve precision before using that term. A first
delayed sign ends the descent as in cycle 29. Use 64-bit absolute
degrees and precision products or Python integers.
