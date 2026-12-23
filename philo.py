import os
import sys
import time
import threading
from common import header, read_params

N = 5
forks = [threading.Lock() for _ in range(N)]
owner = [None] * N
eaten = [0] * N
last_eat = time.time()
stop = False


def take(f, i):
    forks[f].acquire()
    owner[f] = i


def put(f):
    owner[f] = None
    forks[f].release()


def philosopher(i, version):
    global last_eat
    left, right = i, (i + 1) % N
    first, second = left, right
    if version == 2 and right < left:
        first, second = right, left
    while not stop:
        take(first, i)
        time.sleep(0.1)
        take(second, i)
        eaten[i] += 1
        last_eat = time.time()
        time.sleep(0.05)
        put(second)
        put(first)
        time.sleep(0.05)


def watchdog():
    while not stop:
        time.sleep(0.5)
        if time.time() - last_eat > 3:
            print("DEADLOCK")
            for f in range(N):
                print(f"  fork {f}: held by P{owner[f]}")
            print("eaten:", eaten)
            sys.stdout.flush()
            os._exit(0)


def main():
    global stop
    p = read_params()
    header(p["sid"])
    version = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    print(f"version {version}")
    for i in range(N):
        threading.Thread(target=philosopher, args=(i, version), daemon=True).start()
    threading.Thread(target=watchdog, daemon=True).start()
    time.sleep(seconds)
    stop = True
    print(f"no deadlock in {seconds} s")
    for i in range(N):
        print(f"  P{i} ate {eaten[i]} times")


if __name__ == "__main__":
    main()
