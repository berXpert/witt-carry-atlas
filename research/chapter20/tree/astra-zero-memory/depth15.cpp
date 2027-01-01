// Enumerate all words after the opening, in breadth-first output order.
// In the second build formal orders determine truncation budgets, never coefficients.
#define main original_replay_main
#ifdef FORMAL_INPUT
#include "formal.cpp"
#else
#include "../replay/long.cpp"
#endif
#undef main

#include <atomic>
#include <fstream>
#include <iostream>
#include <thread>

namespace {
constexpr int depth = 15;
constexpr int workers = 3;
const string opening = "2201000";
vector<int> budget, first, second;

string label(int i) {
    string result;
    for (; i > 0; i = (i - 1) / 3)
        result = to_string((i - 1) % 3) + result;
    return result.empty() ? "-" : result;
}

#ifdef FORMAL_INPUT
void formal(int prefix) {
    int count = (Q[depth - 1] - 1) / 2;
    tree.assign(count, Node{});
    for (int k = 128; tree.front().need; k *= 2) {
        assert(k <= 65536);
        K = k;
        H h = start(0);
        for (int j = 0; j < 2; ++j) {
            h = step(h, 1 + j, j ? prefix % 3 : prefix / 3);
        }
        go(h, 3, 0);
    }
    for (int d = 0; d <= depth - 2; ++d) {
        int from = (Q[d] - 1) / 2, to = (Q[d + 2] - 1) / 2 + prefix * Q[d];
        for (int j = 0; j < int(Q[d]); ++j) {
            auto &node = tree[from + j];
            assert(!node.need && node.ord > 1);
            first[to + j] = node.ord - 1;
        }
    }
    fprintf(stderr, "formal prefix %d%d complete\n", prefix / 3, prefix % 3);
}
#else
void visit(const H &h, int i, int index, int place) {
    auto &out = place ? second : first;
    const int factor = place + 1;
    // Reuse the replay's two-step formula for a root, its three children,
    // and their nine children. Local BFS offset j is also the global offset.
    if (i == N - 2) {
        tree.assign(13, Node{});
        go(h, i, 0);
        assert(!tree[0].need);
        for (int j = 0; j < 13; ++j) {
            assert(!tree[j].need && tree[j].ord > 1);
            int multiplier = j == 0 ? 1 : j <= 3 ? 3 : 9;
            out[index * multiplier + j] = factor * (tree[j].ord - 1);
        }
        return;
    }
    int k = 0;
    while (k < K && h[i][k] % Q[i + 1] == 0)
        ++k;
    assert(k > 0 && k < K && h[i][k] % Q[i] == 0);
    out[index] = factor * k;
    // A child needs only its own subtree precision. Restore it for siblings.
    int old = K;
    for (int a = 0; a < 3; ++a) {
        int child = 3 * index + a + 1;
        K = (place ? 4 : 10) * budget[child] + 1;
        assert(K <= old);
        visit(step(h, i, a), i + 1, child, place);
    }
    K = old;
}

void actual(int job) {
    int place = job / 9, prefix = job % 9;
    K = (place ? 4 : 10) * budget[0] + 1;
    assert(K <= 131072);
    H h = start(place);
    int i = 1;
    for (char c : opening) {
        h = step(h, i, c - '0');
        ++i;
    }
    int index = 0;
    for (int j = 0; j < 2; ++j) {
        // A unique worker for each place writes each of the shared ancestors.
        if ((!j && !prefix) || (j && prefix % 3 == 0)) {
            int t = 0;
            while (t < K && h[i][t] % Q[i + 1] == 0)
                ++t;
            assert(t > 0 && t < K && h[i][t] % Q[i] == 0);
            (place ? second : first)[index] = (place + 1) * t;
        }
        int digit = j ? prefix % 3 : prefix / 3;
        index = 3 * index + 1 + digit;
        K = (place ? 4 : 10) * budget[index] + 1;
        h = step(h, i, digit);
        ++i;
    }
    visit(h, i, index, place);
    fprintf(stderr, "place %d prefix %d%d complete\n", place, prefix / 3, prefix % 3);
}
#endif
} // namespace

int main(int argc, char **argv) {
    assert(sizeof(I) == 8);
    Q[0] = 1;
    for (int j = 1; j < 30; ++j)
        Q[j] = 3 * Q[j - 1];
    int count = (Q[depth + 1] - 1) / 2;
    first.resize(count);
#ifdef FORMAL_INPUT
    assert(argc == 1);
    N = depth + 1;
    M = Q[N + 1];
    K = 128;
    H root = start(0);
    // Evaluate the first two levels directly.
    int u = 0;
    while (u < K && root[1][u] % Q[2] == 0)
        ++u;
    assert(u == 1);
    first[0] = u;
    for (int a = 0; a < 3; ++a) {
        H child = step(root, 1, a);
        int t = 0;
        while (t < K && child[2][t] % Q[3] == 0)
            ++t;
        assert(t > 0 && t < K);
        first[a + 1] = t;
    }
    const int jobs = 9;
    auto work = formal;
#else
    assert(argc == 2);
    N = depth + 1 + int(opening.size());
    M = Q[N + 1];
    assert(N == 23);
    second.resize(count);
    budget.resize(count);
    ifstream input(argv[1]);
    string word;
    for (int i = 0; i < count; ++i) {
        input >> word >> budget[i];
        assert(input && word == label(i) && budget[i] > 0 && budget[i] <= 13107);
    }
    assert(!(input >> word));
    // Propagate maxima toward the root before starting the place workers.
    for (int i = count - 1; i > 0; --i) {
        int j = (i - 1) / 3;
        budget[j] = max(budget[j], budget[i]);
    }
    fprintf(stderr, "largest formal order %d\n", budget[0]);
    const int jobs = 18;
    auto work = actual;
#endif
    atomic<int> next{0};
    thread pool[workers];
    for (auto &t : pool)
        t = thread([&]() {
            while (true) {
                int job = next.fetch_add(1);
                if (job >= jobs)
                    return;
                work(job);
            }
        });
    for (auto &t : pool)
        t.join();
    for (int i = 0; i < count; ++i) {
        assert(first[i] > 0);
#ifdef FORMAL_INPUT
        printf("%s %d\n", label(i).c_str(), first[i]);
#else
        assert(second[i] > 0);
        printf("%s %d %d\n", label(i).c_str(), first[i], second[i]);
#endif
    }
}
