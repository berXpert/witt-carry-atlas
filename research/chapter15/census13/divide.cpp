// Direct series division in the two supersingular readings, without packing.
// Input is one directory of newline-terminated direct driver outputs.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#ifdef NDEBUG
#error "Keep the quotient checks enabled"
#endif

using Series = std::vector<int>;

Series quotient(const std::string& path) {
    std::ifstream in(path);
    std::string u;
    std::getline(in, u);
    assert(in && u.find_first_not_of("012") == std::string::npos);
    Series left, right;
    for (size_t i = 0; 3*i+1 < u.size() && left.size() < 32768; ++i) {
        int a = i ? u[3*i-1]-'0' : 0, b = u[3*i+1]-'0';
        int minus = (a-b+3)%3, plus = (a+b)%3;
        if (right.empty() && !minus && !plus) continue;
        if (i%2 == 0) {
            assert(!minus && !plus);
            continue;
        }
        left.push_back((6-minus-plus)%3);
        right.push_back((minus-plus+3)%3);
    }
    assert(!right.empty() && right[0]);
    int inv = right[0];
    std::reverse(right.begin(), right.end());
    Series q(left.size());
    for (size_t i = 0; i < q.size(); ++i) {
        // At most 32767 products of size at most 4.
        int sum = 0;
        for (size_t j = 0; j < i; ++j)
            sum += q[j]*right[right.size()-1-i+j];
        q[i] = (left[i]+3-sum%3)*inv%3;
    }
    return q;
}

int main(int argc, char** argv) {
    assert(argc == 3);
    int k = std::stoi(argv[2]);
    assert(6 <= k && k <= 13);
    std::string prefix = std::string(argv[1])+"/k"+std::to_string(k)+"h";
    std::vector<Series> rows(k);
    for (int h = 1; h < k; ++h) rows[h] = quotient(prefix+std::to_string(h));
    size_t last = 0;
    int pairs = 0;
    for (int h = 1; h < k; ++h) {
        for (int g = h+1; g < k; ++g) {
            const Series &u = rows[h], &v = rows[g];
            size_t n = 0;
            while (n < std::min(u.size(),v.size()) && u[n] == v[n]) ++n;
            assert(n < std::min(u.size(),v.size()));
            last = std::max(last,n);
            ++pairs;
            if (g == h+1)
                std::cout << k << ' ' << h << ' ' << n << ' ' << (u[n]-v[n]+3)%3 << '\n';
        }
    }
    std::cerr << "level " << k << ", " << pairs << " pairs separated through z^" << last << '\n';
}
