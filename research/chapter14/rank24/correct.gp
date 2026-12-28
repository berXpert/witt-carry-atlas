read("research/signed/retention/retention.gp");
test24(r)={
 if(#r!=14 || r[8]!=4,return());
 my(s=r[2]/r[3],F=concat([11,23],r[4]),P=setminus(r[11],r[4]),Q=setminus(r[13],r[4]));
 need(vecmin(r[12])==1 && vecmax(r[12])==1 && vecmin(r[14])==1 && vecmax(r[14])==1,"simple");
 my(L=concat(P[2..#P],Q[2..#Q]),V=concat(F,L),C=apply(p->column(p,s),V));
 my(M=Mod(matrix(8,8,i,j,obstruct(C[i],C[j][1])),3));
 my(H=M[1..4,1..4]^-1*M[1..4,5..8]);
 my(Z=vector(4,j,C[4+j][1]/prod(i=1,4,C[i][1]^lift(H[i,j]))));
 my(R=Mod(matrix(8,4,i,j,obstruct(C[i],Z[j])),3));
 need(R[1..4,]==0 && R[5..8,]==M[5..8,5..8]-M[5..8,1..4]*H,"lift correction");
 my(T=R[5..8,]);
 for(t=0,15,
   my(D=matdiagonal(vector(4,i,(-1)^bittest(t,i-1))),W=D*T);
   if(W+W~==0,
     my(w=[1,0,-1,-1],v=[0,1,1,2]~,Y=prod(i=1,4,Z[i]^lift(Mod(v[i],3))));
     my(E=Mod(vector(4,i,obstruct(C[i+4],Y))~,3));
     need(E==T*v && w*D*E==w*W*v,"plane test");
     print([r[1],r[2],r[3],lift(w*W*v),lift(W)]);return
   )
 );
 error("row normalization")
};
rows24=readvec("research/chapter14/family22/panel.txt");
for(i=1,#rows24,test24(rows24[i]));
