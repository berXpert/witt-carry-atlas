#import <Metal/Metal.h>
#import <CoreText/CoreText.h>
#include <simd/simd.h>
#include <vector>
#include <algorithm>
#include <cmath>
#include <fstream>
#include <sstream>
using namespace std;
using V=simd_float3;
using Q=simd_quatf;
Q operator*(Q a,Q b){return simd_mul(a,b);}
using F=simd_float4;
constexpr float PI=M_PI;
V X={1,0,0},Y={0,1,0},Z={0,0,1};
Q rx(float a){return simd_quaternion(a,X);}
Q ry(float a){return simd_quaternion(a,Y);}
Q rz(float a){return simd_quaternion(a,Z);}
V rot(Q q,V v){return simd_act(q,v);}
float ramp(float a,float b,float t){return clamp((t-a)/(b-a),0.f,1.f);}
float sm(float a,float b,float t){float x=ramp(a,b,t);return x*x*(3-2*x);}
float pulse(float t,float a,float b,float c,float d){return sm(a,b,t)-sm(c,d,t);}
struct Shape{V center,u,v,w,base; F attr;};
struct Node{V lo,hi;simd_int4 info;};
struct Params{V eye,dir,right,up;F screen,light;};
struct Mat{V c;float shine=.1, glow=0;};
vector<Shape> shapes;
vector<Node> nodes;
void shape(V p,V size,Mat m,Q q=ry(0),float kind=0){
 shapes.push_back({p,rot(q,X)/size.x,rot(q,Y)/size.y,rot(q,Z)/size.z,m.c,{m.shine,m.glow,kind,0}});
}
void ball(V p,float r,Mat m){shape(p,V{r,r,r},m);}
void rod(V a,V b,float r,Mat m){
 V d=b-a; float h=simd_length(d)*.5f;
 if(h>.0001)shape((a+b)*.5f,V{r,h,r},m,simd_quaternion(Y,simd_normalize(d)),1);
}
int build(int l,int r){
 V lo=V{1,1,1}*1000.f,hi=-lo;
 for(int i=l;i<r;i++){
  auto s=shapes[i];
  V u=s.u/simd_length_squared(s.u),v=s.v/simd_length_squared(s.v),w=s.w/simd_length_squared(s.w);
  V e=(s.attr.z>0?simd::sqrt(u*u+w*w)+simd_abs(v):simd::sqrt(u*u+v*v+w*w))+.0001f;
  lo=simd_min(lo,s.center-e); hi=simd_max(hi,s.center+e);
 }
 int idx=nodes.size();nodes.push_back({lo,hi,{l,r,0,0}});
 if(r-l>2){
  V a=hi-lo;int k=a.x>a.y?0:1;if(a.z>a[k])k=2;
  int mid=(l+r)/2;
  nth_element(shapes.begin()+l,shapes.begin()+mid,shapes.begin()+r,[=](auto& a,auto& b){return a.center[k]<b.center[k];});
  build(l,mid);build(mid,r);nodes[idx].info.y=l;
 }
 nodes[idx].info.z=nodes.size();return idx;
}
#include "action.hpp"
#include "titles.hpp"

int main(int argc,char**argv){@autoreleasepool{
 if(argc!=5){fprintf(stderr,"atlas width firstFrame endExclusive stride > frames.bgra\n");return 2;}
 int W=atoi(argv[1]),H=W*9/16,n=W*H;
 auto dev=MTLCreateSystemDefaultDevice();
 if(![dev supportsFamily:MTLGPUFamilyMetal4])abort();
 auto queue=[dev newMTL4CommandQueue];
 NSError *err=nil;
 auto compiler=[dev newCompilerWithDescriptor:[MTL4CompilerDescriptor new] error:&err];
 auto ld=[MTL4LibraryDescriptor new];
 ld.source=[NSString stringWithContentsOfFile:@"lens.metal" encoding:NSUTF8StringEncoding error:&err];
 auto lib=[compiler newLibraryWithDescriptor:ld error:&err];
 if(!lib){NSLog(@"%@",err);return 1;}
 id<MTLComputePipelineState> ps[3];
 int pass=0;
 for(NSString *name in @[@"trace",@"develop",@"finish"]){
  auto f=[MTL4LibraryFunctionDescriptor new];f.library=lib; f.name=name;
  auto pd=[MTL4ComputePipelineDescriptor new];pd.computeFunctionDescriptor=f;
  ps[pass]=[compiler newComputePipelineStateWithDescriptor:pd compilerTaskOptions:nil error:&err];
  if(!ps[pass++]){NSLog(@"%@",err);return 1;}
 }
 auto res=[dev newResidencySetWithDescriptor:[MTLResidencySetDescriptor new] error:&err];
 auto ad=[MTL4ArgumentTableDescriptor new];ad.maxBufferBindCount=9;
 auto table=[dev newArgumentTableWithDescriptor:ad error:&err];
 id<MTLBuffer> __strong buffers[9] __attribute__((objc_precise_lifetime));
 size_t sizes[]={sizeof(Params),sizeof(Shape)*2048,sizeof(Node)*4096,8ull*n,8ull*n,8ull*n,8ull*n,4ull*n,4ull*n};
 for(int i=0;i<9;i++){
  buffers[i]=[dev newBufferWithLength:sizes[i] options:MTLResourceStorageModeShared];
  [res addAllocation:buffers[i]];[table setAddress:buffers[i].gpuAddress atIndex:i];
 }
 [res commit];[queue addResidencySet:res];
 auto alloc=[dev newCommandAllocator]; auto ev=[dev newSharedEvent];
 auto cb=[dev newCommandBuffer];uint64_t serial=0;
 auto start=CFAbsoluteTimeGetCurrent();
 for(int frame=atoi(argv[2]);frame<atoi(argv[3]);frame+=atoi(argv[4])){@autoreleasepool{
  float t=frame/24.f;
  shapes.clear();nodes.clear();
  Params cam=action(t);build(0,shapes.size());cam.screen={float(W),float(H),t,float(nodes.size())};
  assert(shapes.size()<2048);
  memcpy(buffers[0].contents,&cam,sizeof(cam));memcpy(buffers[1].contents,shapes.data(),shapes.size()*sizeof(Shape));
  memcpy(buffers[2].contents,nodes.data(),nodes.size()*sizeof(Node));
  titles(buffers[7].contents,W,H,t);
  [alloc reset]; [cb beginCommandBufferWithAllocator:alloc];
  auto ce=[cb computeCommandEncoder];[ce setArgumentTable:table];
  for(int i=0;i<3;i++){
   [ce setComputePipelineState:ps[i]];
   [ce dispatchThreads:MTLSizeMake(W,H,1) threadsPerThreadgroup:MTLSizeMake(16,8,1)];
   if(i<2)[ce barrierAfterEncoderStages:MTLStageDispatch beforeEncoderStages:MTLStageDispatch visibilityOptions:MTL4VisibilityOptionNone];
  }
  [ce endEncoding];[cb endCommandBuffer];
  id<MTL4CommandBuffer> list[]={cb};[queue commit:list count:1];
  [queue signalEvent:ev value:++serial];
  if(![ev waitUntilSignaledValue:serial timeoutMS:30000])abort();
  if(fwrite(buffers[8].contents,1,4*n,stdout)!=size_t(4*n))return 3;
  if(serial==1||serial%24==0)fprintf(stderr,"frame %d • %.2fs • %.2f fps\n",frame,CFAbsoluteTimeGetCurrent()-start,serial/(CFAbsoluteTimeGetCurrent()-start));
 }}
}}
