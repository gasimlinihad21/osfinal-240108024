import os
import sys
import time
import statistics
from common import header, read_params

MB = 1024 * 1024
FILE = "fileio_test.bin"


def write(size, block, sync_end=False, sync_each=False):
    data = b"x" * block
    t0 = time.perf_counter()
    with open(FILE, "wb", buffering=0) as f:
        for _ in range(size // block):
            f.write(data)
            if sync_each:
                os.fsync(f.fileno())
        if sync_end:
            os.fsync(f.fileno())
    return size / MB / (time.perf_counter() - t0)


def read(block=MB):
    t0 = time.perf_counter()
    size = 0
    with open(FILE, "rb", buffering=0) as f:
        while True:
            b = f.read(block)
            if not b:
                break
            size += len(b)
    return size / MB / (time.perf_counter() - t0)


def median3(func):
    return statistics.median(func() for _ in range(3))


def main():
    p = read_params()
    header(p["sid"])
    s = int(sys.argv[1]) if len(sys.argv) > 1 else p["S"]
    size = s * MB
    rows = []
    for name, block in [("4 KB", 4096), ("64 KB", 64 * 1024), ("1 MB", MB)]:
        rows.append((f"write {s} MB, {name} blocks, no fsync",
                     median3(lambda: write(size, block))))
    for name, block in [("4 KB", 4096), ("64 KB", 64 * 1024), ("1 MB", MB)]:
        rows.append((f"write {s} MB, {name} blocks, fsync at end",
                     median3(lambda: write(size, block, sync_end=True))))
    rows.append(("write 2 MB, 4 KB blocks, fsync every block",
                 median3(lambda: write(2 * MB, 4096, sync_each=True))))

    first, second = [], []
    for _ in range(3):
        write(size, MB, sync_end=True)
        first.append(read())
        second.append(read())
    rows.append((f"read {s} MB, first read", statistics.median(first)))
    rows.append((f"read {s} MB, second read", statistics.median(second)))

    os.remove(FILE)
    print(f"\n| test | MB/s |\n|---|---|")
    for name, speed in rows:
        print(f"| {name} | {speed:.1f} |")


if __name__ == "__main__":
    main()
