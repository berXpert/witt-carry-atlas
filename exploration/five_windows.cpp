// Use the same integer residual representation as the zero-gap experiment.
#define EX 6
#include "../ternary/transitions/rows.hpp"
#ifdef NDEBUG
#error Keep assertions enabled
#endif

long long words, rises, checks[6], clipped[6], at_limit[6];
string path;

int first_degree(const P& row) {
    int i = 1;
    while (i <= K && !row[i]) ++i;
    return i;
}

void inspect(const State& rows, int remaining, int parent_d, int parent_q) {
    ++words;
    int d = first_degree(rows[0]);
    assert(d <= K && 2*d <= K);
    // row 1 and B agree below 3d. Only the minimum with 2d is needed.
    int y = first_degree(rows[1]), low = min(2*d, y);
    bool unit = !path.empty() && path.back() != '0';
    int p = 4, q = 2;
    if (unit) {
        p = min(3*d,2*low);
        q = low;
    } else if (!path.empty()) {
        assert(y > 2*d);
        // min(e_parent,2d_parent) suffices here on ordinary edges.
        p = min(4*d,3*parent_q);
        q = 2*min(d,parent_d);
        if (d > parent_d) {
            ++rises;
            assert(2*d < 3*parent_d && y >= 3*parent_d);
        }
    }
    const int twice[] = {3*p,9*q,9*p,27*q,27*p,81*q};
    for (int j = unit ? 0 : 1; j <= 5; ++j) {
        int end = (twice[j]-1)/2;
        ++checks[j];
        if (end > K) ++clipped[j];
        for (int i = 0; i <= min(K,end); ++i)
            assert(rows[j+2][i] == (i%3 ? 0 : rows[j][i/3]));
        if (twice[j]%2 == 0 && end < K) {
            int i = end+1;
            if (rows[j+2][i] != (i%3 ? 0 : rows[j][i/3])) ++at_limit[j];
        }
    }
    if (!remaining) return;
    State next[3];
    children(rows,d,next);
    for (int b = 0; b < 3; ++b) {
        path.push_back('0'+b);
        // Pass the actual parent minimum, including after zeros.
        inspect(next[b],remaining-1,d,low);
        path.pop_back();
    }
}

int main() {
    init();
    inspect(start(),9,0,0);
    cout << words << " words, " << rises << " rises\n";
    cout << "j tested clipped endpoint_disagreements\n";
    for (int j = 0; j < 6; ++j)
        cout << j << ' ' << checks[j] << ' ' << clipped[j] << ' ' << at_limit[j] << '\n';
}
