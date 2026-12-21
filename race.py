import sys
import time
import threading
from common import header, read_params

N = 200_000
counter = 0
lock = threading.Lock()


def add_unsafe():
    global counter
    for _ in range(N):
        counter += 1


def add_safe():
    global counter
    for _ in range(N):
        with lock:
            counter += 1


def run(target, threads):
    global counter
    counter = 0
    ts = [threading.Thread(target=target) for _ in range(threads)]
    t0 = time.perf_counter()
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return counter, time.perf_counter() - t0


def main():
    p = read_params()
    header(p["sid"])
    if len(sys.argv) > 1:
        sys.setswitchinterval(float(sys.argv[1]))
    prod = p["PROD"]
    expected = prod * N
    print(f"threads={prod} N={N} expected={expected} switchinterval={sys.getswitchinterval()}")

    unsafe_times = []
    for i in range(5):
        c, dt = run(add_unsafe, prod)
        unsafe_times.append(dt)
        print(f"run {i+1} no lock: counter={c} lost={expected - c} time={dt:.3f} s")

    safe_times = []
    for i in range(5):
        c, dt = run(add_safe, prod)
        safe_times.append(dt)
        print(f"run {i+1} lock:    counter={c} lost={expected - c} time={dt:.3f} s")

    a = sum(unsafe_times) / 5
    b = sum(safe_times) / 5
    print(f"avg no lock {a:.3f} s, avg lock {b:.3f} s, lock is {b / a:.2f}x slower")


if __name__ == "__main__":
    main()
