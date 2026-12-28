read("research/signed/retention/retention.gp");

\\ Each group contains the indices of all B roots of one prime.
marks14=List([[11,4],[23,5],[61,35],[167,62],[349,46]]);
window14(a)={
 my(groups=List(),n=0);
 forprime(c=a,a+399,
   my(R=lift(polrootsmod(B(x),c)));
   if(#R,
     listput(groups,vector(#R,i,#marks14+i));
     for(i=1,#R,listput(marks14,[c,R[i]]));
     n+=#R));
 print([a,a+399,#groups,n]);
 [Vec(groups),n]
};
W14=window14(353);
cols14=apply(w->column(w[1],w[2]),Vec(marks14));
entry14(i,j)=if(i!=j && marks14[i][1]==marks14[j][1],0,obstruct(cols14[i],cols14[j][1]));
M14=Mod(matrix(#cols14,#cols14,i,j,entry14(i,j)),3);
U14=M14[1..2,1..2];
S14=M14-M14[,1..2]*U14^-1*M14[1..2,];
need(S14[3..5,3..5]==0 && matrank(U14)==2,"zero block");
tree14(I,d,skip=[])={
 my(out=matrix(3,7),groups=W14[1],n=#groups-#skip,total=W14[2]);
 for(h=1,#skip,total-=#groups[skip[h]]);
 my(K=matker(vecextract(S14,I,I)));
 need(matsize(K)[2]==d,"initial radical");
 for(j=1,#groups,
   if(sum(h=1,#skip,skip[h]==j),next);
   my(R=groups[j],dd=vector(#R),branches=vector(#R));
   for(i=1,#R,
     my(J=concat(I,[R[i]]),P=concat([1,2],J));
     my(a=vector(#I,h,S14[R[i],I[h]]));
     dd[i]=d+1-2*(a*K!=vector(d));
     need(#P-matrank(vecextract(M14,P,P))==dd[i],"bordered rank");
     if(#skip==2,paths14++);
     branches[i]=if(#skip==2,matrix(3,7,u,v,v==dd[i]+1),tree14(J,dd[i],concat(skip,[j]))));
   my(best=vecmin(dd),ties=sum(i=1,#R,dd[i]==best));
   for(i=1,#R,
     out[1,]+=branches[i][1,]/total;
     out[2,]+=branches[i][2,]/(n*#R);
     if(dd[i]==best,out[3,]+=branches[i][3,]/(n*ties))));
 out
};
run14()={
 my(groups=W14[1]);
 forstep(d=1,3,2,
   paths14=0;
   my(out=tree14(vector(d,i,i+2),d));
   for(i=1,3,need(sum(j=1,7,out[i,j])==1,"mass"));
   need(paths14==324480 && #groups==22 && W14[2]==74,"equal window");
   need(out[,1]==if(d==1,[31135/47212,32713/49280,2482/3465]~,[4218751/7210560,13427/24640,1387/2310]~),"completion rates");
   print([d,paths14,out]))
};
\\ Normalizer of the nonsplit Cartan on F_3[i]. First eight are multiplications.
audit14()={
 my(a=Mod([1,-1;1,1],3),b=Mod([1,0;0,-1],3));
 my(G=vector(16,i,a^((i-1)%8)*b^((i-1)\8)),counts=matrix(2,2));
 need(#Set(G)==16 && a^8==matid(2) && b*a*b==a^3,"torsion group model");
 for(m=1,80,
   my(w=Mod(matrix(2,2,i,j,(m\3^(2*i+j-3))%3),3));
   my(h=(w[1,]!=[0,0])+(w[2,]!=[0,0]),orbit=Set(apply(g->w*g,G)));
   my(stab=select(g->w*g==w,G));
   need(#stab<=2 && #orbit*#stab==16,"weight orbit");
   counts[h,#stab]++;
   for(i=1,2,
     my(v=Mod([1,0]~,3));
     need((w[i,]!=[0,0])==(sum(j=1,16,(w[i,]*G[j]*v)!=0)>0),"inertia detected"));
   if(#stab==2,
     for(j=1,16,
       my(g=G[j],fixed=select(u->u*g==u,orbit));
       \\ Compare coefficients of every dual weight, hence all translations.
       my(plus=vector(#orbit,k,setsearch(fixed,orbit[k])!=0));
       my(minus=if(j==1,plus,-plus));
       my(ind=vector(#orbit,k,if(j==1,sum(l=1,16,w*G[l]==orbit[k]),0)));
       need(ind==plus+minus,"sign decomposition"))));
 need(counts==[0,16;48,16],"weight counts");
 print(counts)
};
audit14();
run14();
quit
