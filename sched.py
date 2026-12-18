# sched.py - CPU scheduling simulator (Part B)
# usage: python sched.py [params.txt]
# Runs FCFS, SJF, RR and the variant algorithm V from params.txt.
import sys
from fractions import Fraction
from common import header, read_params


def num(job):
    return int(job[0][1:])          # "P3" -> 3


def tie(job):
    return (job[1], num(job))       # earlier arrival, then smaller number


def nonpreemptive(jobs, pick):
    """Generic non-preemptive scheduler. pick(ready, t) returns the job to run."""
    t = 0
    left = list(jobs)
    gantt = []
    while left:
        ready = [j for j in left if j[1] <= t]
        if not ready:
            t = min(j[1] for j in left)      # CPU idle until next arrival
            continue
        j = pick(ready, t)
        gantt.append((j[0], t, t + j[2]))
        t += j[2]
        left.remove(j)
    return gantt


def fcfs(jobs):
    return nonpreemptive(jobs, lambda ready, t: min(ready, key=tie))


def sjf(jobs):
    return nonpreemptive(jobs, lambda ready, t: min(ready, key=lambda j: (j[2],) + tie(j)))


def prio_np(jobs):
    return nonpreemptive(jobs, lambda ready, t: min(ready, key=lambda j: (j[3],) + tie(j)))


def hrrn(jobs):
    def pick(ready, t):
        # highest ratio first; Fraction keeps the comparison exact
        return min(ready, key=lambda j: (-Fraction(t - j[1] + j[2], j[2]),) + tie(j))
    return nonpreemptive(jobs, pick)


def preemptive(jobs, value):
    """Decide again every time unit. value(job, remaining) - smaller is better.
    The running job keeps the CPU if another job is exactly as good."""
    rem = {j[0]: j[2] for j in jobs}
    t = 0
    running = None
    gantt = []
    while any(rem.values()):
        ready = [j for j in jobs if j[1] <= t and rem[j[0]] > 0]
        if not ready:
            t += 1
            running = None
            continue
        best = min(ready, key=lambda j: (value(j, rem[j[0]]),) + tie(j))
        if running is not None and rem[running[0]] > 0 and \
                value(running, rem[running[0]]) == value(best, rem[best[0]]):
            best = running
        running = best
        rem[best[0]] -= 1
        if gantt and gantt[-1][0] == best[0] and gantt[-1][2] == t:
            gantt[-1] = (best[0], gantt[-1][1], t + 1)   # extend the same block
        else:
            gantt.append((best[0], t, t + 1))
        t += 1
    return gantt


def srtf(jobs):
    return preemptive(jobs, lambda j, r: r)


def prio_p(jobs):
    return preemptive(jobs, lambda j, r: j[3])


def rr(jobs, q):
    order = sorted(jobs, key=tie)
    rem = {j[0]: j[2] for j in jobs}
    queue = []
    t = 0
    i = 0                       # index of next job to arrive
    gantt = []

    def arrivals(upto):
        nonlocal i
        while i < len(order) and order[i][1] <= upto:
            queue.append(order[i])
            i += 1

    while i < len(order) or queue:
        arrivals(t)
        if not queue:
            t = order[i][1]          # idle until next arrival
            continue
        j = queue.pop(0)
        run = min(q, rem[j[0]])
        gantt.append((j[0], t, t + run))
        t += run
        rem[j[0]] -= run
        arrivals(t)                  # new arrivals go first ...
        if rem[j[0]] > 0:
            queue.append(j)          # ... then the job that used its quantum
    return gantt


def stats(jobs, gantt):
    first, done = {}, {}
    for name, s, e in gantt:
        first.setdefault(name, s)
        done[name] = e
    rows = []
    for name, arr, burst, prio in jobs:
        tat = done[name] - arr
        rows.append((name, tat - burst, tat, first[name] - arr))
    return rows


def show(alg, jobs, gantt):
    print(f"\n== {alg} ==")
    print("".join(f"|{n} {s}-{e} " for n, s, e in gantt) + "|")
    rows = stats(jobs, gantt)
    print("job  W  TAT  R")
    for r in rows:
        print(f"{r[0]:<4} {r[1]:>2} {r[2]:>4} {r[3]:>2}")
    n = len(rows)
    w = sum(r[1] for r in rows) / n
    tat = sum(r[2] for r in rows) / n
    resp = sum(r[3] for r in rows) / n
    print(f"AVG {alg} W={w:.2f} TAT={tat:.2f} R={resp:.2f}")


def main():
    p = read_params(sys.argv[1] if len(sys.argv) > 1 else "params.txt")
    header(p["sid"])
    jobs = p["jobs"]
    variants = {1: ("SRTF", srtf), 2: ("PRIO-P", prio_p),
                3: ("PRIO-NP", prio_np), 4: ("HRRN", hrrn)}
    vname, vfunc = variants[p["V"]]
    print(f"Q={p['Q']} variant={vname}")
    show("FCFS", jobs, fcfs(jobs))
    show("SJF", jobs, sjf(jobs))
    show("RR", jobs, rr(jobs, p["Q"]))
    show(vname, jobs, vfunc(jobs))


if __name__ == "__main__":
    main()
