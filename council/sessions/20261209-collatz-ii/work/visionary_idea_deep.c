// f_{B+d}(x) = sum over backward Syracuse paths of depth d of prod(3*2^-a) * f_B(y mod 3^B),
// f_B read from visionary_idea_f15.bin (B=15). Pruning: drop subtrees whose path weight < eps.
// Usage: ./visionary_idea_deep eps dmax x1 x2 ...
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static double *F; static const int B = 15; static u64 P3[45];
static double dfs(u64 x, int n, int d, double w, double eps) {
  // x is residue mod 3^n; returns w * f_n(x) computed with d more levels before lookup
  if (x % 3 == 0) return 0.0;
  if (d == 0) return w * F[x % P3[B]];
  double s = 0.0; u64 M = P3[n];
  u64 p = 2 % M; // 2^a mod 3^n
  double wa = 1.5; // 3*2^-a
  for (int a = 1; a <= 60; a++) {
    if (w * wa < eps) break;
    u64 t = (u64)(((u128)p * x) % M);
    if (t % 3 == 1) s += dfs((t - 1) / 3, n - 1, d - 1, w * wa, eps);
    p = (u64)(((u128)p * 2) % M); wa *= 0.5;
  }
  return s;
}
int main(int argc, char **argv) {
  double eps = atof(argv[1]); int dmax = atoi(argv[2]);
  P3[0] = 1; for (int i = 1; i < 45; i++) P3[i] = P3[i-1] * 3;
  long L = P3[B]; F = malloc(sizeof(double) * L);
  FILE *fp = fopen("visionary_idea_f15.bin", "rb"); fread(F, sizeof(double), L, fp); fclose(fp);
  for (int i = 3; i < argc; i++) {
    u64 x = strtoull(argv[i], 0, 10);
    printf("x=%llu:", x);
    for (int d = 0; d <= dmax; d++) { printf(" f%d=%.5f", B + d, dfs(x % P3[B + d], B + d, d, 1.0, eps)); fflush(stdout); }
    printf("\n");
  }
}
