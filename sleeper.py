import time
from common import header

header("240108024")
t0 = time.perf_counter()
for _ in range(1000):
    time.sleep(0.01)
print(f"sleeper took {time.perf_counter() - t0:.2f} s")
