read("research/signed/retention/retention.gp");
ell=397;q=347;s0=26522478;forced=[11,23,ell,q];
need(isprime(11) && isprime(23),"pair primes");
need(isprime(ell) && (ell-1)%9==0 && valuation(A(s0),ell)==1,"mark");
need(isprime(q) && valuation(A(15),q)==1 && subst(deriv(A(x)),x,15)%q,"simple root");
step=6*121*529*ell^2*q^2;
base=lift(chinese(Mod(s0,step/q^2),Mod(15,q^2)));
need(base%6==0 && base%121==4 && base%529==5 && base%ell==99,"CRT");
need(valuation(A(base),11)==1 && valuation(B(base),23)==1,"fixed pair");
U0=Mod(obmat(forced,base),3);
need(U0[4,1]==0 && U0[4,2]==0 && U0[4,3]!=0 && matdet(U0)!=0,"forced block");
print("s = ",base," + ",step," j; U = ",lift(U0));
print("j  #A  exponents  H  raw  surviving  Sel3");
pairs=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];
audit(j,s,fa,fb)={
 my(f=matconcat([fa;fb]),R=Vec(f[,1]),na=matsize(fa)[1],P=concat(forced,R));
 need(#Set(P)==8 && vecmin(apply(isprime,R)),"all eight primes");
 need(factorback(fa)*11*ell*q==A(s) && factorback(fb)*23==B(s),"factor products");
 need(vecprod(Vec(f[,2]))%3!=0,"component valuations");
 if(j==6313 || j==6847,print("j=",j," residual A ",fa," residual B ",fb));
 my(N=Mod(obmat(P,s),3),U=N[1..4,1..4],W=N[5..8,5..8]);
 need(U==U0,"fixed block");
 my(S=W-N[5..8,1..4]*U^-1*N[1..4,5..8],hits="",raw="",survive=0);
 need(matrank(N)==4+matrank(S) && matrank(S)<=2 && matrank(S)%2==0,"rank");
 for(i=1,6,
   my(J=pairs[i],indices=concat([1,2,3,4],apply(t->4+t,J)));
   my(small=matdet(vecextract(S,J,J)),big=matdet(vecextract(N,indices,indices)));
   need(big==matdet(U)*small && (big!=0)==(S[J[1],J[2]]!=0),"pair");
   raw=Str(raw,W[J[1],J[2]]!=0);hits=Str(hits,big!=0);survive+=(big!=0);
   need((big!=0)==(matrank(S)==2 && (J[1]<=na)+(J[2]<=na)==na-1),"octics")
 );
 need((survive>0)==(matrank(S)==2),"survival");
 print(j," ",na," ",Vec(f[,2])," ",sum(i=1,8,3^(valuation(P[i]^2-1,3)-1))," ",raw," ",hits," ",8-matrank(N));
 survive>0
};
scan(limit)={
 my(miss=0,composite=0,hits=0);
 for(j=0,limit,
   my(s=base+step*j,fa=factor(A(s)/(11*ell*q),30000),fb=factor(B(s)/23,30000));
   if(matsize(fa)[1]+matsize(fb)[1]!=4,miss++;next);
   if(!ispseudoprime(fa[matsize(fa)[1],1]) || !ispseudoprime(fb[matsize(fb)[1],1]),composite++;next);
   hits+=audit(j,s,fa,fb)
 );
 print("inputs, row-count misses, composite misses, survivors, all-zero: ",[limit+1,miss,composite,hits,limit+1-miss-composite-hits])
};
scan(30000)
