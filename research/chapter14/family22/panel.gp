read("research/signed/retention/retention.gp");
win22=primes([47,167]);
res22=lift(chinese(Mod(4,11),Mod(5,23)));
tail22(N,c,L)={
 my(f=factor(N/c),v=List(),omit=0);
 need(factorback(f)*c==N && vecmin(apply(isprime,Vec(f[,1]))),"proved product");
 for(i=1,matsize(f)[1],
   my(p=f[i,1]);
   if(!setsearch(L,p),
      if(!omit && f[i,2]%3,omit=p,listput(v,p))));
 need(omit,"missing section coordinate");
 [Vec(v),omit,f]
};
score22(Ht,m,n)={
 my(s=m/n,a0=n^8*A(s),b0=n^8*B(s),g=a0*b0);
 need(a0%11==0 && b0%23==0 && gcd(a0,b0)==1,"fixed marks");
 if(g%121==0 || g%529==0,return());
 my(v=select(p->g%p==0,win22),base=[Ht,m,n,v]);
 if(#v!=2 || g%v[1]^2==0 || g%v[2]^2==0,print(base);return());
 my(I0=concat([11,23],v),R=Mod(obmat(I0,s),3),rk=matrank(R));
 if(rk!=4,need(rk==2,"small rank");print(concat(base,[rk]));return());
 my(a0t=tail22(a0,11,v),b0t=tail22(b0,23,v),la=#a0t[1],lb=#b0t[1],k=la+lb);
 my(P=concat([I0,a0t[1],b0t[1],[a0t[2],b0t[2]]]),M=Mod(obmat(P,s),3),r=matrank(M));
 need(#Set(P)==#P && M[1..4,1..4]==R,"restriction");
 need(matrank(M[1..k+4,1..k+4])==r && r%2==0,"omissions");
 my(d=k+4-r,cost=(3^d-1)/2+3*(k%2));
 if(k,need(matrank(M[5..k+4,5..k+4]-M[5..k+4,1..4]*R^-1*M[1..4,5..k+4])==k-d,"Schur"));
 need(d>=0 && (cost==0 || cost>=4),"line bound");
 print(concat(base,[rk,la+1,lb+1,k,d,cost,Vec(a0t[3][,1]),Vec(a0t[3][,2]),Vec(b0t[3][,1]),Vec(b0t[3][,2])]))
};
panel22(hh)={
 for(n=hh+1,2*hh,
   if(gcd(n,1518)!=1,next);
   my(start=13*hh+1);
   forstep(m=start+lift(chinese(Mod(-start,6),Mod(res22*n-start,253))),14*hh,1518,
     if(gcd(m,n)==1,score22(hh,m,n))))
};
for(i=0,2,panel22(1000*2^i));
quit
