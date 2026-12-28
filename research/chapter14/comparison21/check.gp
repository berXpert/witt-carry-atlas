default(recover,0);
need21(t,s)=if(!t,error(s));
T21=x^8-54*x^4+648*x^2-243;
K21=bnfinit(T21,1);
need21(bnfcertify(K21) && K21.sign==[2,3] && K21.no==1 && K21.tu[1]==2 && K21.disc==-143327232,"field");
\\ Exact Taylor and disk checks. Floating-point values are used only to propose candidates.
upper21(z)=abs(real(z))+abs(imag(z));
eps21=10^-22;
tail21(f,c,i)=sum(j=i,poldegree(f),upper21(polcoeff(subst(f,x,x+c),j))*eps21^j);
centres21=apply(z->(round(real(z)*10^27)+I*round(imag(z)*10^27))/10^27,polroots(T21));
roots21()={
 for(i=1,8,
   my(c=centres21[i],v=subst(deriv(T21),x,c));
   need21(upper21(subst(T21,x,c))+tail21(T21,c,2)<eps21*upper21(v)/2,"disk");
   for(j=1,i-1,need21(upper21(c-centres21[j])>4*eps21,"disjoint")));
 my(W=select(z->imag(z)>=0,Vec(centres21)));
 need21(#W==5 && !imag(W[1]) && !imag(W[2]),"embeddings");
 W
};
places21=roots21();
lowerexp21(y)=sum(i=0,90,y^i/i!);
logunit21(c,f)={
 my(z=subst(f,x,c),e=tail21(f,c,1),delta=e*(2*upper21(z)+e),a=real(z*conj(z)));
 my(l=round(log(a)*10^13)/10^13,u=l+10^-12,v=l-10^-12);
 need21(abs(l)<9 && lowerexp21(v)+10^-30<a-delta && lowerexp21(u)-10^-30>a+delta,"log enclosure");
 if(imag(c),l,l/2)
};
logs21=matrix(4,4,i,j,logunit21(places21[i],lift(K21.fu[j])));
reg21=abs(matdet(logs21));
need21(abs(reg21-145416008641/10^10)<10^-10,"regulator");
pi21=16*sum(i=0,20,(-1)^i*5^(-2*i-1)/(2*i+1))-4*sum(i=0,20,(-1)^i*239^(-2*i-1)/(2*i+1));
resSq21(r,p)=(2^2*(2*p)^3*r/2)^2/143327232;
\\ Enclose the accelerated product with two integers in fixed-point units.
base21(Y)={
 my(scale=10^26,lo=scale,hi=scale);
 forprime(p=2,Y,
   my(d=if(p<=3,apply(w->w.f,idealprimedec(K21.nf,p)),Vec(factormod(T21,p,1)[,1])));
   my(r=sum(i=1,#d,d[i]==1),v=if(p<=3,0,if(p==11||p==23,1,2*r)));
   my(a=(1-v/p)*prod(i=1,#d,(1-p^-d[i])^-2));
   lo=floor(lo*a);hi=ceil(hi*a));
 my(l=lo/scale/resSq21(reg21+10^-7,pi21+10^-25),h=hi/scale/resSq21(reg21-10^-7,pi21-10^-25));
 need21(l>38583745/10^6 && h<38583747/10^6,"truncated baseline");
 print("truncated ",[1.*l,1.*h]);
 [l*(1-150/Y),h/(1-150/Y)]
};
C21=base21(1000000);
print("baseline ",1.*C21);
A21(s)=27*s^8-18*s^4+24*s^2-1;
B21(s)=243*s^8-648*s^6+54*s^4-1;
marks21=[11,23,397,347,47,61,251,313,1187,4091,10427,49597,349,5783,91393,215459,65413,86399,11593,26293,26893,19391,96457];
res21=[4,5,99,15,9,7,57,45,340,622,2480,11159,162,989,1950,100093,3919,6060,850,4930,1385,758,14774];
prod21=vecprod(marks21);
s21=lift(chinese(concat([Mod(0,6)],vector(23,i,Mod(res21[i],marks21[i])))));
ratio21(p)={
 my(r=#polrootsmod(A21(x),p));
 need21(r==if(p%3==1,8,2) && #polrootsmod(B21(x),p)==r,"root count");
 (p-1)/(p-2*r)
};
need21(#Set(marks21)==23 && vecmin(apply(isprime,marks21)) && A21(s21)%(prod21/23)==0 && B21(s21)%23==0,"marks");
factor21=prod(i=3,23,ratio21(marks21[i]));
print("factor ",[factor21,1.*factor21]);
need21(factor21*C21[1]>64591/1000 && factor21*C21[2]*ratio21(228049)<64616/1000,"uniform bounds");
print("fixed ",1.*factor21*C21);
print("max ",1.*factor21*C21*ratio21(228049));
print("denoms ",[1.*C21*12/13,1.*C21*102/103]);
pairs21()={
 my(T=List(),lo=100,hi=0,N=0);
 forprime(p=179,397,if(#polrootsmod(B21(x),p),listput(T,p)));
 for(i=1,#T,for(j=i+1,#T,
   my(b=T[i],c=T[j]);if(b%3!=1 && c%3!=1,next);
   my(r=ratio21(b)*ratio21(c));
   N++;lo=min(lo,r);hi=max(hi,r)));
 need21(lo==50424/48133 && hi==12064/10989,"fresh range");
 need21(N==46,"comparison size");
 print("fresh ",[lo,hi,1.*lo,1.*hi]);
 print("fresh range ",1.*[C21[1]*lo*12/13,C21[2]*hi*102/103]);
};
pairs21();
replacements21=[964499,228049,4148101,30756529,4493197,719353,407509,159119451701851541511255584463273601];
check21(p)={
 my(W=lift(polrootsmod(A21(x),p)),d=6*prod21*p,N=0,Z=prod21*p/23);
 need21(isprime(p) && prod21%p && ratio21(p)<=ratio21(228049),"replacement");
 for(i=1,#W,
   my(s=lift(chinese(Mod(s21,d/p),Mod(W[i],p))));
   my(a=A21(s+d*x)/Z,b=B21(s+d*x)/23);
   need21(denominator(a)==1 && denominator(b)==1,"integral");
   forprime(q=2,1000,
     my(r=if(q<=3,0,if(d%q==0,1,2*#polrootsmod(A21(x),q))));
     need21(#polrootsmod(a*b,q)==r,"local");N++);
   for(j=1,24,
     my(q=if(j==24,p,marks21[j]));
     need21(poldegree(Mod(a*b,q))==1,"linear");N++));
 print([p,#W,N,ratio21(p)-1])
};
for(i=1,#replacements21,check21(replacements21[i]));
window21(p,r,j0,folder)={
 my(d=6*prod21*p,s=lift(chinese(Mod(s21,d/p),Mod(r,p))),z=d/138);
 my(a=A21(s+d*j0)/z,b=B21(s+d*j0)/23);
 my(ca=read(Str(folder,"/a.cert")),cb=read(Str(folder,"/b.cert")));
 need21(ca[1][1]==a && cb[1][1]==b && primecertisvalid(ca) && primecertisvalid(cb),"archived hit");
 need21(s>10^50,"large starting residue");
 my(J=400000,h=log(27/z),k=log(243/23),total=0.);
 for(j=1,J,
   my(t=8*log(s+d*j));
   total+=1/((t+h)*(t+k)));
 print("j=1..400000 main term ",[p,1.*C21*factor21*ratio21(p)*total])
};
window21(228049,83127,17592,"research/chapter14/rank18");
window21(159119451701851541511255584463273601,51227838736092869335847100726128368,164771,"research/chapter14/rank19");
quit
