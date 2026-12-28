read("research/signed/retention/retention.gp");

cols=[column(11,4),column(23,5)];
adjust11(Yb)={
 my(d1=lift(Mod(obstruct(cols[2],Yb)/obstruct(cols[2],cols[1][1]),3)));
 my(d2=lift(Mod(obstruct(cols[1],Yb)/obstruct(cols[1],cols[2][1]),3)));
 my(Z=Yb/(cols[1][1]^d1*cols[2][1]^d2));
 need(!obstruct(cols[1],Z) && !obstruct(cols[2],Z),"first elimination");
 Z
};

L11=[61,167,349,311,47];R11=[35,62,46,57,9];
rows11=vector(#L11,i,column(L11[i],R11[i]));
W11=vector(#L11,i,adjust11(rows11[i][1]));
S11=Mod(matrix(#L11,#L11,i,j,obstruct(rows11[i],W11[j])),3);
print(lift(S11));
blocks=[[1,4],[1,2,3,4,5],[1,2,3,4],[1,2,3]];
setup11(d)={
 my(I=blocks[d+1],S=vecextract(S11,I,I),K=matker(S));
 need(matsize(K)[2]==d && matrank(S)==#I-d,"block nullity");
 my(Z=vector(d,j,prod(i=1,#I,W11[I[i]]^lift(K[i,j]))));
 [I,K,Z]
};
tests11=vector(4,i,setup11(i-1));
eval11(c,r)={
 my(h=lift(Mod(-(1-3*r^2)^2/(12*r^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==h,idealprimedec(nf,c))[1]);
 my(row=[0,nfmodprinit(nf,C),c^C.f],a=Mod(vector(5,i,obstruct(row,W11[i])),3));
 my(V=vector(4));
 for(j=1,4,
   my(I=tests11[j][1],K=tests11[j][2],Z=tests11[j][3]);
   my(v=vector(#Z,i,obstruct(row,Z[i])));
   need(lift(vector(#I,i,a[I[i]])*K)==v,"radical evaluations");
   V[j]=(v!=vector(#Z)));
 if(c<=1000,
    my(P=concat([11,23],concat(L11,[c])),R=concat([4,5],concat(R11,[r])));
    my(s=lift(chinese(vector(#P,i,Mod(R[i],P[i])))),N=Mod(obmat(P,s),3));
    for(j=1,4,
      my(I=blocks[j],J=concat([1,2],concat(apply(i->i+2,I),[8])));
      need(matrank(vecextract(N,J,J))==2+#I-(j-1)+2*V[j],"direct rank")));
 V
};
scan11(limit)={
 my(counts=matrix(4,6),hits=vector(4),roots=0,small=0,primes=0);
 forprime(c=353,limit,
   my(W=lift(polrootsmod(B(x),c)),s=vector(4));
   primes++;roots+=#W;if(c<=1000,small+=#W);
   for(j=1,#W,s+=eval11(c,W[j]));
   for(j=1,4,
     my(idx=if(!#W,1,if(#W==2,2+(s[j]==2),if(!s[j],4,if(s[j]==6,5,6)))));
     need([#W,s[j]]==[[0,0],[2,0],[2,2],[8,0],[8,6],[8,8]][idx],"root possibilities");
     need(!#W || c%3==if(#W==2,2,1),"determinant");
     counts[j,idx]++;
     if(s[j],hits[j]++)));
 need([primes,roots,small]==[599,596,114],"sample");
 need(counts==[412,150,0,37,0,0;412,43,107,3,34,0;412,17,133,0,14,23;412,8,142,0,3,34],"histograms");
 print([primes,roots,small]);
 for(j=1,4,print([j-1,counts[j,],hits[j],2*counts[j,3]+6*counts[j,5]+8*counts[j,6]]))
};
scan11(5000);
AA(m,n)=27*m^8-18*m^4*n^4+24*m^2*n^6-n^8;
BB(m,n)=243*m^8-648*m^6*n^2+54*m^4*n^4-n^8;
marks11=[11,23,61,167,349,383,419,1031];res11=[4,5,35,62,46,32,35,332];
search11(k,limit)={
  my(L=3^(k+1),n=lift(Mod(L-11,3*L)^lift(1/Mod(8,L))),Z=vecprod(marks11));
  while(gcd(n,2*Z)!=1,n+=3*L);
  my(step=2*3^((k+2)\2),D=step*Z,h=0);
  my(m0=lift(chinese(concat([Mod(0,step)],vector(8,i,Mod(res11[i]*n,marks11[i]))))));
  m0+=D*ceil((6*n-m0)/D);
  for(j=0,limit,my(m=m0+j*D);
    if(gcd(m,n)!=1,next);
    my(p=AA(m,n)/11);if(!ispseudoprime(p),next);
    h++;
    my(l=BB(m,n)/(Z/11));if(!ispseudoprime(l),next);
    need(j==limit && isprime(p) && isprime(l),"first hit");
    my(s=m/n,J=concat(marks11,[p,l]),N=Mod(obmat(J,s),3));
    need(s>=6 && m%6==0 && #Set(J)==10 && vector(8,i,lift(Mod(s,J[i])))==res11,"support");
    need(sum(i=1,10,3^(valuation(J[i]^2-1,3)-1))==3^k+9 && valuation(p-1,3)==k+1 && l%9==7,"weight");
    need(matrank(N)==8 && matrank(N[1..8,1..8])==8,"rank");
    print([k,j,m,n,h,valuation(p-1,3),l%9]);return());
  error("missing hit")
};
cross11=lift(Mod(matrix(3,3,i,j,obstruct(column(marks11[i+5],res11[i+5]),W11[j])),3));
print(cross11);
need(matrank(Mod(cross11,3))==3,"completion");
search11(1,6922);
search11(30,7700);
search11(60,3238);
quit
