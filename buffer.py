import time
import threading
from common import header, read_params


def run(slots, prod, cons, k):
    buf = [None] * slots
    head = 0
    tail = 0
    empty = threading.Semaphore(slots)
    full = threading.Semaphore(0)
    lock = threading.Lock()
    taken = []
    sums = [0] * cons

    def put(item):
        nonlocal tail
        empty.acquire()
        with lock:
            buf[tail] = item
            tail = (tail + 1) % slots
        full.release()

    def get():
        nonlocal head
        full.acquire()
        with lock:
            item = buf[head]
            head = (head + 1) % slots
        empty.release()
        return item

    def producer(j):
        for item in range(j, k + 1, prod):
            put(item)

    def consumer(c):
        while True:
            item = get()
            if item is None:
                return
            sums[c] += item
            taken.append(item)

    ps = [threading.Thread(target=producer, args=(j,)) for j in range(1, prod + 1)]
    cs = [threading.Thread(target=consumer, args=(c,)) for c in range(cons)]
    t0 = time.perf_counter()
    for t in ps + cs:
        t.start()
    for t in ps:
        t.join()
    for _ in cs:
        put(None)
    for t in cs:
        t.join()
    dt = time.perf_counter() - t0
    once = sorted(taken) == list(range(1, k + 1))
    return sum(sums), once, dt


def main():
    p = read_params()
    header(p["sid"])
    prod, cons, k, b = p["PROD"], p["CONS"], p["K"], p["BUF"]
    expected = k * (k + 1) // 2
    print(f"producers={prod} consumers={cons} K={k} BUF={b}")
    for slots in (1, b, 10 * b):
        total, once, dt = run(slots, prod, cons, k)
        print(f"slots={slots} time={dt:.3f} s every item once={once}")
        print(f"SUM {total} EXPECTED {expected}")


if __name__ == "__main__":
    main()
