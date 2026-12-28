read("research/signed/retention/retention.gp");
L10=[11,23,61,311,239];R10=[4,5,35,57,53];
cols=vector(5,i,column(L10[i],R10[i]));
elim10(Yb)={
 my(d1=lift(Mod(obstruct(cols[2],Yb)/obstruct(cols[2],cols[1][1]),3)));
 my(d2=lift(Mod(obstruct(cols[1],Yb)/obstruct(cols[1],cols[2][1]),3)));
 my(Z=Yb/(cols[1][1]^d1*cols[2][1]^d2));
 need(!obstruct(cols[1],Z) && !obstruct(cols[2],Z),"first elimination");
 Z
};
W10=vector(3,i,elim10(cols[i+2][1]));
S10=Mod(matrix(3,3,i,j,obstruct(cols[i+2],W10[j])),3);
e10=lift(S10[2,3]/S10[2,1]);f10=lift(S10[1,3]/S10[1,2]);
Y10=W10[3]/(W10[1]^e10*W10[2]^f10);
need(e10*f10 && S10[2,1] && S10[1,2],"active pivot and coefficients");
need(vector(5,i,obstruct(cols[i],Y10))==vector(5),"eliminated rows");
print([lift(S10),e10,f10]);
test10(c,r)={
 my(h=lift(Mod(-(1-3*r^2)^2/(12*r^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==h,idealprimedec(nf,c))[1]);
 my(row=[0,nfmodprinit(nf,C),c^C.f]);
 my(v=vector(3,i,obstruct(row,W10[i])),z=obstruct(row,Y10));
 need((v[3]-e10*v[1]-f10*v[2]-z)%3==0,"Schur formula");
 [v,z]
};
scan10(limit)={
 my(cnt=vector(5),cls=vector(9),fp=0,fn=0,miss=0,extra=0);
 forprime(c=313,limit,
   my(W=lift(polrootsmod(B(x),c)),s=0,s1=fp,s2=fn);
   for(j=1,#W,
     my(r=W[j],Y0=test10(c,r));
     s+=(Y0[2]!=0);
     if(Y0[1][3]&&!Y0[2],fp++);
     if(!Y0[1][3]&&Y0[2],fn++));
   my(idx=if(#W==0,1,if(#W==2,2+(s==2),4+(s==6))));
   need([#W,s]==[[0,0],[2,0],[2,2],[8,0],[8,6]][idx],"root count");
   need(!#W || c%3==if(#W==2,2,1),"determinant");
   cnt[idx]++;
   if(s,cls[c%9]++);
   extra+=(s1<fp);miss+=(s2<fn));
 need(cnt==[415,42,109,4,35] && cls==[12,39,0,10,33,0,13,37,0],"counts");
 need([fp,fn,extra,miss]==[106,148,47,54],"disagreements");
 print([cnt,fp,fn,cls,extra,miss])
};
scan10(5000);
AA(m,n)=27*m^8-18*m^4*n^4+24*m^2*n^6-n^8;
BB(m,n)=243*m^8-648*m^6*n^2+54*m^4*n^4-n^8;
par10(k,c,r)={
  my(L=3^(k+1),n=lift(Mod(L-11,3*L)^lift(1/Mod(8,L))));
  while(gcd(n,2*11*23*61*311*239*c)!=1,n+=3*L);
  my(step=2*3^((k+2)\2),D=step*11*23*61*311*239*c);
  my(m=lift(chinese([Mod(0,step),Mod(4*n,11),Mod(5*n,23),Mod(35*n,61),Mod(57*n,311),Mod(53*n,239),Mod(r*n,c)])));
  m+=D*ceil((6*n-m)/D);
  [m,D,n]
};
search10(k,c,r,limit)={
  my(R=par10(k,c,r),n=R[3],h=0);
  for(j=0,limit,my(m=R[1]+j*R[2]);
    if(gcd(m,n)!=1,next);
    my(p=AA(m,n)/11);if(!ispseudoprime(p),next);
    h++;
    my(d=BB(m,n)/(23*61*311*239*c));if(!ispseudoprime(d),next);
    need(j==limit && isprime(p) && isprime(d),"first hit");
    my(s=m/n,L=concat(L10,[c,p,d]),weights=apply(l->3^(valuation(l^2-1,3)-1),L));
    need(m%6==0 && s>=6 && #Set(L)==8 && denominator(L)==1,"support");
    need(vector(6,i,lift(Mod(s,L[i])))==concat(R10,[r]),"residues");
    need(vector(4,i,B(lift(Mod(s,L[i+2])))%L[i+2])==vector(4),"B roots");
    need(weights==[1,1,1,1,1,1,3^k,1] && d%9==2,"weight");
    my(pred=test10(c,r),N=Mod(obmat(L,s),3),U=N[1..2,1..2]);
    my(S=N[3..6,3..6]-N[3..6,1..2]*U^-1*N[1..2,3..6]);
    need(S[1..3,1..3]==S10 && lift(S[4,1..3])==pred[1],"first reduction");
    need(pred==if(c==383,[[1,1,0],1],[[2,0,2],0]),"second elimination control");
    need(matrank(N)==4+2*(pred[2]!=0) && matrank(N[1..6,1..6])==matrank(N),"full rank");
    print("k, c, j, m, n, p screen, fourth row, final entry, rank, weight ",[k,c,j,m,n,h,pred[1],pred[2],matrank(N),vecsum(weights)]);
    return());
  error("no hit")
};
search10(1,383,32,2054);
search10(30,383,32,12652);
search10(60,383,32,15372);
search10(1,563,103,121);
quit
