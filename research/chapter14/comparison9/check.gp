read("research/signed/retention/retention.gp");
w11=column(11,4);w23=column(23,5);w61=column(61,35);
u1=lift(Mod(obstruct(w23,w61[1])/obstruct(w23,w11[1]),3));
u2=lift(Mod(obstruct(w11,w61[1])/obstruct(w11,w23[1]),3));
Z=w61[1]/(w11[1]^u1*w23[1]^u2);
predict9(c,r)={
  my(h=lift(Mod(-(1-3*r^2)^2/(12*r^2),c)));
  my(C=select(w->nfmodpr(nf,X,w)==h,idealprimedec(nf,c))[1]);
  my(red=nfmodprinit(nf,C),e=(c^C.f-1)/3);
  my(y=nfmodpr(nf,w61[1],red),z=nfmodpr(nf,Z,red));
  need(y!=0 && z!=0,"units");
  [y^e!=1,z^e!=1]
};
rootmap9()={
 my(r=Mod(x,B(x)),s=-243/2*r^7+1377/4*r^5-81*r^3+9/4*r);
 need(subst(T,x,s)==0 && -s^7/7776+s^3/72-s/6==r,"inverse");
 my(z=(1-3*r^2)^2/(12*r^2));
 need(ellisoncurve(E,[z,s/3]) && ellmul(E,[z,s/3],3)==[0],"label");
 need(poldisc(B(x))==-2^44*3^35,"good roots");
 need(!obstruct(w11,Z) && !obstruct(w23,Z),"correction");
 need(predict9(311,57)==[0,1],"raw failure");
};
scan9(limit)={
 my(cnt=vector(5),hits=0,fp=0,fn=0);
 forprime(c=67,limit,
   my(W=lift(polrootsmod(B(x),c)),s=0);
   for(j=1,#W,
     my(r=W[j],Y0=predict9(c,r));
     s+=Y0[2];
     if(Y0[1]&&!Y0[2],fp++);
     if(!Y0[1]&&Y0[2],fn++));
   my(idx=if(#W==0,1,if(#W==2,2+(s==2),4+(s==6))));
   need([#W,s]==[[0,0],[2,0],[2,2],[8,0],[8,6]][idx],"root count");
   need(!#W || c%3==if(#W==2,2,1),"determinant");
   cnt[idx]++;
   if(c%9==5&&s,hits++));
 need(cnt==[449,51,112,5,34] && [hits,fp,fn]==[39,132,156],"scan totals");
 print("Root counts, success at 5 mod 9, raw false positives and negatives ",[cnt,hits,fp,fn])
};
AA(m,n)=27*m^8-18*m^4*n^4+24*m^2*n^6-n^8;
BB(m,n)=243*m^8-648*m^6*n^2+54*m^4*n^4-n^8;
par9(k)={
  my(L=3^(k+1),n=lift(Mod(L-11,3*L)^lift(1/Mod(8,L))));
  while(gcd(n,2*11*23*61*311)!=1,n+=3*L);
  my(step=2*3^((k+2)\2),D=step*11*23*61*311);
  my(m=lift(chinese([Mod(0,step),Mod(4*n,11),Mod(5*n,23),Mod(35*n,61),Mod(57*n,311)])));
  m+=D*ceil((6*n-m)/D);
  [m,D,n]
};
search9(k,last)={
  my(R=par9(k),n=R[3],h=0,f=AA(R[1]+x*R[2],n)/11,g=BB(R[1]+x*R[2],n)/(23*61*311));
  need(denominator([f,g])==1 && content(f)==1 && content(g)==1,"primitive");
  need(lift(Mod(11*(f-1)+3^(k+1),3^(k+2)))==0 && lift(Mod(g-5,9))==0,"trits");
  for(j=0,last,my(m=R[1]+j*R[2]);
    if(gcd(m,n)!=1,next);
    my(p=AA(m,n)/11);if(!ispseudoprime(p),next);
    h++;
    my(d=BB(m,n)/(23*61*311));if(!ispseudoprime(d),next);
    need(j==last && isprime(p) && isprime(d),"first pair");
    my(S=[11,23,61,311,p,d],s=m/n);
    need(#Set(S)==6 && s>=6 && m%6==0 && vector(4,i,lift(Mod(s,S[i])))==[4,5,35,57],"support");
    need(sum(i=1,6,3^(valuation(S[i]^2-1,3)-1))==3^k+5,"weight");
    my(N=Mod(obmat(S,s),3),K=[1,2,3,4]);
    need(matrank(N)==4 && matdet(vecextract(N,K,K))!=0 && N[4,3]==0,"full matrix");
    print("k, first j, m, n, p screen, weight ",[k,j,m,n,h,3^k+5]);
    return());
  error("no hit")
};
rootmap9();
scan9(5000);
search9(1,370);
search9(30,2503);
search9(60,8679);
quit
