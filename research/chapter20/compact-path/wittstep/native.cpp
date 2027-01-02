// Single-threaded signed 4/8-bit projections. W is blocked 8 outputs x 4 inputs.
// In the nibble format the first four outputs use the low half of each byte.
// The temporary activation packs adjacent channel pairs into a byte.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <limits>
#include <new>
#include <vector>

#if defined(__aarch64__) && defined(__ARM_FEATURE_DOTPROD) && !defined(WITT_SCALAR)
#include <arm_neon.h>
#define WITT_DOT
#endif

extern "C" const char* wittstep_backend() {
#ifdef WITT_DOT
    return "arm64-dotprod";
#else
    return "scalar";
#endif
}

namespace {
constexpr int panel = 48;
inline int padded(int n) { return (n+15)/16*16; }

// Any NaN/Inf aborts this inference. Reciprocal step avoids per-element division.
template<bool compact>
bool quantize(const float* x, int k, uint8_t* q, float& scale) {
    float peak = 0;
    int i = 0;
#ifdef WITT_DOT
    auto largest = vdupq_n_f32(0);
    for (;i+16<=k;i+=16) {
        auto a = vabsq_f32(vld1q_f32(x+i));
        auto b = vabsq_f32(vld1q_f32(x+i+4));
        auto c = vabsq_f32(vld1q_f32(x+i+8));
        auto d = vabsq_f32(vld1q_f32(x+i+12));
        largest = vmaxq_f32(largest,vmaxq_f32(vmaxq_f32(a,b),vmaxq_f32(c,d)));
    }
    peak = vmaxvq_f32(largest);
#endif
    for (;i<k;++i) {
        if (!std::isfinite(x[i])) return false;
        peak = std::max(peak,std::fabs(x[i]));
    }
    if (!std::isfinite(peak)) return false;
    constexpr float cap = compact ? 7.f : 127.f;
    scale = std::max(peak/cap,std::numeric_limits<float>::min());
    float inv = 1.f/scale;
    i = 0;
#ifdef WITT_DOT
    for (;i+16<=k;i+=16) {
        auto a = vcvtnq_s32_f32(vmulq_n_f32(vld1q_f32(x+i),inv));
        auto b = vcvtnq_s32_f32(vmulq_n_f32(vld1q_f32(x+i+4),inv));
        auto c = vcvtnq_s32_f32(vmulq_n_f32(vld1q_f32(x+i+8),inv));
        auto d = vcvtnq_s32_f32(vmulq_n_f32(vld1q_f32(x+i+12),inv));
        auto low = vmovn_high_s32(vmovn_s32(a),b);
        auto high = vmovn_high_s32(vmovn_s32(c),d);
        auto v = vreinterpretq_u8_s8(vmovn_high_s16(vmovn_s16(low),high));
        if (compact) {
            auto u = vuzp_u8(vget_low_u8(v),vget_high_u8(v));
            vst1_u8(q+i/2,vorr_u8(vand_u8(u.val[0],vdup_n_u8(15)),vshl_n_u8(u.val[1],4)));
        } else {
            vst1q_u8(q+i,v);
        }
    }
#endif
    for (;i<padded(k);++i) {
        auto b = uint8_t(i<k ? int(std::nearbyint(x[i]*inv)) : 0);
        if (compact) {
            if (i&1) q[i/2] |= uint8_t(b<<4);
            else q[i/2] = b&15;
        } else q[i] = b;
    }
    return true;
}

#ifdef WITT_DOT
template<bool compact>
inline int8x16_t act16(const uint8_t* a) {
    if (!compact) return vreinterpretq_s8_u8(vld1q_u8(a));
    auto x = vreinterpret_s8_u8(vld1_u8(a));
    auto t = vzip_s8(vshr_n_s8(vshl_n_s8(x,4),4),vshr_n_s8(x,4));
    return vcombine_s8(t.val[0],t.val[1]);
}

template<int lane,int rows,bool four>
inline void accumulate(const uint8_t* w,const int8x16_t* a,
                       int32x4_t* low,int32x4_t* high) {
    auto u = vreinterpretq_s8_u8(vld1q_u8(w));
    auto l = four ? vshrq_n_s8(vshlq_n_s8(u,4),4) : u;
    auto h = four ? vshrq_n_s8(u,4) : vreinterpretq_s8_u8(vld1q_u8(w+16));
    #pragma clang loop unroll(full)
    for (int r=0;r<rows;r++) {
        low[r] = vdotq_laneq_s32(low[r],l,a[r],lane);
        high[r] = vdotq_laneq_s32(high[r],h,a[r],lane);
    }
}
#endif

inline int nibble(uint8_t v) { return int((v&15)^8)-8; }

// K padded to multiples of 16. Output and bias have no padding.
template<int rows,bool four,bool compact>
void kernel(const uint8_t* a,int k,const uint8_t* weight,int n,
            const float* sa,const float* sw,const float* bias,float* y) {
    constexpr int step = four ? 16 : 32;
    int stride = compact ? k/2 : k;
    for (int j=0;j<n;j+=8) {
        const uint8_t* w = weight+size_t(j/8)*(k/4)*step;
#ifdef WITT_DOT
        constexpr int groups = rows==1 ? 4 : 1;
        int32x4_t lo[rows*groups] = {}, hi[rows*groups] = {};
        for (int d=0;d<k;d+=16,w+=4*step) {
            int8x16_t x[rows];
            #pragma clang loop unroll(full)
            for (int r=0;r<rows;r++)
                x[r] = act16<compact>(a+stride*r+(compact? d/2:d));
            accumulate<0,rows,four>(w,x,lo,hi);
            accumulate<1,rows,four>(w+step,x,lo+(groups==4?1:0),hi+(groups==4?1:0));
            accumulate<2,rows,four>(w+2*step,x,lo+(groups==4?2:0),hi+(groups==4?2:0));
            accumulate<3,rows,four>(w+3*step,x,lo+(groups==4?3:0),hi+(groups==4?3:0));
        }
        if constexpr (groups==4) {
            lo[0] = vaddq_s32(vaddq_s32(lo[0],lo[1]),vaddq_s32(lo[2],lo[3]));
            hi[0] = vaddq_s32(vaddq_s32(hi[0],hi[1]),vaddq_s32(hi[2],hi[3]));
        }
        for (int r=0;r<rows;r++) {
            if (j+8<=n) {
                auto p = vmulq_n_f32(vcvtq_f32_s32(lo[r]),sa[r]);
                auto q = vmulq_n_f32(vcvtq_f32_s32(hi[r]),sa[r]);
                auto f = vmulq_f32(p,vld1q_f32(sw+j));
                auto g = vmulq_f32(q,vld1q_f32(sw+j+4));
                if (bias) {
                    f = vaddq_f32(f,vld1q_f32(bias+j));
                    g = vaddq_f32(g,vld1q_f32(bias+j+4));
                }
                vst1q_f32(y+r*n+j,f);
                vst1q_f32(y+r*n+j+4,g);
            } else {
                int32_t t[8];
                vst1q_s32(t,lo[r]);
                vst1q_s32(t+4,hi[r]);
                for (int e=0;e<n-j;++e)
                    y[r*n+j+e] = float(t[e])*sa[r]*sw[j+e]+(bias?bias[j+e]:0);
            }
        }
#else
        for (int r=0;r<rows;r++) {
            for (int e=0;e<std::min(8,n-j);e++) {
                int32_t acc = 0;
                for (int d=0;d<k;d++) {
                    auto u = a[r*stride+(compact ? d/2 : d)];
                    int x = compact ? nibble(u>>(4*(d%2))) : int(int8_t(u));
                    auto v = w[(d/4)*step+(four ? e%4 : e)*4+(d%4)];
                    int z = four ? nibble(v>>(4*(e/4))) : int(int8_t(v));
                    acc += x*z;
                }
                y[r*n+j+e] = float(acc)*sa[r]*sw[j+e]+(bias?bias[j+e]:0);
            }
        }
#endif
    }
}

template<bool four,bool compact>
void project(const uint8_t* q,int m,int k,const uint8_t* w,int n,const float* sx,
             const float* sw,const float* bias,float* y) {
    int p = padded(k), stride = compact?p/2:p;
    int r = 0;
    for (;r+6<=m;r+=6)
        kernel<6,four,compact>(q+r*stride,p,w,n,sx+r,sw,bias,y+r*n);
    for (;r<m;r++)
        kernel<1,four,compact>(q+r*stride,p,w,n,sx+r,sw,bias,y+r*n);
}

template<bool four,bool compact>
int evaluate(const float* x,int m,int k,int h,int n,const uint8_t* down,
             const float* sd,const uint8_t* up,const float* su,const float* bias,float* y) {
    int cap = std::min(m,panel);
    int inner_stride = compact ? padded(h)/2 : padded(h);
    std::vector<float> tmp(cap*h);
    std::vector<uint8_t> codes(cap*std::max(inner_stride,padded(k)));
    float scales[panel];
    for (int first=0;first<m;) {
        int count = std::min(m-first,panel);
        for (int r=0;r<count;r++)
            if (!quantize<false>(x+size_t(first+r)*k,k,codes.data()+r*padded(k),scales[r]))
                return 2;
        project<four,false>(codes.data(),count,k,down,h,scales,sd,nullptr,tmp.data());
        for (int r=0;r<count;r++)
            if (!quantize<compact>(tmp.data()+r*h,h,codes.data()+r*inner_stride,scales[r]))
                return 2;
        project<four,compact>(codes.data(),count,h,up,n,scales,su,bias,y+size_t(first)*n);
        first += count;
    }
    return 0;
}
} // namespace

// Bound both dot lengths so even two signed -128 codes cannot overflow int32.
extern "C" int wittstep_factors(const float* x,int m,int k,int h,int n,
        const uint8_t* down,const float* sd,const uint8_t* up,const float* su,
        const float* bias,float* y,int wbits,int hbits) noexcept {
    if (m<=0 || k<=0 || h<=0 || n<=0 || std::max({k,h,n})>131056) return 1;
    try {
        using fn = decltype(&evaluate<false,false>);
        fn run;
        if (wbits==4 && hbits==4) run = &evaluate<true,true>;
        else if (wbits==4 && hbits==8) run = &evaluate<true,false>;
        else if (wbits==8 && hbits==4) run = &evaluate<false,true>;
        else if (wbits==8 && hbits==8) run = &evaluate<false,false>;
        else return 1;
        return run(x,m,k,h,n,down,sd,up,su,bias,y);
    } catch (...) {
        return 3;
    }
}
