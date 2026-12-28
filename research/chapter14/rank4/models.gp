default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(s)=27*s^8-18*s^4+24*s^2-1;
B(s)=243*s^8-648*s^6+54*s^4-1;
control(i,p,tests)={
 my(s=49906377605058492126+6450256710034331065498374*i);
 my(a=4*s^2,b=(1-3*s^2)^2,t=a/b,u=2*s/(1-3*s^2),z=(1+3*s^2)/(1-3*s^2));
 my(D=1-18*t^2-27*t^4,c=3*t+9*t^3);
 my(P=[b^2*c,b^3*D*u],Q=[b^2*(c+D/z^2),2*b^3*D*u/z^3]);
 my(h=ellinit([-(b^4+18*a^2*b^2-27*a^4),4*a*b*(b^4+27*a^4)]));
 my(da=11*397*347*71,db=23*419,fa=factor(A(s)/da,30000),fb=factor(B(s)/db,30000));
 my(R=concat([11,23,397,347,71,419],concat(Vec(fa[,1]),Vec(fb[,1]))),L=A(s)*B(s));
 need(#Set(R)==10 && #R==10 && vecmin(apply(isprime,R)) && vecprod(R)==L,"squarefree");
 need(sum(k=1,#R,3^(valuation(R[k]^2-1,3)-1))==16,"weight");
 need(ellisoncurve(h,[P,Q])==[1,1] && h.disc==64*L^3,"model");
 need(elllocalred(h,2)[1]==5 && gcd(h.c4,L)==1,"local reduction");
 need((h.a4+1)%16==0 && h.a6%64==0 && P[1]%4==0 && Q[1]%2==1,"dyadic");
 my(f=x^3+h.a4*x+h.a6);
 need(isprime(p) && h.disc%p && !#polrootsmod(f,p),"irreducible cubic");
 need(poldisc(f)==4*L^3,"polynomial discriminant");
 for(k=1,2,
   my(l=tests[k][1],r=tests[k][2]);
   need(isprime(l) && h.disc%l && subst(f,x,r)%l==0,"root");
   need(kronecker(lift(Mod(P[1]-r,l)),l)==if(k==1,-1,1),"P");
   need(kronecker(lift(Mod(Q[1]-r,l)),l)==if(k==2,-1,1),"Q")
 );
 addprimes(R);
 my(dK);nfbasis([f,concat([2],R)],&dK);
 need(dK==L,"field discriminant");
 print("i, s, irreducibility prime, residue tests ",[i,s,p,tests]);
 print("digits |a4|, a6, Delta, N, disc(K), floor(Minkowski) ",apply(v->#digits(v),[abs(h.a4),h.a6,h.disc,32*L,dK,sqrtint(4*dK)\9]));
 [h,P,Q]
};
left=control(12334,5,[[17,9],[29,2]]);
right=control(17306,19,[[7,0],[5,4]]);
