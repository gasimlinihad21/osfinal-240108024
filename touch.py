import sys
import mmap
import time
from common import header, read_params

p = read_params()
header(p["sid"])
page = int(sys.argv[1]) if len(sys.argv) > 1 else mmap.PAGESIZE
size = p["S"] // 2 * 1024 * 1024
pages = size // page
print(f"S/2 = {size // (1024*1024)} MB, page size = {page} B, pages = {pages}")

mem = mmap.mmap(-1, size)
input("Memory reserved. Record faults/memory now, then press Enter...")

for n in (1, 2):
    t0 = time.perf_counter()
    for off in range(0, size, page):
        mem[off] = 1
    dt = time.perf_counter() - t0
    print(f"pass {n}: {dt:.3f} s")
    input(f"After pass {n}. Record faults/memory now, then press Enter...")

mem.close()
