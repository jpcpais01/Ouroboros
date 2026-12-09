/* ARCHITECT opening idea: records of sigma(n)/log2(n), sigma = stopping time of the accelerated map
   T(n)=n/2 or (3n+1)/2: least k with T^k(n) < n.  Also tau(n) (coefficient stopping time: least k with
   3^{m_k} < 2^k) to test Terras' conjecture sigma == tau on this range.  Usage: ./a.out N  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv){
  unsigned long long N = strtoull(argv[1],0,10);
  double best = 0; long long mismatch = 0; int maxsig = 0;
  for (unsigned long long n = 3; n <= N; n += 2) {         /* even n have sigma=1 */
    u128 x = n; int k = 0, m = 0, tau = -1; double lm = 0, l3 = log2(3.0);
    while (x >= n) {
      if (x & 1) { x = (3*x+1) >> 1; m++; } else x >>= 1;
      k++;
      if (tau < 0 && m*l3 < k) tau = k;   /* 3^m < 2^k (no ties possible) */
    }
    if (tau != k) mismatch++;
    double r = k / log2((double)n);
    if (k > maxsig) maxsig = k;
    if (r > best) { best = r; printf("n=%llu sigma=%d  sigma/log2 n=%.4f\n", n, k, r); }
  }
  printf("done N=%llu  max sigma=%d  sigma!=tau count=%lld\n", N, maxsig, mismatch);
  return 0;
}
