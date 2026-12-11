"""partitions() of craftsman_T020_rhoinf_2factor.py, importable (that script runs on import)."""


def partitions(n, mn=3, mx=None):
    mx = mx or n
    if n == 0:
        yield (); return
    for k in range(min(n, mx), mn - 1, -1):
        for rest in partitions(n - k, mn, k):
            yield (k,) + rest
