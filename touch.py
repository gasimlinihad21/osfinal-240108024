# touch.py - first-touch experiment (Part C3)
# usage: python touch.py [page_size_bytes]
# Reserves S/2 MB of anonymous memory with mmap and writes one byte
# into every page, twice. Waits for Enter before and between passes,
# so the page faults can be read in Task Manager / ps.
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

mem = mmap.mmap(-1, size)            # anonymous memory, not a file
input("Memory reserved. Record faults/memory now, then press Enter...")

for n in (1, 2):
    t0 = time.perf_counter()
    for off in range(0, size, page):
        mem[off] = 1
    dt = time.perf_counter() - t0
    print(f"pass {n}: {dt:.3f} s")
    input(f"After pass {n}. Record faults/memory now, then press Enter...")

mem.close()
