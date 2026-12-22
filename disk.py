import sys
from common import header, read_params


def fcfs(head, reqs):
    return list(reqs)


def sstf(head, reqs):
    left = list(reqs)
    order = []
    pos = head
    while left:
        nxt = min(left, key=lambda r: (abs(r - pos), r))
        order.append(nxt)
        left.remove(nxt)
        pos = nxt
    return order


def scan(head, reqs):
    up = sorted(r for r in reqs if r >= head)
    down = sorted((r for r in reqs if r < head), reverse=True)
    if down:
        turn = [] if up and up[-1] == 199 else [199]
        return up + turn + down
    return up


def clook(head, reqs):
    up = sorted(r for r in reqs if r >= head)
    low = sorted(r for r in reqs if r < head)
    return up + low


def total(head, path):
    move = 0
    pos = head
    for r in path:
        move += abs(r - pos)
        pos = r
    return move


def main():
    p = read_params(sys.argv[1] if len(sys.argv) > 1 else "params.txt")
    header(p["sid"])
    head, reqs = p["HEAD"], p["disk"]
    print(f"head={head} requests={' '.join(map(str, reqs))}")
    for name, func in [("FCFS", fcfs), ("SSTF", sstf), ("SCAN", scan), ("CLOOK", clook)]:
        path = func(head, reqs)
        served = list(path)
        if name == "SCAN" and len(path) > len(reqs):
            served.remove(199)
        print(f"{name} order: {' '.join(map(str, served))}")
        print(f"TOTAL {name} {total(head, path)}")


if __name__ == "__main__":
    main()
