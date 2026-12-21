// Coordinates in metres. +y up, +z towards the opening camera.
Mat ink={{.013,.032,.054},.36}, iron={{.085,.15,.18},.47},
 brass={{.88,.43,.095},.52}, enamel={{1,.35,.032},.16},
 cream={{.94,.82,.6},.13}, visor={{.003,.012,.021},.08},
 fire={{1,.13,.02},0,4}, ice={{.13,.96,1},0,5},sun={{1,.54,.092},0,5},
 red={{.78,.036,.012},.065};
float landing(float t,float a){float v=max(0.f,t-a);return sinf(17*v)*expf(-5*v);}
V joint(V a,V b,V pole,float len){
 V d=b-a,u=simd_normalize(d);
 return (a+b)*.5f+simd_normalize(pole-u*simd_dot(u,pole))*sqrtf(max(.001f,len*len-.25f*simd_length_squared(d)));
}
void segment(V a,V b,float r,Mat m){
 V d=b-a;
 rod(a,b,r*.66,iron);rod(a+.16f*d,a+.79f*d,r,m);rod(a+.72f*d,a+.8f*d,r*1.025,brass);
 ball(a,r*.88,ink);ball(b,r*.82,ink);
}
float stepX(float s){s=clamp(s,0.f,10.f);return -1.02f+.38f*(s-10);}
Params action(float t){
 float phase=(t-.4f)/.49f,walk=pulse(phase,-.4,.65,9.2,10.1);
 float push1=pulse(t,21.12,22.41,22.78,23.63),push2=pulse(t,27.05,28.21,32.37,33.18);
 float press=push1+push2,down=pulse(t,22.21,22.41,22.78,23.1)+pulse(t,27.97,28.21,32.37,32.64);
 float droop=pulse(t,22.63,23.82,25.4,26.6),anticipate=pulse(t,26.24,26.92,27,27.5);
 float joy=pulse(t,32.28,33.49,34.4,35.7);
 float show=pulse(t,8.35,9.38,10.84,11.93)+pulse(t,13.78,15.15,19.36,20.78)+pulse(t,35.2,36.36,38.4,39.7);
 float lookUp=sm(39,41.9,t);
 float fail=pulse(t,22.41,22.56,26.45,27.48);
 float jump=ramp(33.03,33.74,t),lift=1.28f*jump*(1-jump);
 float squat=pulse(t,32.45,32.96,32.96,33.13)+pulse(t,33.61,33.8,33.82,34.22);
 float ratchet=0;
 for(int i=0;i<9;i++)ratchet+=landing(t,28.22+.5*i);
 float yaw=.46f+.89f*walk+.63f*press+.03f*show+.53f*lookUp;
 float lean=.09f*walk+.19f*press+.28f*droop-.16f*anticipate-.16f*joy+.04f*sinf(t*1.7);
 float bob=.012f*sinf(t*3.2)-.046f*walk*cosf(phase*2*PI)-.12f*down-.095f*droop-.19f*squat-.043f*ratchet;
 V root={stepX(phase)+.145f*press-.065f*anticipate,.72f+bob+lift,.042f*sinf(phase*PI)*walk};
 Q body=ry(yaw)*rx(lean)*rz(.06*walk*sinf(phase*PI)+.05*sinf(2*t));
 auto B=[&](float x,float y,float z){return root+rot(body,V{x,y,z});};
 for(int j=0;j<2;j++){
  int side=2*j-1;
  float swing=clamp(phase-j,0.f,10.f-j),cycle=floorf(swing/2)*2+j, u=ramp(0,1,swing-cycle+j);
  float forward=sm(0,1,u),hx=stepX(cycle-1)+forward*(stepX(cycle+1)-stepX(cycle-1))+.19f*sm(8,9,phase)*(1-side);
  float arc=sinf(PI*u);
  V foot=V{hx,.112f+.16f*arc+lift,0}+rot(ry(yaw),V{side*.181f,0,.04f+.12f*jump*(1-jump)*side});
  Q fq=ry(yaw+side*.12f)*rx(.38f*sinf(u*PI*2)*arc+lift);
  V ankle=foot+rot(fq,V{0,.069f,-.05f}),hip=B(.145f*side,0,0);
  V knee=joint(hip,ankle,rot(body,Z+.22f*side*X),.31);
  segment(hip,knee,.081,iron);segment(knee,ankle,.098,cream);ball(knee,.102,brass);
  shape(foot-.036f*Y,V{.158,.075,.246},ink,fq);
  shape(foot+.018f*Y,V{.155,.122,.239},enamel,fq);
  shape(foot+rot(fq,V{0,.025f,.146f}),V{.135,.086,.106},cream,fq);
 }
 shape(B(0,.025,0),V{.251,.147,.2},ink,body);
 rod(B(0,.05,0),B(0,.3,0),.156,iron);
 for(int j=0;j<3;j++)rod(B(0,.09+.044*j,0),B(0,.108+.044*j,0),.18,brass);
 shape(B(0,.34,0),V{.323,.306,.26},enamel,body);
 shape(B(0,.34,-.234),V{.262,.251,.14},iron,body);
 for(int j=-1;j<=1;j+=2){
  rod(B(.195*j,.17,-.25),B(.195*j,.49,-.25),.072,brass);
  ball(B(.195*j,.49,-.25),.068,cream);
 }
 for(int j=0;j<4;j++){
  Mat ms[]={ink,brass,visor,ice};float r[]={.137,.117,.092,.055};
  rod(B(0,.34,.22+.018*j),B(0,.34,.24+.018*j),r[j],ms[j]);
 }
 rod(B(0,.52,0),B(0,.81,0),.13,iron);
 // Scarf knot and two tails, with a travelling wave and delayed lift.
 shape(B(0,.604,0),V{.303,.102,.279},red,body);
 shape(B(0,.667,0),V{.275,.069,.242},red,body);
 V knot=B(-.154,.605,-.166);ball(knot,.108,red);
 for(int k=0;k<2;k++){
  V p=knot;
  for(int j=1;j<=14;j++){
   float u=j/14.f;
   V end=knot+V{-u*(.55f+.32f*walk-.16f*k),u*(.115f*sinf(4*t-6*u+k)-.29f+.33f*walk+.17f*k-.45f*lift),-.17f*u};
   V d=end-p;
   shape((end+p)*.5f,V{simd_length(d)*.84f,.062f-.016f*k,.031f},j==12?enamel:red,rz(atan2f(d.y,d.x)));p=end;
  }
 }
 float glance=pulse(t,5.07,6.74,8.2,9.44)+pulse(t,24,24.72,25.45,26.15)+pulse(t,33.48,34.73,35.18,36.07)+sm(44,45.83,t);
 float tilt=.17f*down+.16f*press+.46f*droop-.28f*joy-.19f*show-.42f*lookUp-.11f*sinf(1.64*t)+.13f*landing(t,22.41)+.117f*ratchet;
 Q head=ry(.7+.43*walk-.55*glance+.32*press+.14*lookUp+.14*sinf(t*2.3))*rx(tilt)*rz(.08*sinf(t*1.82)+.23*glance-.16*droop);
 V neck=B(0,.786,0),headPos=neck+rot(head,Y*.157f);
 auto H=[&](float x,float y,float z){return headPos+rot(head,V{x,y,z});};
 shape(headPos,V{.53,.423,.431},enamel,head);
 shape(H(0,-.018,.115),V{.514,.392,.378},cream,head);
 shape(H(0,-.018,.185),V{.481,.355,.347},brass,head);
 shape(H(0,-.018,.216),V{.469,.344,.338},visor,head);
 float blink=1;
 for(float at:{2.2f,5.58f,7.74f,12.6f,16.7f,21.48f,22.55f,24.15f,24.47f,26.25f,28.23f,32.44f,33.78f,38.8f,42.7f,45.52f})
   blink-=.91f*pulse(t,at-.085,at,at+.038,at+.14);
 for(int side:{-1,1}){
  for(int j=0;j<4;j++){
   Mat ms[]={ink,brass,iron,cream};float r[]={.184,.155,.119,.078};
   rod(H(side*(.461+.04*j),0,0),H(side*(.506+.04*j),0,0),r[j],ms[j]);
  }
  shape(H(.176*side,-.008,.528),V{.047,.101f*blink,.024},fail>.5?sun:ice,head*ry(side*.28)*rz(side*.24*droop));
  for(int j=0;j<3;j++)ball(H(side*(.211+.027*j),-.133,.489-.014*j),.011,brass);
  V shoulder=B(side*.314,.436,0);
  ball(shoulder,.128,iron);
  V hand=B(side*.425,-.064-.08*walk,.108+.432*side*sinf(phase*PI)*walk);
  hand+=Y*(.035f*sinf(t*3.2f+side)+.05f*droop);
  V raised=B(side*.61,side==1?.65:.29,side==1?.47:.25);
  hand+=(raised-hand)*show;
  hand+=(B(side*.621,.917,.133)-hand)*joy;
  hand+=(B(side*.42,.52,.205)-hand)*anticipate;
  V button={-.038f,1.125f-.119f*down,-side*.159f};
  hand+=(button-hand)*press;
  V elbow=joint(shoulder,hand,rot(body,V{.34f*side,-1,-.42}),.327);
  segment(shoulder,elbow,.077,brass);segment(elbow,hand,.103,cream);
  ball(elbow,.097,iron);ball(hand,.124,ink);
  V ahead=simd_normalize(hand-elbow),across=simd_normalize(simd_cross(ahead,rot(body,X)));
  for(int j=-1;j<=1;j++){
   V f=hand+across*(j*.063f)+ahead*.083f;
   shape(f,V{.057,.044,.084},enamel,simd_quaternion(Z,ahead));
  }
 }
 V a=H(-.27,.334,-.043),tip=a+rot(head*rz(.25+.16*sinf(4*t)+.29*landing(t,22.42)+.3*walk*sinf(PI*phase)),Y*.334f);
 ball(a,.076,iron);rod(a,tip,.019,brass);ball(tip,.055,fail>.5?fire:sun);

 // Brass reader with a sprung plunger.
 V origin={.085,0,0};
 auto disk=[&](float y,float h,float r,Mat m){rod(origin+y*Y,origin+(y+h)*Y,r,m);};
 Mat lamp=fail>.5?fire:down>.5?sun:ice;
 disk(0,.075,.47,ink);disk(.075,.042,.445,brass);disk(.117,.069,.378,iron);
 disk(.186,.59,.227,ink);
 for(int k=0;k<24;k++){
  float a=k*PI/12;V p=origin+V{.224f*sinf(a),0,.224f*cosf(a)};
  rod(p+.221f*Y,p+.697f*Y,.014,k%3==0?lamp:brass);
 }
 disk(.705,.05,.304,brass);disk(.755,.06,.368,iron);disk(.815,.018,.366,lamp);
 disk(.833,.03,.392,brass);disk(.863,.109,.194,iron);
 disk(.942-.119*down,.057,.316,enamel);disk(.999-.119*down,.013,.26,lamp);

 // Traces from the reader. Each failed test loses altitude.
 auto mote=[&](float start,int j,int n,float lifetime,bool success){
  float u=(t-start)/lifetime;
  if(u<=.002||u>=.998)return;
  float size=(.009+.008*(j%3))*sinf(PI*u);
  float spin=2*PI*j/n +u*(success?5.1f:1.4f);
  float r=.11+u*(success?.64:.42);
  float y=success?u*(1.22+.19*(j%5)):(1.87*u-2.35*u*u)*(.71+.26*(j%4));
  V at=origin+V{r*sinf(spin),.982f+y,r*cosf(spin)};
  ball(at,size,success?(j%3?sun:ice):fire);
 };
 for(int j=0;j<31;j++){
  mote(22.4+j*.008,j,31,1.12,false);
  mote(32.23+j*.014,j,31,2.03,true);
  mote(39.52+j*.048,j,31,2.76,true);
 }
 for(int k=0;k<8;k++)for(int j=0;j<6;j++)mote(28.23+k*.5+j*.014,j,6,.49,false);
 for(int j=0;j<23;j++){
  float cycle=fmodf(t*.62f+j*.317f,1.f),spin=j*6.95f+cycle*5;
  float v=pulse(t,6.4,8,20.58,21.75)+pulse(t,34.25,35.2,39.75,40.5);
  if(v>.02)ball(origin+V{.204f*sinf(spin),1.032f+cycle*.74f,.204f*cosf(spin)},.014f*v*sinf(PI*cycle)+.0001f,j%3?ice:sun);
 }
 // Lamps around the edge of the observatory.
 for(int k=0;k<42;k++){
  float a=k*PI/41;
  V p={8.41f*cosf(a),0,-8.41f*sinf(a)};
  float h=k%6==0?.72f:.143f;
  rod(p,p+Y*h,.055,brass);ball(p+Y*h,.054,k%6?sun:ice);
 }
 float shake=.011f*ratchet+.045f*(landing(t,22.43)+landing(t,28.22)+landing(t,33.77));
 float x=0,y=1.27,dist=5.04,ang=.03,pitch=.05,span=.636;
 if(t<6){
  float u=sm(-1,6.54,t);
  x=stepX(phase-.26f)+1.29f-.26f*u;y=1.06+.23*u;ang=.54-.47*u;dist=6.98-2.02*u;pitch=-.092+.13*u;
 }else if(t<13){
  float u=sm(5.1,14,t);x=-.36+.05*u;y=1.57+.14*u;dist=2.74-.35*u;ang=.41-.32*u;pitch=.072-.19*u;
 }else if(t<21){
  float u=sm(12,22,t);x=.25-.12*u;y=1.28;dist=5.4-.71*u;ang=-.24+.32*u;pitch=.21-.17*u;
 }else if(t<27){
  float u=sm(20.5,23.55,t),v=sm(23.18,27.78,t);
  x=-.12+.04*v;y=1.37-.145*u+.26*v;dist=4.15-.49*u-.32*v;ang=.22-.41*u+.4*v;pitch=.274-.24*v;
 }else if(t<34.5){
  float u=sm(26.8,31.94,t),v=sm(31.74,34.93,t);
  x=.22-.15*u+.08*v;y=1.21-.14*u+.32*v;dist=5.28-1.42*u+1.53*v;ang=-.34+.68*u-.24*v;pitch=-.04+.22*u-.26*v;
 }else if(t<39.5){
  float u=sm(33.38,40.67,t);
  x=.175;y=1.28;dist=4.88-.46*u;ang=.26-.22*u;pitch=.021;
 }else{
  float u=sm(39,48.5,t);
  x=.62+.77*u;y=2.04+.58*u;dist=6.76+2.43*u;ang=-.22+.37*u;pitch=.17-.31*u;
 }
 V target={x,y+.016f*sinf(t*1.65)+shake,0};
 V dir=rot(ry(ang)*rx(-pitch),-Z),right=simd_normalize(simd_cross(dir,Y));
 return {target-dir*dist,dir,right*span,simd_cross(right,dir)*span,{},{fail,.16f+.49f*down+.65f*sm(32.2,32.6,t),0,0}};
}
