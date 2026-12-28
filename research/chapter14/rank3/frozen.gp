read("research/signed/retention/retention.gp");
forced=[11,23,397,347];divA=11*397*347;divB=23;
base=2696325219459348;step=7288400946376374;
need(step==6*(divA*divB)^2 && base%6==0,"parent progression");
need(vecmin(apply(isprime,forced)) && A(base)%divA==0 && B(base)%divB==0,"parent primes");
U0=Mod(obmat(forced,base),3);
need(matdet(U0)!=0,"parent block");
print("Parent U ",lift(U0));
support(s,fa,fb)={
 my(R=concat(Vec(fa[,1]),Vec(fb[,1])),P=concat(forced,R));
 need(factorback(fa)*divA==A(s) && factorback(fb)*divB==B(s),"products");
 need(#Set(P)==#P && vecmin(apply(isprime,R)),"distinct primes");
 need(vecprod(Vec(fa[,2]))*vecprod(Vec(fb[,2]))%3!=0,"residual exponents");
 P
};
cross(j)={
 my(s=base+step*j,fa=factor(A(s)/divA,30000),fb=factor(B(s)/divB,30000));
 my(P=support(s,fa,fb),M=Mod(obmat(P,s),3));
 need(#P==8 && matsize(fa)[1]==2 && M[1..4,1..4]==U0,"2+2");
 print("j=",j," small primes and residues mod squares ",[P[5],P[7],s%P[5]^2,s%P[7]^2]);
 for(a=5,6,for(b=7,8,
   my(row=M[a,1..4],col=M[1..4,b],c=row*U0^-1*col,z=M[a,b]-c);
   my(Ix=[1,2,3,4,a,b],D=matdet(vecextract(M,Ix,Ix)));
   need((z!=0)==(D!=0) && (D!=0)==(matrank(M)==6),"cross");
   print([a-4,b-4]," ",lift(row)," ",lift(col~)," raw, correction, reduced, det ",lift([M[a,b],c,z,D]))
 ))
};
cross(6313);
cross(6847);
base+=6847*step;step*=(71*419)^2;
forced=concat(forced,[71,419]);divA*=71;divB*=419;
need(isprime(71) && isprime(419) && A(base)%divA==0 && B(base)%divB==0,"new pair");
need(gcd(A(base)/divA*B(base)/divB,divA*divB)==1,"valuations");
U6=Mod(obmat(forced,base),3);
need(matdet(U6)!=0,"extended block");
print("New progression ",[base,step]," block ",lift(U6));
trial(i,s,fa,fb)={
 my(P=support(s,fa,fb),M=Mod(obmat(P,s),3),na=matsize(fa)[1],h=#P);
 need(M[1..6,1..6]==U6,"fixed block");
 my(S=M[7..h,7..h]-M[7..h,1..6]*U6^-1*M[1..6,7..h]);
 my(Ix=vecsort(setminus([1..h],[6+na,h])),det=matdet(vecextract(M,Ix,Ix)));
 need(6+matrank(S)==matrank(M) && (det!=0)==(matrank(M)==h-2),"omission");
 print(i," ",na,"+",h-6-na," ",sum(t=1,h,3^(valuation(P[t]^2-1,3)-1))," ",lift(det)," ",h-matrank(M)," ",lift(S));
 det!=0
};
scan(limit)={
 my(misses=0,composite=0,two=0,success=0);
 print("i split H det Sel3 Schur");
 for(i=0,limit,
   my(s=base+i*step,fa=factor(A(s)/divA,30000),fb=factor(B(s)/divB,30000));
   my(n=matsize(fa)[1]+matsize(fb)[1]);
   if(n!=2 && n!=4,misses++;next);
   if(!ispseudoprime(fa[matsize(fa)[1],1]) || !ispseudoprime(fb[matsize(fb)[1],1]),composite++;next);
   if(n==2,two++);
   success+=trial(i,s,fa,fb)
 );
 print("inputs, row misses, composite misses, two, four surviving, four failing: ",[limit+1,misses,composite,two,success-two,limit+1-misses-composite-success])
};
scan(30000)
