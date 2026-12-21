#include <metal_stdlib>
using namespace metal;
struct Shape{float3 center,u,v,w,base;float4 attr;};
struct Node{float3 lo,hi;int4 info;};
struct Params{float3 eye,dir,right,up;float4 screen,light;};
struct Ray{float3 o,d;};
struct Hit{float t;int id;float3 n;};
float hash(uint x){
 x ^= x >> 16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;x^=x>>16;
 return float(x)*2.3283064365e-10;
}
float noise(float2 p){
 int2 q=int2(floor(p));uint i=uint(q.x+q.y*7919);
 float2 u=smoothstep(0.f,1.f,fract(p));
 return mix(mix(hash(i),hash(i+1),u.x),mix(hash(i+7919),hash(i+7920),u.x),u.y);
}
float3 sky(float3 d){
 float2 uv=d.xy/max(.3f,-d.z);
 float a=0,f=.57;
 float2 p=uv*3;
 for(int i=0;i<5;i++){a+=noise(p)*f;p=2.11f*float2(.8*p.x-.6*p.y,.6*p.x+.8*p.y);f*=.5;}
 float band=exp(-abs(uv.y+.25*uv.x-.12+a*.22)*6);
 float3 bg=float3(.004,.009,.028)+float3(.016,.132,.21)*(a*a*1.4+band*(a+.12));
 bg+=float3(.74,.26,.069)*powr(saturate(dot(d,normalize(float3(-.59,.036,-1)))),30.f)*(.3+a);
 for(int k=0;k<2;k++){
  float2 g=uv*(k?113.f:41.f);int2 j=int2(floor(g));
  uint id=j.x+j.y*9311;
  float h=hash(id);
  float2 v=fract(g)-(.16+.68*float2(hash(id+747),hash(id-321)));
  if(h>.91)bg+=(.3+hash(id+523)*2)*exp(-dot(v,v)*(k?110:480))*mix(float3(.4,.7,1),float3(1,.65,.28),hash(id-77));
 }
 return bg*.51;
}
Hit cast(Ray r,device const Shape *s,device const Node *b,int count,float limit,bool shadow){
 Hit h={limit,-1,float3(0)};
 if(r.d.y<-.0001){
  float t=-r.o.y/r.d.y;
  if(t>0&&t<h.t&&length((r.o+r.d*t).xz)<9){h={t,-2,float3(0,1,0)};if(shadow)return h;}
 }
 float3 inv=1/(r.d+1.e-12f);
 for(int k=0;k<count;){
  Node a=b[k];float3 m=(a.lo-r.o)*inv,M=(a.hi-r.o)*inv;
  if(max(0.f,max3(min(m,M).x,min(m,M).y,min(m,M).z))>min(h.t,min3(max(m,M).x,max(m,M).y,max(m,M).z))){k=a.info.z;continue;}
  k++;
  for(int i=a.info.x;i<a.info.y;i++){
   Shape g=s[i];float3 z=r.o-g.center;
   float3 p=float3(dot(z,g.u),dot(z,g.v),dot(z,g.w));
   float3 d=float3(dot(r.d,g.u),dot(r.d,g.v),dot(r.d,g.w));
   bool cyl=g.attr.z>0;
   float A=cyl?dot(d.xz,d.xz):dot(d,d),B=cyl?dot(p.xz,d.xz):dot(p,d);
   float C=(cyl?dot(p.xz,p.xz):dot(p,p))-1;
   float disc=B*B-A*C;
   if(disc<0)continue;
   float t=(-B-sqrt(disc))/A;
   bool cap=false;
   if(cyl){
    float y=(-sign(d.y)-p.y)/d.y;
    if(y>t){t=y;cap=true;}
    if(t>(-B+sqrt(disc))/A||t>(sign(d.y)-p.y)/d.y)continue;
   }
   if(t>.0003&&t<h.t){
    h.t=t;h.id=i;if(shadow)return h;
    float3 n=p+t*d;
    h.n=normalize(cap?-sign(d.y)*g.v:n.x*g.u+(cyl?0.f:n.y)*g.v+n.z*g.w);
   }
  }
 }
 return h;
}
float3 sphere(float u,float v){
 float a=u*6.2831853f;float z=v*2-1;
 return float3(sqrt(1-z*z)*float2(cos(a),sin(a)),z);
}
float3 env(float3 d){
 return float3(.075,.135,.22)*(.48+.52*d.y)
  +float3(2.6,1.45,.56)*powr(saturate(dot(d,normalize(float3(-1,.55,-.4)))),10.f)
  +float3(.4,1.25,1.8)*powr(saturate(dot(d,normalize(float3(1,.55,-1)))),14.f)
  +float3(.8,.99,1.25)*smoothstep(.92f,.97f,d.y);
}
float3 deck(float3 p,float pixel){
 float2 q=p.xz;float a=atan2(q.y,q.x);float r=length(q);
 float tick=abs(fract(a*57.29578f+.5)-.5)*max(.01f,r)*.01745;
 float ring=abs(fract(r*.8+.5)-.5);
 float line=1-smoothstep(.002f,.003f+pixel,ring);
 line+=step(ring,.08f)*(1-smoothstep(.001f,.002f+pixel,tick))*step(1.f,r);
 float gr=noise(q*float2(38,640))*.7+noise(q*13)*.3;
 return mix(float3(.009,.024,.045)*(.76+gr*.5),float3(.61,.31,.098),saturate(line)*(.45+.4*gr));
}
kernel void trace(constant Params& c [[buffer(0)]],device const Shape *s [[buffer(1)]],device const Node *b [[buffer(2)]],device half4 *beauty [[buffer(3)]],device half4 *indirect [[buffer(4)]],device half4 *guide [[buffer(5)]],uint2 xy [[thread_position_in_grid]]){
 uint i=xy.x+xy.y*uint(c.screen.x);
 float2 uv=(float2(xy)+.5-c.screen.xy*.5)/c.screen.y;
 Ray ray={c.eye,normalize(c.dir+c.right*uv.x-c.up*uv.y)};
 int count=int(c.screen.w);
 Hit h=cast(ray,s,b,count,100.f,false);
 float3 base=0,light=0;
 guide[i]=half4(half3(h.n),half(h.id));
 if(h.id==-1){beauty[i]=half4(half3(sky(ray.d)),0);indirect[i]=0;return;}
 Hit first=h;Ray primary=ray;
 const int samples=3;
 float2 seed=fract(float2(dot(float2(xy),float2(.754878,.5698403)),dot(float2(xy),float2(.34956,.18381))));
 for(int j=0;j<samples;j++){
 float2 rnd=fract(seed+float(j)*float2(.61803,.41421));
 ray=primary; h=first;
 float3 through=1;
 for(int bounce=0;bounce<2;bounce++){
  float3 p=ray.o+h.t*ray.d,n=h.n;
  float3 albedo;
  float shine,glow;
  if(h.id==-2){
   albedo=deck(p,h.t*.61/c.screen.y);shine=.075;glow=0;
  }else{
   Shape obj=s[h.id];albedo=obj.base;shine=obj.attr.x;glow=obj.attr.y;
  }
  float3 refl=reflect(ray.d,n);
  float spec=shine+(1-shine)*powr(saturate(1+dot(n,ray.d)),4.f)*.57;
  float3 key=normalize(float3(-.64,.92,.55)),lamp=float3(.05,1.12,.2)-p;
  float3 accent=mix(float3(.08,.76,1),float3(1,.076,.015),c.light.x)*c.light.y;
  float3 fill=accent*saturate(dot(n,normalize(lamp)))/(.19+dot(lamp,lamp));
  float3 fixedLight=albedo*(glow+fill+float3(.115,.19,.29)*(.54+.46*n.y))
    +spec*env(refl)*mix(float3(1),albedo,shine)
    +float3(1,.81,.57)*powr(saturate(dot(refl,key)),85.f)*spec*2.8;
  if(glow>0)fixedLight=albedo*glow;
  if(!bounce)base=fixedLight;else light+=through*fixedLight;
  if(glow>0)break;
  float3 l=normalize(key+.155f*sphere(fract(rnd.x*3.0),rnd.y));
  float3 o=p+n*.0007f;
  if(dot(n,l)>0&&cast({o,l},s,b,count,12,true).id==-1)
    light+=through*albedo*float3(1.6,1.23,.89)*dot(n,l);
  if(bounce)break;
  // Sample the glossy and diffuse lobes, then follow the second vertex to a light.
  float3 v=sphere(rnd.x,rnd.y);
  float prob=clamp(spec,.12f,.76f);
  if(fract(52.982f*fract(dot(float2(xy),float2(.06711056,.00583715)))+j*.33333f)<prob){
   ray={o,normalize(refl+v*(h.id==-2?.028f:.068f))};through=spec*mix(float3(1),albedo,shine)/prob;
  }else{
   ray={o,normalize(n+v)};through=albedo*(1-spec)/(1-prob)*.64f;
  }
  if(dot(ray.d,n)<0)break;
  h=cast(ray,s,b,count,100,false);
  if(h.id==-1){light+=through*(ray.d.y>0?float3(.14,.21,.32):float3(.012,.032,.05));break;}
 }
 }
 light/=float(samples);
 beauty[i]=half4(half3(base),0);indirect[i]=half4(half3(min(light,4.f)),0);
}
kernel void develop(constant Params& c [[buffer(0)]],device half4 *beauty [[buffer(3)]],device half4 *indirect [[buffer(4)]],device half4 *guide [[buffer(5)]],device half4 *out [[buffer(6)]],device uchar4 *type [[buffer(7)]],uint2 xy [[thread_position_in_grid]]){
 int w=int(c.screen.x),i=int(xy.x)+int(xy.y)*w;
 half4 g=guide[i];float3 rgb=float3(beauty[i].xyz);
 if(g.w!=-1){
  float3 sum=0;float wt=0;
  for(int y=-3;y<=3;y++)for(int x=-3;x<=3;x++){
   int j=clamp(i+x+y*w,0,w*int(c.screen.y)-1);
   half4 f=guide[j];float a=g.w==f.w?saturate((float(dot(g.xyz,f.xyz))-.87)*8)*float(20-x*x-y*y):0;
   wt+=a;sum+=a*float3(indirect[j].xyz);
  }
  rgb+=sum/max(wt,.01f);
 }
 float t=c.screen.z;
 float2 uv=float2(xy)/c.screen.xy;
 float amount=smoothstep(.443f,.623f,uv.x);
 if(t<6)amount*=.62;
 if(t>=39.5)amount=max(amount,smoothstep(39.5f,41.f,t)*(1-smoothstep(.424f,.61f,uv.y)));
 rgb*=1-.927*amount;
 float4 ink=float4(type[i])/255;
 rgb=rgb*(1-ink.w)+2.15*ink.xyz*ink.xyz/max(.01f,ink.w);
 out[i]=half4(half3(rgb),1);
}
kernel void finish(constant Params& c [[buffer(0)]],device half4 *src [[buffer(6)]],device uchar4 *out [[buffer(8)]],uint2 xy [[thread_position_in_grid]]){
 int w=int(c.screen.x),h=int(c.screen.y),i=xy.x+xy.y*w;
 float3 rgb=float3(src[i].xyz),gl=0;
 for(int k=0;k<32;k++){
  float a=2.399963*k+hash(i)*6.28;
  int2 q=clamp(int2(xy)+int2(float2(cos(a),sin(a))*(k*k*.000041f*w)),int2(0),int2(w-1,h-1));
  gl+=max(float3(0),float3(src[q.x+q.y*w].xyz)-.75);
 }
 float2 uv=(float2(xy)+.5)/c.screen.xy-.5;
 rgb=(rgb+.007*gl)*(.84-dot(uv,uv)*.82);
 rgb=max(float3(0),rgb-.007);
 rgb=rgb*(2.51*rgb+.03)/(rgb*(2.43*rgb+.59)+.14);
 float t=c.screen.z;
 rgb=sqrt(saturate(rgb))+(hash(i+uint(t*24)*617)-.5)*.012;
 rgb*=smoothstep(0.f,1.15f,t)*(1-smoothstep(46.4f,47.96f,t));
 out[i]=uchar4(uchar3(saturate(rgb.bgr)*255),255);
}
