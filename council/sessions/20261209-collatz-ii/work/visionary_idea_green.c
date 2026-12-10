// Empirical Collatz Green function: V[x] = #{n<=N : accelerated orbit of n visits x}, x<=XMAX.
// entry[n] = first value <= XMAX on the orbit of n (memoized via first descent below n).
// Usage: ./visionary_idea_green N XMAX > out
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc, char **argv) {
  u64 N = strtoull(argv[1], 0, 10); u64 X = strtoull(argv[2], 0, 10);
  unsigned int *entry = malloc(sizeof(unsigned int) * (N + 1));
  u64 *cntE = calloc(X + 1, sizeof(u64));
  for (u64 n = 1; n <= N; n++) {
    if (n <= X) { entry[n] = (unsigned)n; continue; }
    u64 y = n;
    while (1) { y = (y & 1) ? (3 * y + 1) / 2 : y / 2; if (y < n) break; }
    entry[n] = (y <= X) ? (unsigned)y : entry[y];
  }
  for (u64 n = 1; n <= N; n++) cntE[entry[n]]++;
  // propagate: visits[x] = sum over entry points e whose orbit (restricted to <= X) passes x
  u64 *V = calloc(X + 1, sizeof(u64));
  for (u64 e = 1; e <= X; e++) {
    if (!cntE[e]) continue;
    u64 y = e; // walk orbit to 1, count visits to values <= X
    while (1) { if (y <= X) V[y] += cntE[e]; if (y == 1) break; y = (y & 1) ? (3 * y + 1) / 2 : y / 2; }
  }
  for (u64 x = 1; x <= X; x++) printf("%llu %llu\n", x, V[x]);
  return 0;
}
