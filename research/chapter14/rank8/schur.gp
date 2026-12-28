read("research/signed/retention/retention.gp");
params(k)={
 my(n=1,L=3^(k+1),d=2*3^((k+1)\2),D=d*11*23);
 for(i=1,k,while((n^8+11)%3^(i+1),n+=3^i));
 while(gcd(n,2*11*23)>1,n+=L);
 my(m=lift(chinese([Mod(0,d),Mod(4*n,11),Mod(5*n,23)])));
 m+=D*ceil((6*n-m)/D);
 print([k,m,D,n]);
 [m,D,n]
};
s11=column(11,4);s23=column(23,5);
u12=obstruct(s11,s23[1]);u21=obstruct(s23,s11[1]);
need(u12*u21 && !obstruct(s11,s11[1]) && !obstruct(s23,s23[1]),"fixed pair");
predict(b,r,c,v)={
 my(Yb=column(b,r)[1]);
 my(d1=lift(Mod(obstruct(s23,Yb)/u21,3)),d2=lift(Mod(obstruct(s11,Yb)/u12,3)));
 my(Z=Yb/(s11[1]^d1*s23[1]^d2));
 need(!obstruct(s11,Z) && !obstruct(s23,Z),"adjustment");
 my(t=lift(Mod(-(1-3*v^2)^2/(12*v^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==t,idealprimedec(nf,c))[1]);
 my(red=nfmodprinit(nf,C),e=(c^C.f-1)/3);
 my(raw=nfmodpr(nf,Yb,red),newval=nfmodpr(nf,Z,red));
 need(raw!=0 && newval!=0,"units");
 [raw^e!=1,newval^e!=1]
};
audit(k,j,s,p,R)={
 my(P=concat([11,23,p],R),b=R[1],c=R[2],r=lift(Mod(s,b)),v=lift(Mod(s,c)));
 need(vecmin(apply(isprime,P)) && #Set(P)==6,"primes");
 need(denominator(s)^8*A(s)==11*p && denominator(s)^8*B(s)==23*vecprod(R),"products");
 need((p-1)%3^(k+1)==0 && numerator(s)%6==0 && s>=6,"weight");
 need(lift(Mod(s,11))==4 && lift(Mod(s,23))==5 && B(r)%b==0 && B(v)%c==0,"roots");
 my(H=sum(l=1,#P,3^(valuation(P[l]^2-1,3)-1)));
 need(R[1]<R[2] && R[2]<R[3],"prime order");
 if(k==40 && j==22285,
   need(valuation(p-1,3)==46 && H==3^45+7,"high witness");
   print("m,n,p,last prime ",[numerator(s),denominator(s),p,R[3]])
 );
 my(test=predict(b,r,c,v));
 my(N=Mod(obmat(P,s),3),rank=matrank(N),keep=[1,2,4,5]);
 need(test[1]==(N[5,4]!=0),"raw");
 need(rank==2+2*test[2] && test[2]==(matdet(vecextract(N,keep,keep))!=0),"rank");
 for(i=4,5,for(l=i+1,6,
   my(J=[1,2,i,l]);
   need((matdet(vecextract(N,J,J))!=0)==test[2],"omission")
 ));
 print([k,j,b,r,c,v,H,test[1],test[2],rank]);
 test
};
search(k,limit)={
 my(m0,D,n,count=0,coprime=0,ap=0,hits=0,fp=0,fn=0);
 [m0,D,n]=params(k);
 for(j=0,limit,
   my(m=m0+D*j,s=m/n);
   if(gcd(m,n)>1,next);coprime++;
   my(p=n^8*A(s)/11);
   if(!ispseudoprime(p),next);ap++;
   my(f=factor(n^8*B(s)/23,30000));
   if(matsize(f)[1]!=3 || vecmax(Vec(f[,2]))!=1 || !ispseudoprime(f[3,1]),next);
   my(R=Vec(f[,1]));
   if(#Set(concat([11,23,p],R))!=6,next);
   count++;
   my(z=audit(k,j,s,p,R));hits+=z[2];fp+=z[1]&&!z[2];fn+=!z[1]&&z[2]
 );
 print("inputs, coprime, p probable, certified, survivors, raw false positives, raw false negatives ",[limit+1,coprime,ap,count,hits,fp,fn])
};
need(B(35)%61==0 && B(46)%71==0 && subst(deriv(B(x)),x,35)%61 && subst(deriv(B(x)),x,46)%71,"CRT control");
need(predict(61,35,71,46)[2],"fixed successful pair");
print("k,m0,D,n then k,j,b,s mod b,c,s mod c,H,raw,adjusted,full rank");
search(1,30000);
search(30,30000);
search(40,30000);
