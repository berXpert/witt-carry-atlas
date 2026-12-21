// Core Text into a full-resolution premultiplied plate. Design grid 1920 x 1080.
struct Chart {
 vector<pair<int,int>> pts;
 Chart(){
  ifstream file("../ternary/pairs/attainable-pairs.csv");string row;getline(file,row);
  while(getline(file,row)){int d,e;if(sscanf(row.c_str(),"%d,%d",&d,&e)==2)pts.push_back({d,e});}
  assert(pts.size()==903);
 }
};
void titles(void* pixels,int W,int H,float t){
 static Chart chart;
 memset(pixels,0,4ull*W*H);
 auto cs=CGColorSpaceCreateDeviceRGB();
 auto g=CGBitmapContextCreate(pixels,W,H,8,W*4,cs,kCGImageAlphaPremultipliedLast);
 CGColorSpaceRelease(cs);
 CGContextScaleCTM(g,W/1920.,H/1080.);
 using Color=unsigned;
 Color white=0xfff4de,mint=0x52eaff,gold=0xffac41,coral=0xff4435;
 NSString *serif=@"Baskerville",*sans=@"AvenirNext-Medium",*mono=@"Menlo-Bold";
 auto color=[&](Color c,float alpha){
  CGContextSetRGBFillColor(g,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,alpha);
 };
 auto dot=[&](float x,float y,float r,Color c,float alpha=1){
  color(c,alpha);CGContextFillEllipseInRect(g,CGRectMake(x-r,1080-y-r,r*2,r*2));
 };
 auto line=[&](float x,float y,float w,float h,Color c,float alpha=1){
  color(c,alpha);CGContextFillRect(g,CGRectMake(x,1080-y-h,w,h));
 };
 auto text=[&](NSString *s,float x,float y,float size,NSString *family,Color c,float alpha=1,float kern=0){
  auto font=CTFontCreateWithName((__bridge CFStringRef)family,size,nil);
  NSDictionary *attr=@{(__bridge NSString*)kCTFontAttributeName:(__bridge id)font,
   (__bridge NSString*)kCTForegroundColorFromContextAttributeName:@YES,(__bridge NSString*)kCTKernAttributeName:@(kern)};
  auto str=[[NSAttributedString alloc]initWithString:s attributes:attr];
  auto row=CTLineCreateWithAttributedString((__bridge CFAttributedStringRef)str);
  float width=CTLineGetTypographicBounds(row,nil,nil,nil);
  color(c,alpha);CGContextSetTextPosition(g,x-width*.5,1080-y);CTLineDraw(row,g);
  CFRelease(row);CFRelease(font);
 };
 auto fade=[&](float start,float end){return pulse(t,start,start+.55,end-.4,end);};
 auto label=[&](NSString*s,float x,float y,float a){text(s,x,y,27,mono,gold,a,5);};
 if(t<6){
  float u=sm(.46,5.6,t),x=1357-63*u,a=fade(.55,5.86);
  label(@"THE SEARCH FOR 8/7",x,237,a);
  line(x-215*u,284,430*u,2,gold,a*.8);
  text(@"Witt Carry",x,426-14*u,136,serif,white,a);
  text(@"Atlas",x,556-14*u,154,serif,white,a);
 }else if(t<13){
  float a=fade(6,12.98),x=1448;
  label(@"TERNARY WITT ADDITION",x,174,a);
  text(@"Choose a word w using",x,279,53,sans,white,a);
  for(int i=0;i<3;i++){
   float b=fade(6.46+.22*i,12.98);
   text([NSString stringWithFormat:@"%d",i],x+(i-1)*155,453-24*b,126,serif,i==1?gold:mint,b);
  }
  line(x-316,489,632,2,mint,a*.52);
  text(@"Add (t, 0, …) to (1, w, 0).",x,592,56,serif,white,fade(8.09,12.98));
  text(@"Call the last coordinate U(w).",x,689,47,sans,white,fade(9.62,12.98));
 }else if(t<21){
  float x=1417,a=fade(13,20.98);
  label(@"READ THE CARRY",x,134,a);
  text(@"Find the lowest power of t",x,226,52,sans,white,a);
  text(@"with a nonzero coefficient.",x,291,52,sans,white,a);
  float b=fade(14.55,20.98),d=fade(16.32,20.98);
  text(@"d",x-288,466,110,serif,mint,b);
  text(@"in  U(w)",x+37,449,74,serif,white,b);
  line(x-326,532,652,2,white,b*.39);
  text(@"e",x-288,663,110,serif,gold,d);
  text(@"in  U(w0) − U(w)",x+51,656,68,serif,white,d);
  text(@"For e, append a zero and",x,796,48,sans,white,d);
  text(@"measure what changes.",x,856,48,sans,white,d);
 }else if(t<27){
  float x=1484,a=fade(21,26.94),no=fade(22.75,26.94);
  label(@"CAN WE GET  8/7 ?",x,168,a);
  text(@"e / d  =  8 / 7",x,329,96,serif,white,a);
  line(x-268,397,536,2,white,a*.4);
  float shake=22*landing(t,22.42);
  text(@"d = 7",x-163+shake,536,79,serif,mint,a);
  text(@"e = 8",x+163+shake,536,79,serif,gold,a);
  text(@"No word gives this pair.",x,675,51,sans,coral,no);
  text(@"What if we scale it up?",x,800,49,sans,white,fade(24.23,26.94));
 }else if(t<34.5){
  float x=1450,a=fade(27,34.48);
  label(@"SAME RATIO",x,173,a);
  text(@"Scale both numbers.",x,287,69,serif,white,a);
  int n=1+int(clamp((t-28.23f)*2.f,0.f,8.f));
  float settle=landing(t,28.23+(n-1)*.5);
  text([NSString stringWithFormat:@"× %d",n],x,437+settle*17,90,serif,n==9?mint:white,a);
  text([NSString stringWithFormat:@"d = %d",7*n],x-176,590,78,serif,mint,a);
  text([NSString stringWithFormat:@"e = %d",8*n],x+176,590,78,serif,gold,a);
  for(int j=1;j<=9;j++){
   float xx=x+(j-5)*73;
   line(xx-27,686,54,5,white,a*.24);
   if(t>28.23+(j-1)*.5)line(xx-27,680,54,15,j==9?mint:coral,a);
  }
  text(@"First match at nine!",x,822,60,sans,mint,fade(32.25,34.48));
 }else if(t<39.5){
  float x=1463,a=fade(34.5,39.49);
  label(@"THE WORD THAT WORKS",x,182,a);
  for(int j=0;j<8;j++){
   float b=fade(34.56+.095*j,39.49);
   text([@"10220011" substringWithRange:NSMakeRange(j,1)],x+(j-3.5)*81,351+31*(1-b),97,mono,j==0||j==7?gold:white,b);
  }
  line(x-311,427,622,2,gold,a*.54);
  text(@"d = 63",x-164,566,80,serif,mint,fade(35.53,39.49));
  text(@"e = 72",x+164,566,80,serif,gold,fade(35.53,39.49));
  text(@"72 / 63  =  8 / 7",x,754,93,serif,white,fade(36.05,39.49));
 }else{
  float a=sm(39.5,40.3,t),x=1423;
  float left=1100,base=855,sc=2.57;
  line(left,base,637,2,white,a*.48);line(left,base-637,2,637,white,a*.48);
  for(auto [d,e]:chart.pts){
   float b=sm(39.5+(d+e)*.004,40.13+(d+e)*.004,t);
   dot(left+sc*d,base-sc*e,2.92,b>.98?mint:white,b*.84);
  }
  float bx=left+sc*63,by=base-sc*72;
  dot(bx,by,11,gold,a);
  dot(bx,by,12+31*fmodf(t*.71f,1.f),gold,.28*a*(1-fmodf(t*.71f,1.f)));
  text(@"d",1773,base+9,43,serif,mint,a);text(@"e",left,186,43,serif,gold,a);
  text(@"903 pairs with d, e ≤ 243",x,938,40,sans,white,a);
  float b=sm(41,41.81,t);
  label(@"PROVED IN LEAN",548,104,b);
  text(@"Every rational number",548,210,80,serif,white,b);
  text(@"at least 1",548,296,85,serif,gold,b);
  text(@"occurs as e/d for some",548,378,56,sans,white,b);
  text(@"finite ternary word.",548,445,56,sans,white,b);
 }
 CGContextRelease(g);
}
