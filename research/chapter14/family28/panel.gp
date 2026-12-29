read("research/signed/retention/retention.gp");
win23=primes([37,997]);
res23=lift(chinese(Mod(4,121),Mod(5,23)));
cache23=Map();
col23(p,s)={
 my(key=[p,lift(Mod(s,p))],v);
 if(p>997,return(column(p,s)));
 if(!mapisdefined(cache23,key,&v),v=column(p,s);mapput(cache23,key,v));
 v
};
matrix23(P,s)={
 my(cols=apply(p->col23(p,s),P));
 Mod(matrix(#P,#P,i,j,obstruct(cols[i],cols[j][1])),3)
};
tail23(N,c,L)={
 my(f=factor(N/c),v=List(),omit=0);
 need(factorback(f)*c==N && vecmin(apply(isprime,Vec(f[,1]))),"proved product");
 for(i=1,matsize(f)[1],
   my(p=f[i,1]);
   if(!setsearch(L,p),
      if(!omit && f[i,2]%3,omit=p,listput(v,p))));
 need(omit,"missing section coordinate");
 [Vec(v),omit,f]
};
score23(Ht,m,n)={
 my(s=m/n,a0=n^8*A(s),b0=n^8*B(s),g=a0*b0);
 need(a0%11==0 && b0%23==0 && gcd(a0,b0)==1,"fixed marks");
 if(g%121==0 || g%529==0,return());
 my(v=select(p->g%p==0,win23),base=[Ht,m,n,v]);
 if(!#v || #v%2 || gcd(g/vecprod(v),vecprod(v))!=1,print(base);return());
 my(l=2+#v,I0=concat([11,23],v),R=matrix23(I0,s),rk=matrank(R));
 if(rk!=l,need(rk>=2 && rk%2==0,"small rank");print(concat(base,[rk]));return());
 my(a0t=tail23(a0,11,v),b0t=tail23(b0,23,v),la=#a0t[1],lb=#b0t[1],k=la+lb);
 my(P=concat([I0,a0t[1],b0t[1],[a0t[2],b0t[2]]]),M=matrix23(P,s),r=matrank(M));
 need(#Set(P)==#P && M[1..l,1..l]==R,"restriction");
 need(matrank(M[1..k+l,1..k+l])==r && r%2==0,"omissions");
 my(d=k+l-r,cost=(3^d-1)/2+3*(k%2));
 if(k,need(matrank(M[l+1..k+l,l+1..k+l]-M[l+1..k+l,1..l]*R^-1*M[1..l,l+1..k+l])==k-d,"Schur"));
 need(d>=0 && (cost==0 || cost>=4),"line bound");
 my(J=concat([I0,select(p->!setsearch(v,p),Vec(a0t[3][,1])),select(p->!setsearch(v,p),Vec(b0t[3][,1]))]));
 my(D=vector(#J,i,select(j->P[j]==J[i],[1..#P])[1]),T=matrix(#J,#J,i,j,M[D[i],D[j]]));
 my(S=T[l+1..#J,l+1..#J]-T[l+1..#J,1..l]*R^-1*T[1..l,l+1..#J]);
 need(matrank(S)==k-d,"tail rank");
 print(concat(base,[rk,la+1,lb+1,k,d,cost,Vec(a0t[3][,1]),Vec(a0t[3][,2]),Vec(b0t[3][,1]),Vec(b0t[3][,2]),lift(vector(k+2,i,Vec(S[i,])))]))
};
panel23(hh)={
 for(n=hh+1,2*hh,
   if((hh==64000 && n%36!=1) || gcd(n,16698)!=1,next);
   my(start=13*hh+1);
   forstep(m=start+lift(chinese(Mod(-start,6),Mod(res23*n-start,2783))),14*hh,16698,
     if(gcd(m,n)==1,score23(hh,m,n))))
};
panel23(4000); panel23(64000);
quit
