A = 27*x^8-18*x^4+24*x^2-1;
B = 243*x^8-648*x^6+54*x^4-1;
for(i=1,2,F=[A,B][i]; print([polisirreducible(F),subst(F,x,0),factor(abs(poldisc(F)))]))
print(factor(abs(polresultant(A,B))))
