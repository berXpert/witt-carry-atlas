// Optional finite-row transition for the audit cutoffs through 728 only.
// Rows have n slots including the constant. The block order is 0, 1, -1.
#include <algorithm>
#include <vector>

extern "C" void compute(int s, int n, int count, const unsigned short *delta,
                        const unsigned short *input, unsigned short *output) {
    const int mod = 3*s;
    for (int j = 0; j < 3*count; ++j) {
        int row = j % count;
        for (int i = 0; i < n; ++i)
            output[j*n+i] = row+1 < count ? input[(row+1)*n+i] : 0;
    }
    int d = 1;
    while (d < n && !input[d]) ++d;
    if (d == n) return;

    // Subtract each scalar coefficient times the corresponding power of A.
    // Inputs use mod <= 729 and n <= 729. Convolution entries before
    // reduction are at most 729 * 728 * 2, well within a signed int.
    std::vector<int> power(n), next(n);
    for (int i = d; i < n; ++i) power[i] = input[i]/s;
    for (int k = 1; k*d < n; ++k) {
        for (int j = 0; j < 3*count; ++j) {
            int c = delta[j*n+k];
            if (!c) continue;
            for (int i = k*d; i < n; ++i)
                output[j*n+i] = (output[j*n+i] + (mod-c)*power[i]) % mod;
        }
        std::fill(next.begin(), next.end(), 0);
        for (int i = k*d; i < n; ++i) if (power[i]) {
            for (int l = d; l < n-i; ++l)
                next[i+l] += power[i] * (input[l]/s);
        }
        for (int i = (k+1)*d; i < n; ++i) power[i] = next[i] % mod;
    }
}
