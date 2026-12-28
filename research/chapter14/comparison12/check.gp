read("research/signed/retention/retention.gp");

\\ Each group contains the indices of all B roots of one prime.
marks12=List([[11,4],[23,5],[61,35],[167,62],[349,46]]);
window12(a)={
 my(groups=List(),n=0);
 forprime(c=a,a+249,
   my(R=lift(polrootsmod(B(x),c)));
   if(#R,
     listput(groups,vector(#R,i,#marks12+i));
     for(i=1,#R,listput(marks12,[c,R[i]]));
     n+=#R));
 print([a,a+249,#groups,n]);
 [Vec(groups),n]
};
windows12=vector(3,i,window12(353+250*(i-1)));
cols12=apply(w->column(w[1],w[2]),Vec(marks12));
entry12(i,j)=if(i!=j && marks12[i][1]==marks12[j][1],0,obstruct(cols12[i],cols12[j][1]));
M12=Mod(matrix(#cols12,#cols12,i,j,entry12(i,j)),3);
U12=M12[1..2,1..2];
S12=M12-M12[,1..2]*U12^-1*M12[1..2,];
need(S12[3..5,3..5]==0 && matrank(U12)==2,"zero block");

\\ Return rows for uniform pairs, uniform prime then root, and greedy prime.
tree12(I,d,t)={
 my(out=matrix(3,7));
 if(t>3,for(i=1,3,out[i,d+1]=1);return(out));
 my(groups=windows12[t][1],total=windows12[t][2]);
 my(K=matker(vecextract(S12,I,I)));
 need(matsize(K)[2]==d,"initial radical");
 for(j=1,#groups,
   my(R=groups[j],dd=vector(#R),branches=vector(#R));
   for(i=1,#R,
     my(J=concat(I,[R[i]]),P=concat([1,2],J));
     my(a=vector(#I,h,S12[R[i],I[h]]));
     dd[i]=d+1-2*(a*K!=vector(d));
     need(#P-matrank(vecextract(M12,P,P))==dd[i],"bordered rank");
     branches[i]=tree12(J,dd[i],t+1));
   my(best=vecmin(dd),ties=sum(i=1,#R,dd[i]==best));
   for(i=1,#R,
     out[1,]+=branches[i][1,]/total;
     out[2,]+=branches[i][2,]/(#groups*#R);
     if(dd[i]==best,out[3,]+=branches[i][3,]/(#groups*ties))));
 out
};
law12(d,t,greedy,n=7)={
 if(!t,return(vector(n,i,i==d+1)));
 my(u=3^-d);
 if(greedy,u=(4*u+u^2)/5);
 my(v=u*law12(d+1,t-1,greedy,n));
 if(d,v+=(1-u)*law12(d-1,t-1,greedy,n));
 v
};
\\ Count borders independently via rectangular rank and alternating orbits.
frames12(n,r)=prod(i=0,r-1,3^n-3^i);
choose12(n,r)=frames12(n,r)/frames12(r,r);
count12(d,t)={
 my(v=vector(d+t+1));
 for(r=0,min(d,t),
   my(m=t-r,p=choose12(d,r)*frames12(t,r)/3^(d*t));
   for(h=0,m\2,
     my(sp=prod(i=1,h,(3^(2*i)-1)*3^(2*i-1)));
     my(a=choose12(m,2*h)*frames12(2*h,2*h)/sp);
     v[d-r+m-2*h+1]+=p*a/3^(m*(m-1)/2)));
 v
};
audit12()={
 for(d=0,6,for(t=0,6,
   my(n=d+t+1,v=count12(d,t));
   need(sum(i=1,n,v[i])==1 && v==law12(d,t,0,n),"orbit formula")));
 print("49 border laws checked")
};
audit12();
run12(d)={
 my(out=tree12(vector(d,i,i+2),d,1));
 for(i=1,3,need(sum(j=1,7,out[i,j])==1,"mass"));
 need(out[,1]==if(d==1,[1721/2584,1469/2200,2809/3960]~,[4729/7752,7439/13200,1607/2640]~),"finite completions");
 print([d,out]);
 print([law12(d,3,0),law12(d,3,1)])
};
run12(1);
run12(3);
quit
