read("research/signed/retention/retention.gp");

bounds18=[3000000000,20000000000];
small18=prod(i=1,primepi(167),prime(i));
allhits18=Map();
R18=List();
{forprime(b=47,167,
  my(W=lift(polrootsmod(B(x),b)));
  for(i=1,#W,listput(R18,[b,W[i],(b-1)/(b-2*#W),column(b,W[i])])));}
base18=[column(11,4),column(23,5)];
rank18(i,j)={
 my(C=concat(base18,[R18[i][4],R18[j][4]]));
 my(M=Mod(matrix(4,4,u,v,obstruct(C[u],C[v][1])),3));
 my(S=M[3..4,3..4]-M[3..4,1..2]*M[1..2,1..2]^-1*M[1..2,3..4]);
 need(matrank(M)==2+2*(S[1,2]!=0),"Schur test");
 matrank(M)/2
};

scan18(k,n,step)={
 my(hi=bounds18[2],D=step*11*23,m1=lift(chinese([Mod(0,step),Mod(4*n,11),Mod(5*n,23)])));
 my(H=vector(2,l,matrix(2,8)),seen=vector(1+hi\D),hits=Map(),unique=[0,0],multiple=[0,0],largest=[0,0]);
 need(isprime(n) && n^8%(3^(k+2))==(3^(k+1)-11)%(3^(k+2)),"denominator");
 for(i=1,#R18,for(j=i+1,#R18,
   my(b=R18[i][1],c=R18[j][1]);if(b==c,next);
   my(t=lift(chinese(Mod((n*R18[i][2]-m1)/D,b),Mod((n*R18[j][2]-m1)/D,c))));
   my(rank=rank18(i,j),z=23*b*c,w=R18[i][3]*R18[j][3]);
   for(l=1,2,H[l][rank,1]++;H[l][rank,2]+=1/(b*c);H[l][rank,3]+=w/(b*c));
   forstep(v=t,(hi-m1)\D,b*c,
     my(m=m1+v*D);if(m<6*n,next);
     my(p=n^8*A(m/n)/11,q=n^8*B(m/n)/z);
     need(denominator(p)==1 && denominator(q)==1 && min(p,q)>167,"quotients");
     my(f=1/(log(p)*log(q)),u=1+(m>bounds18[1]));
     seen[v+1]++;
     for(l=u,2,
       H[l][rank,4]++;H[l][rank,5]+=w;H[l][rank,6]+=f;H[l][rank,7]+=w*f;
       if(seen[v+1]==1,unique[l]++);if(seen[v+1]==2,multiple[l]++);
       largest[l]=max(largest[l],seen[v+1]));
     if(gcd(p*q,small18)!=1 || !ispseudoprime(q) || !ispseudoprime(p),next);
     need(isprime(p) && isprime(q) && p!=q && gcd(m,n)==1 && valuation(p-1,3)==k+1,"prime hit");
     need(!mapisdefined(hits,m) && !mapisdefined(allhits18,m/n),"hit overlap");
     mapput(hits,m,rank);mapput(allhits18,m/n,k);
     for(l=u,2,H[l][rank,8]++))));
 for(l=1,2,
   my(expected=[[23024,47371,53,75,62229,3878],[153509,315868,248,458,415203,25636],[7677,15797,21,26,20747,1303],[51175,105304,71,148,138319,8619]]);
   need([H[l][1,4],H[l][2,4],H[l][1,8],H[l][2,8],unique[l],multiple[l]]==expected[2*(k-1)+l] && largest[l]==10,"replay");
   print([k,bounds18[l],unique[l],multiple[l],largest[l]]);
   print(H[l]);
   print(vector(8,i,1.*H[l][2,i]/(H[l][1,i]+H[l][2,i]))))
};
cov18()={
 my(H=matrix(2,2));
 for(i=1,#R18,for(j=i+1,#R18,
   my(b=R18[i][1],c=R18[j][1]);if(b==c,next);
   my(r=rank18(i,j),w=R18[i][3]*R18[j][3]/(b*c));
   H[r,1]+=w;H[r,2]+=w*log(b*c)));
 my(p=H[2,1]/(H[1,1]+H[2,1]),a=H[1,2]/H[1,1],b=H[2,2]/H[2,1]);
 print([a,b,p*(1-p)*(b-a)/8])
};
cov18();
scan18(1,13,6);
scan18(2,103,18);
quit
