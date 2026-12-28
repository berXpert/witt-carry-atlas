read("research/chapter14/rank17/twenty.gp");
Z=vector(19,i,column(L[i],R[i])[1]);
coeff=U^-1*Mod(matrix(4,19,i,j,obstruct(markcols[i],Z[j])),3);
Z=vector(19,j,Z[j]/prod(i=1,4,markcols[i][1]^lift(coeff[i,j])));
rad=matker(S[1..19,1..19]);
print("rad ",lift(rad~));
need(27*x^8*B(1/(3*x))==-A(x),"reciprocal octics");
need(rad[19,1]!=0,"independent radical");
cand(p,r)={
 my(row=taterow(p,r));
 for(i=1,8,if(obstruct(row,Z[i]),return(0)));
 my(v=Mod(vector(19,i,obstruct(row,Z[i])),3));
 1+(v*rad!=0)
};
count19(limit)={
 my(n=0,T=matrix(3,4));
 forprime(p=5,limit,
  if(setsearch(Set(P[1..23]),p),next);
  my(W=lift(polrootsmod(A(x),p)),s=0,z=0,h=if(!#W,1,if(#W==2,2,3)));
  n++;
  need(!#W || (#W==2 && p%3==2) || (#W==8 && p%3==1),"root types");
  for(j=1,#W/2,
   my(t=cand(p,W[j]));if(t,z+=2);if(t==2,s+=2)
  );
  if(z,print([p,#W,z,s]));
  T[h,1]++;T[h,2]+=(z>0);T[h,3]+=(s>0);T[h,4]+=s
 );
 print([n,T])
};
count19(1000000);
weak19(p,r)={
 need(isprime(p) && A(r)%p==0 && valuation(p-1,3)==61,"mark");
 my(row=taterow(p,r),v=Mod(vector(19,j,obstruct(row,Z[j])),3));
 need(v[1..8]==0,"zeros");
 print("mark and pairing ",[p,r,lift(v*rad)]);
 v
};
bad19=weak19(24288098916101674235922024091379353,7921832610078467704471741288317539);
L[20]=159119451701851541511255584463273601;
R[20]=51227838736092869335847100726128368;
hit19=weak19(L[20],R[20]);
need(bad19*rad==0 && hit19*rad!=0,"radical test");
P=concat(forced,L);
D=6*vecprod(P);
smin=lift(chinese(concat([Mod(base,6*vecprod(forced))],vector(#L,i,Mod(R[i],L[i])))));
M=Mod(obmat(P,smin),3);
S19=vecextract(M,J,J)-vecextract(M,J,[1..4])*U^-1*vecextract(M,[1..4],J);
need(M[1..4,1..4]==U && S19[1..19,1..19]==S[1..19,1..19] && S19[,1..8]==rect && S19[20,1..19]==hit19,"prescribed");
need(matrank(S19)==20 && matrank(M)==24,"ranks");
need((D/138)%27==17 && sum(i=1,23,3^(valuation(P[i]^2-1,3)-1))==99,"weight inputs");
print("prescribed Schur, retained ranks and marked weight ",[matrank(S19),matrank(M),3^60]);
j0=164771;s=smin+D*j0;
da=D/(6*23);db=23;
aa=A(s)/da;bb=B(s)/db;
Q=concat(P,[aa,bb]);
ca=read("research/chapter14/rank19/a.cert");cb=read("research/chapter14/rank19/b.cert");
need(ca[1][1]==aa && cb[1][1]==bb && primecertisvalid(ca) && primecertisvalid(cb),"ECPP omissions");
need(denominator(Q)==1 && #Set(Q)==26 && vecmin(apply(isprime,P)),"squarefree support");
need(s%6==0 && s>=6 && A(s)==da*aa && B(s)==db*bb,"octics");
print("CRT ",[smin,D,j0]);
print("A omitted ",aa);
print("B omitted ",bb);
need(aa%27==19 && bb%9==7 && sum(i=1,26,3^(valuation(Q[i]^2-1,3)-1))==3^60+103,"exact weight");
print("weight ",3^60+103);
