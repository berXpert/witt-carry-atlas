read("research/signed/retention/retention.gp");

\\ Each group contains the indices of all B roots of one prime.
marks13=List([[11,4],[23,5],[61,35],[167,62],[349,46]]);
window13(a)={
 my(groups=List(),n=0);
 forprime(c=a,a+749,
   my(R=lift(polrootsmod(B(x),c)));
   if(#R,
     listput(groups,vector(#R,i,#marks13+i));
     for(i=1,#R,listput(marks13,[c,R[i]]));
     n+=#R));
 print([a,a+749,#groups,n]);
 [Vec(groups),n]
};
W13=window13(353);
cols13=apply(w->column(w[1],w[2]),Vec(marks13));
entry13(i,j)=if(i!=j && marks13[i][1]==marks13[j][1],0,obstruct(cols13[i],cols13[j][1]));
M13=Mod(matrix(#cols13,#cols13,i,j,entry13(i,j)),3);
U13=M13[1..2,1..2];
S13=M13-M13[,1..2]*U13^-1*M13[1..2,];
need(S13[3..5,3..5]==0 && matrank(U13)==2,"zero block");
tree13(I,d,skip=0)={
 my(out=matrix(3,5),groups=W13[1],n=#groups,total=W13[2]);
 if(skip,n--;total-=#groups[skip]);
 my(K=matker(vecextract(S13,I,I)));
 need(matsize(K)[2]==d,"initial radical");
 for(j=1,#groups,
   if(j==skip,next);
   my(R=groups[j],dd=vector(#R),branches=vector(#R));
   for(i=1,#R,
     my(J=concat(I,[R[i]]),P=concat([1,2],J));
     my(a=vector(#I,h,S13[R[i],I[h]]));
     dd[i]=d+1-2*(a*K!=vector(d));
     need(#P-matrank(vecextract(M13,P,P))==dd[i],"bordered rank");
     branches[i]=if(skip,matrix(3,5,u,v,v==dd[i]+1),tree13(J,dd[i],j)));
   my(best=vecmin(dd),ties=sum(i=1,#R,dd[i]==best));
   for(i=1,#R,
     out[1,]+=branches[i][1,]/total;
     out[2,]+=branches[i][2,]/(n*#R);
     if(dd[i]==best,out[3,]+=branches[i][3,]/(n*ties))));
 out
};
run13()={
 my(groups=W13[1]);
 print(sum(i=1,#groups,#groups[i]*(W13[2]-#groups[i])));
 for(d=1,2,
   my(out=tree13(vector(d,i,i+2),d));
   for(i=1,3,need(sum(j=1,5,out[i,j])==1,"mass"));
   need(if(d==1,out[,4]==[3943/198240,13/1008,1/140]~,out[,1]==[20311/33040,151/240,73/105]~),"equal window");
   print([d,out]))
};
run13();
quit
