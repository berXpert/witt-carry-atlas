// Exhaust two restricted searches at m=5, p=3. Input from five.py.
#include <array>
#include <bitset>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;

constexpr int N = 243, K = 716, CUT = 484, H = K - CUT, M = N * (N - 1) / 2,
              L = (M + 63) / 64;
using U = uint64_t;
using Row = array<U, L>;
using Mask = bitset<H>;
unsigned char C[K + 1][N];
Row eqcol[K + 1], allpairs;
Mask high[M];
bitset<N> siblings[K + 1];
vector<int> balanced;
constexpr int workers = 4;
using Counts = array<long long, 5>;
long long checked = 0, completions = 0;

void require(bool ok) {
  if (!ok) {
    fprintf(stderr, "failed check\n");
    exit(2);
  }
}
void witness(const vector<int> &S) {
  for (int d : S)
    printf("%d ", d);
  puts("unexpected witness");
  exit(1);
}

// If the current six columns are injective, any remaining column
// must separate every pair at distance one. Test all high degrees.
void finish(const array<int, 4> &block, int a, int b) {
  Mask possible;
  possible.set();
  for (int d : block)
    if (d > CUT)
      possible.reset(d - CUT - 1);
  possible.reset(a - CUT - 1);
  possible.reset(b - CUT - 1);
  for (int j = 0; j < L; j++) {
    U z = allpairs[j], o = 0;
    for (int d : {block[0], block[1], block[2], block[3], a, b}) {
      o = (o & eqcol[d][j]) | z; // at most one
      z &= eqcol[d][j];
    }
    if (z)
      return;
    for (; o; o &= o - 1) {
      possible &= high[64 * j + __builtin_ctzll(o)];
      if (possible.none())
        return;
    }
  }
  for (int h = 0; h < H; h++)
    if (possible[h])
      witness({block[0], block[1], block[2], block[3], a, b, CUT + 1 + h});
}

void test(int a, int b, int c, int d, Counts &groups) {
  ++groups[1 + (b <= CUT) + (c <= CUT) + (d <= CUT)];
  // On any sample of coinciding pairs a triangle of admissible
  // high columns must have a vertex missing at most one third.
  constexpr int S = 96;
  int sample[S], count = 0;
  for (int j = 0; j < L && count < S; j++) {
    U v = eqcol[a][j] & eqcol[b][j] & eqcol[c][j] & eqcol[d][j];
    for (; v && count < S; v &= v - 1)
      sample[count++] = 64 * j + __builtin_ctzll(v);
  }
  // Cache the high-column masks of sampled pairs.
  alignas(64) Mask allowed[S];
  for (int s = 0; s < count; s++)
    allowed[s] = high[sample[s]];
  for (int i = 0; i < H; i++) {
    Mask partners;
    partners.set();
    int misses = 0;
    for (int s = 0; s < count; s++)
      if (!allowed[s][i]) {
        partners &= allowed[s];
        if (3 * (++misses) > count || partners.none())
          break;
      }
    if (3 * misses > count || partners.none())
      continue;
    partners.reset(i);
    for (int x : {b, c, d})
      if (x > CUT)
        partners.reset(x - CUT - 1);
    if (partners.count() < 2 || i + CUT + 1 == b || i + CUT + 1 == c ||
        i + CUT + 1 == d)
      continue;
    for (int h = 0; h < H; h++)
      if (partners[h])
        finish({a, b, c, d}, i + CUT + 1, h + CUT + 1);
  }
}

void upper(int first, Counts &groups) {
  for (int a = first; a <= CUT; a += workers)
    for (int b = a + 1; b <= CUT; b++) {
      auto two = siblings[a] & siblings[b];
      for (int c = b + 1; c < K; c++) {
        if ((two & siblings[c]).any())
          continue;
        auto miss = two | ((siblings[a] | siblings[b]) & siblings[c]);
        for (int d = c + 1; d <= K; d++)
          if ((miss & siblings[d]).none())
            test(a, b, c, d, groups);
      }
    }
}

using Any = bitset<K>;
Any splitpair[M];
void five_balanced(int k, int start, Row &zero, Row &one, vector<int> &stack) {
  if (k == 5) {
    checked++;
    Any valid;
    valid.set();
    for (int a : stack)
      valid.reset(a - 1);
    for (int j = 0; j < L; j++)
      for (U v = zero[j]; v; v &= v - 1) {
        valid &= splitpair[64 * j + __builtin_ctzll(v)];
        if (valid.none())
          return;
      }
    if (valid.count() < 2)
      return;
    completions++;
    for (int i = 0; i < K; i++)
      if (valid[i]) {
        valid.reset(i);
        Any last = valid;
        for (int j = 0; j < L && last.any(); j++)
          for (U v = one[j] & eqcol[i + 1][j]; v && last.any(); v &= v - 1)
            last &= splitpair[64 * j + __builtin_ctzll(v)];
        for (int h = i + 1; last.any() && h < K; h++)
          if (last[h]) {
            vector<int> r = stack;
            r.push_back(i + 1);
            r.push_back(h + 1);
            witness(r);
          }
      }
    return;
  }
  Row z, o;
  for (int i = start; i + 5 - k <= int(balanced.size()); i++) {
    int d = balanced[i];
    for (int j = 0; j < L; j++) {
      z[j] = zero[j] & eqcol[d][j];
      o[j] = (one[j] & eqcol[d][j]) | zero[j];
    }
    stack.push_back(d);
    five_balanced(k + 1, i + 1, z, o, stack);
    stack.pop_back();
  }
}
int main() {
  for (int d = K; d > 0; d--) {
    require(fread(C[d], 1, N, stdin) == N);
    int cnt[3] = {};
    for (int i = 0; i < N; i++) {
      require(C[d][i] < 3);
      cnt[C[d][i]]++;
      siblings[d][i] = C[d][i] == C[d][i / 3 * 3 + (i + 1) % 3];
    }
    if (cnt[0] == 81 && cnt[1] == 81)
      balanced.push_back(d);
    int k = 0;
    for (int i = 0; i < N; i++)
      for (int j = 0; j < i; j++, k++) {
        allpairs[k / 64] |= U(1) << (k % 64);
        if (C[d][i] == C[d][j])
          eqcol[d][k / 64] |= U(1) << (k % 64);
        else {
          if (d > CUT)
            high[k].set(d - CUT - 1);
          splitpair[k].set(d - 1);
        }
      }
  }
  require(getchar() == EOF);
  vector<int> stack;
  five_balanced(0, 0, allpairs, allpairs, stack);
  printf("balanced %zu five-subsets %lld with at least two candidates %lld\n",
         balanced.size(), checked, completions);
  fflush(stdout);
  require(balanced.size() == 58 && checked == 4582116);
  array<thread, workers> pool;
  array<Counts, workers> partial{};
  for (int i = 0; i < workers; i++)
    pool[i] = thread([&, i] { upper(i + 1, partial[i]); });
  Counts groups{};
  for (int i = 0; i < workers; i++) {
    pool[i].join();
    for (int j = 2; j <= 4; j++)
      groups[j] += partial[i][j];
  }
  require(groups[2] == 36LL * 232 * 231 / 2 && groups[3] == 19150LL * 232 &&
          groups[4] == 6379245);
  for (int i = 2; i <= 4; i++)
    printf("%d low probes: %lld four-subsets\n", i, groups[i]);
  puts("PASS no seven probes with at least five balanced or at least three "
       "high");
}
