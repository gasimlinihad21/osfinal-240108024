# burn.py - pure CPU work for Part B3
# usage: python burn.py            -> runs N loop steps and prints the time
#        python burn.py calibrate  -> prints an N that takes about 15 s alone
import sys
import time
from common import header

SID = "240108024"
N = 300_000_000          # change after "calibrate" so one copy takes ~15 s


def work(n):
    x = 0
    for i in range(n):
        x = (x + i * i) % 1_000_003
    return x


if __name__ == "__main__":
    header(SID)
    if len(sys.argv) > 1 and sys.argv[1] == "calibrate":
        t0 = time.perf_counter()
        work(5_000_000)
        dt = time.perf_counter() - t0
        print(f"N for about 15 s: {int(5_000_000 * 15 / dt):,}".replace(",", "_"))
    else:
        n = int(sys.argv[1]) if len(sys.argv) > 1 else N
        t0 = time.perf_counter()
        work(n)
        print(f"burn N={n} took {time.perf_counter() - t0:.2f} s")
