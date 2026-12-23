// Exact weighted twist sums through n = 13. No curve data files.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>

using I = std::int64_t;
using Wide = __int128;
int table[32][32];

void check(bool ok) {
    if (!ok) std::abort();
}

// Nearest-integer continued fractions, retaining denominators mod 32.
// Signs of the two bottom-row entries can be changed independently.
int symbol(int a, int b) {
    unsigned prev = 1, cur = 0;
    int value = 0;
    while (b) {
        int q = a / b;
        int r = a - q*b;
        if (2*std::abs(r) > std::abs(b)) {
            int step = (r < 0) == (b < 0) ? 1 : -1;
            q += step;
            r -= step*b;
        }
        unsigned next = (prev + static_cast<unsigned>(q)*cur) % 32;
        value += table[next][cur];
        prev = cur; cur = next;
        a = b; b = r;
    }
    return value;
}

int main() {
    for (auto &row : table)
        for (int &v : row)
            check(bool(std::cin >> v) && std::abs(v) <= 2);
    std::vector<std::pair<int,int>> twist;
    for (int u = 1; u < 136; u += 2) {
        if (u%17 == 0) continue;
        int sign = ((u*u-1)/8)%2 == 0 ? 1 : -1;
        int x = u%17;
        for (int j = 0; j < 3; ++j) x = x*x%17;
        twist.emplace_back(u, x == 1 ? sign : -sign);
    }
    check(twist.size() == 64);
    auto theta = [&](int a, int b) {
        int sum = 0;
        for (auto [u, sign] : twist) sum += sign*symbol(136*a+b*u, 136*b);
        check(sum%4 == 0);
        return sum/4;
    };
    check(theta(0,1) == 0);
    std::vector<int> history[2];
    history[0] = {0};
    int size = 3;
    for (int n = 1; n <= 13; ++n, size *= 3) {
        auto &last = history[n%2];
        int b = 3*size, h = -1;
        std::vector<int> row(size);
        I sum = 0, first = 0;
        Wide second = 0;
        int a = 1;
        for (int j = 0; j < size; ++j, a = 4*a%b) {
            if (I(a)*18496%b == 1) h = j;
            int v = row[j] = theta(a,b);
            sum += v;
            first += I(j)*v;
            second += Wide(j)*(j-1)/2*v;
        }
        check(h >= 0 && a == 1 && sum == 0 && first%size == 0);
        for (int j = 0; j < size; ++j)
            check(row[j] == row[(size+h-j)%size]);
        if (n >= 2)
            for (int j = 0; j < size/3; ++j)
                check(row[j] + row[j+size/3] + row[j+2*size/3] == -last[j%last.size()]);
        // Fricke and augmentation imply first = 0 mod 3^n.
        // Thus the linear correction from the opposite factors vanishes here.
        std::cout << n << " " << b << " " << first << " " << I(second%size) << std::endl;
        last.swap(row);
    }
}
