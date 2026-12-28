read("research/signed/retention/retention.gp");
A17(m,n)=27*m^8-18*m^4*n^4+24*m^2*n^6-n^8;
B17(m,n)=243*m^8-648*m^6*n^2+54*m^4*n^4-n^8;
if(type(H17)!="t_INT",H17=3000000000);
marks17=List([[11,4],[23,5]]);
{forprime(p=47,167,
 my(R=lift(polrootsmod(B(x),p)));
 for(i=1,#R,listput(marks17,[p,R[i],(p-1)/(p-2*#R)])))}
cols17=apply(w->column(w[1],w[2]),Vec(marks17));
entry17(i,j)=if(i!=j && marks17[i][1]==marks17[j][1],0,obstruct(cols17[i],cols17[j][1]));
M17=Mod(matrix(#cols17,#cols17,i,j,entry17(i,j)),3);
scan17()={
 my(tab=matrix(2,5),seen=Map(),n=13);
 for(i=3,#marks17,for(j=i+1,#marks17,
   my(x1=marks17[i],x2=marks17[j],b=x1[1],c=x2[1],set=[1,2,i,j]);
   if(b==c,next);
   my(z=23*b*c,D=66*z,m0=lift(chinese([Mod(0,6),Mod(4*n,11),Mod(5*n,23),Mod(n*x1[2],b),Mod(n*x2[2],c)])));
   m0+=D*ceil((6*n-m0)/D);
   my(r=1+(matrank(vecextract(M17,set,set))==4),count=1+(H17-m0)\D);
   tab[r,1]++;tab[r,2]+=count;tab[r,3]+=x1[3]*x2[3]/(b*c);
   forstep(m=m0,H17,D,
     if(m%n==0,next);
     my(p=A17(m,n)/11);if(!ispseudoprime(p),next);
     tab[r,4]++;
     my(q=B17(m,n)/z);if(!ispseudoprime(q),next);
     need(isprime(p) && isprime(q) && min(p,q)>167 && p!=q && !mapisdefined(seen,m),"support and overlap");
     mapput(seen,m,r);tab[r,5]++;
     if(tab[r,5]==1,print([r,b,c,m])))));
 if(H17==3000000000,need(tab[,1]==[60,136]~ && tab[,2]==[23024,47371]~ && tab[,5]==[53,75]~,"short replay"));
 if(H17==20000000000,need(tab[,1]==[60,136]~ && tab[,2]==[153509,315868]~ && tab[,5]==[248,458]~,"long replay"));
 print(tab);
 print(1.*vector(5,i,tab[2,i]/sum(k=1,2,tab[k,i])))
};
scan17();
quit
