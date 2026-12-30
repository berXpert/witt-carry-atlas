#include <type_traits>
// The unmodified Cycle 28 Work is compiled under the name Original.
#define Work Original
#include "core28.h"
#undef Work
struct Work : Original {
    using Original::Original;
#ifndef EXACT
#ifdef QUICK_SQUARE
    vector<float> f;
    FFTSetup small_setup;
    explicit Work(int h) : Original(h), f(1 << h),
                           small_setup(vDSP_create_fftsetup(h, FFT_RADIX2)) {
        assert(small_setup);
    }
    ~Work() { vDSP_destroy_fftsetup(small_setup); }
#endif
    // Unscaled base-2 FFT output, either the linear or the cyclic product.
    template <int d, class Real>
    void transform(const P &p, int size, int L, vector<Real>& buf) {
        assert(size <= L && L <= int(a.size()));
        std::fill_n(buf.data(), L, 0.);
        using Split = conditional_t<is_same_v<Real,float>, DSPSplitComplex, DSPDoubleSplitComplex>;
        Split z{buf.data(), buf.data() + L / 2};
        for (int i = 0; i < size; ++i)
            (i % 2 ? z.imagp : z.realp)[i / 2] = int(p[i]);
        int h = exponent(L);
#ifdef QUICK_SQUARE
        if constexpr (is_same_v<Real,float>)
            vDSP_fft_zrip(small_setup, &z, 1, h, FFT_FORWARD);
        else
#endif
            vDSP_fft_zripD(setup, &z, 1, h, FFT_FORWARD);
        for (int i = 1; i < L / 2; ++i) {
            Real x = z.realp[i], y = z.imagp[i];
            if constexpr (d == 2) {
                z.realp[i] = x * x - y * y;
                z.imagp[i] = 2 * x * y;
            } else {
                z.realp[i] = x * (x * x - 3 * y * y);
                z.imagp[i] = y * (3 * x * x - y * y);
            }
        }
        for (int i : {0, L / 2})
            buf[i] *= d == 2 ? buf[i] : buf[i] * buf[i];
#ifdef QUICK_SQUARE
        if constexpr (is_same_v<Real,float>)
            vDSP_fft_zrip(small_setup, &z, 1, h, FFT_INVERSE);
        else
#endif
            vDSP_fft_zripD(setup, &z, 1, h, FFT_INVERSE);
    }

    template <int d, class Real> P product(const P &p, int j, int mod, vector<Real>& buf) {
        int N = d * (p.size() - 1);
        int L = 1 << exponent(N + 1);
        int overlap = N + 1 - L / 2;
        auto val = [&](int i, int width) -> long long {
            double x = buf[(i % 2 ? width / 2 : 0) + i / 2] / ((1 << d) * width);
            double y = nearbyint(x), err = fabs(y - x);
            assert(err < 0.04 && fabs(y) < double(prime) / 8);
            worst[j] = max(worst[j], err);
            return (long long)y;
        };
        // Extract the low terms directly. One subsequent cyclic FFT can
        // then recover every coefficient, including the wrapped high tail.
        vector<long long> low;
        if (overlap >= 32 && overlap * 16 < L) {
            int small = 1 << exponent(d * (overlap - 1) + 1);
            transform<d>(p, overlap, small, buf);
            low.resize(overlap);
            for (int i = 0; i < overlap; ++i)
                low[i] = val(i, small);
            L /= 2;
        } else {
            overlap = 0;
        }
        transform<d>(p, p.size(), L, buf);
        P out(N + 1);
        auto hx = evaluate(p.size() - 1, [&](int i) { return int(p[i]); });
        auto expected = hx * hx;
        if constexpr (d == 3)
            expected = expected * hx;
        auto check = evaluate(N, [&](int i) -> long long {
            auto coeff = i >= L ? val(i - L, L) - low[i - L]
                                : i < overlap ? low[i] : val(i, L);
            int v = coeff % mod;
            if constexpr (d == 3)
                assert((v - (i % 3 ? 0 : int(p[i / 3]))) % 3 == 0);
            out[i] = bal(v, mod);
            return coeff;
        });
        verify(expected, check);
        ++calls[j];
        return out;
    }
    P square(const P &p) {
#ifdef QUICK_SQUARE
        return product<2>(p, 0, 3, f);
#else
        return product<2>(p, 0, 3, a);
#endif
    }
    P next(const P &p, int j, bool last) {
        if (j > 4 || last)
            return Original::next(p, j, last);
        return product<3>(p, j, p3[j+1], a);
    }
#endif
};
