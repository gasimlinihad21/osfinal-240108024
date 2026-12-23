import os
import sys
import time
import threading
from common import header, read_params

STOP = 0


def main():
    p = read_params()
    header(p["sid"])
    mode = sys.argv[1] if len(sys.argv) > 1 else "normal"
    pause = len(sys.argv) > 2 and sys.argv[2] == "pause"
    prod, cons, k, slots = p["PROD"], p["CONS"], p["K"], p["BUF"]
    buf = [None] * slots
    pos = {"head": 0, "tail": 0}
    empty = threading.Semaphore(slots)
    full = threading.Semaphore(0)
    lock = threading.Lock()
    taken = []
    last = [time.time()]

    def write(item):
        i = pos["tail"]
        buf[i] = item
        if pause:
            time.sleep(0)
        pos["tail"] = (i + 1) % slots

    def read():
        i = pos["head"]
        item = buf[i]
        if pause:
            time.sleep(0)
        pos["head"] = (i + 1) % slots
        return item

    def put(item):
        if mode == "lockfirst":
            with lock:
                empty.acquire()
                write(item)
                full.release()
        elif mode == "nolock":
            empty.acquire()
            write(item)
            full.release()
        else:
            empty.acquire()
            with lock:
                write(item)
            full.release()

    def get():
        if mode == "lockfirst":
            with lock:
                full.acquire()
                item = read()
                empty.release()
        elif mode == "nolock":
            full.acquire()
            item = read()
            empty.release()
        else:
            full.acquire()
            with lock:
                item = read()
            empty.release()
        return item

    def producer(j):
        for item in range(j, k + 1, prod):
            put(item)

    def consumer():
        while True:
            item = get()
            last[0] = time.time()
            if item == STOP:
                return
            taken.append(item)

    def report():
        good = [x for x in taken if x is not None]
        print(f"taken={len(taken)} of {k} missing={k - len(set(good))} duplicates={len(good) - len(set(good))}")
        print(f"SUM {sum(good)} EXPECTED {k * (k + 1) // 2}")

    def watchdog():
        while True:
            time.sleep(0.5)
            if time.time() - last[0] > 3:
                print(f"STUCK: nothing taken for 3 s, lock held={lock.locked()}")
                report()
                sys.stdout.flush()
                os._exit(0)

    print(f"mode={mode} pause={pause} slots={slots}")
    threading.Thread(target=watchdog, daemon=True).start()
    ps = [threading.Thread(target=producer, args=(j,), daemon=True) for j in range(1, prod + 1)]
    cs = [threading.Thread(target=consumer, daemon=True) for _ in range(cons)]
    for t in ps + cs:
        t.start()
    for t in ps:
        t.join()
    for _ in cs:
        put(STOP)
    for t in cs:
        t.join()
    print("finished")
    report()


if __name__ == "__main__":
    main()
