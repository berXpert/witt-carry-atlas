// An AdamW update with a selectable expression tree for the two recurrences.
// Assumes ordinary CPU FP32 gradients, contiguous disjoint parameter/state arrays.
#include <cmath>
#include <cstdint>

template <bool lerp_fma, bool variance_fma, class State, bool rms>
static void update(float* p, const float* g, State* m, State* v, int64_t n,
                   float decay, float step, float root, float scale) {
    const float inv = 1.0f/scale;
    for (int64_t i=0; i<n; ++i) {
        float a = float(m[i])*inv, b = float(v[i])*inv;
        if (rms) b *= b;
        const float x = g[i];
        a = lerp_fma ? std::fma(0.1f,x-a,a) : a+0.1f*(x-a);
        b = variance_fma ? std::fma(0.001f*x,x,0.999f*b) : 0.999f*b+(0.001f*x)*x;
        const float r = std::sqrt(b);
        p[i] = p[i]*decay+(step*a)/(r/root+1.e-8f);
        m[i] = State(a*scale);
        v[i] = State((rms ? r : b)*scale);
    }
}

template <bool lerp_fma, bool variance_fma>
static void invoke(float* p, const float* g, void* m, void* v, int64_t n, int mode,
                   float decay, float step, float root, float scale) {
    if (mode == 0)
        update<lerp_fma,variance_fma,float,false>(p,g,(float*)m,(float*)v,n,decay,step,root,1.f);
#if defined(__FLT16_MANT_DIG__)
    else if (mode == 1)
        update<lerp_fma,variance_fma,_Float16,true>(p,g,(_Float16*)m,(_Float16*)v,n,decay,step,root,scale);
    else
        update<lerp_fma,variance_fma,_Float16,false>(p,g,(_Float16*)m,(_Float16*)v,n,decay,step,root,1.f);
#endif
}

extern "C" int half_available() {
#if defined(__FLT16_MANT_DIG__)
    return 1;
#else
    return 0;
#endif
}

extern "C" void advance(float* p, const float* g, void* m, void* v, int64_t n, int mode,
                        float decay, float step, float root, float scale, int program) {
    if (program==0) invoke<false,false>(p,g,m,v,n,mode,decay,step,root,scale);
    if (program==1) invoke<true,false>(p,g,m,v,n,mode,decay,step,root,scale);
    if (program==2) invoke<false,true>(p,g,m,v,n,mode,decay,step,root,scale);
    if (program==3) invoke<true,true>(p,g,m,v,n,mode,decay,step,root,scale);
}
