import sys
import threading
from common import header, read_params

N = 200_000
counter = 0


def one():
    return 1


def add():
    global counter
    for _ in range(N):
        counter += one()


p = read_params()
header(p["sid"])
sys.setswitchinterval(0.000001)
expected = p["PROD"] * N
for run in range(1, 6):
    counter = 0
    ts = [threading.Thread(target=add) for _ in range(p["PROD"])]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print(f"run {run}: counter={counter} lost={expected - counter}")
