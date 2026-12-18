# paging.py - page replacement simulator (Part C2)
# usage: python paging.py [params.txt] [-v]
#   -v  print the frames after every step (to compare with the paper)
import sys
import random
from common import header, read_params


def step_line(i, page, frames, fault, extra=""):
    cells = " ".join("-" if x is None else str(x) for x in frames)
    print(f"  {i+1:>2}: ref {page} | {cells} | {'F' if fault else ' '} {extra}")


def fifo(ref, nf, verbose=False):
    frames = [None] * nf
    nxt = 0                              # frame that was loaded longest ago
    faults = 0
    for i, page in enumerate(ref):
        fault = page not in frames
        if fault:
            faults += 1
            frames[nxt] = page           # empty frames are also filled 0,1,2...
            nxt = (nxt + 1) % nf
        if verbose:
            step_line(i, page, frames, fault)
    return faults


def lru(ref, nf, verbose=False):
    frames = [None] * nf
    last = {}                            # page -> last time used
    faults = 0
    for i, page in enumerate(ref):
        fault = page not in frames
        if fault:
            faults += 1
            if None in frames:
                k = frames.index(None)
            else:
                k = min(range(nf), key=lambda f: last[frames[f]])
            frames[k] = page
        last[page] = i
        if verbose:
            step_line(i, page, frames, fault)
    return faults


def opt(ref, nf, verbose=False):
    frames = [None] * nf
    loaded = [0] * nf                    # time the page in each frame was loaded
    faults = 0
    for i, page in enumerate(ref):
        fault = page not in frames
        if fault:
            faults += 1
            if None in frames:
                k = frames.index(None)
            else:
                def key(f):
                    rest = ref[i+1:]
                    nxt = rest.index(frames[f]) if frames[f] in rest else len(ref)
                    # farthest next use first; if never used: earliest loaded
                    return (-nxt, loaded[f])
                k = min(range(nf), key=key)
            frames[k] = page
            loaded[k] = i
        if verbose:
            step_line(i, page, frames, fault)
    return faults


def clock(ref, nf, verbose=False):
    frames = [None] * nf
    r = [0] * nf
    hand = 0
    faults = 0
    for i, page in enumerate(ref):
        fault = page not in frames
        if not fault:
            r[frames.index(page)] = 1    # hit: only R = 1, hand stays
        else:
            faults += 1
            while frames[hand] is not None and r[hand] == 1:
                r[hand] = 0              # second chance
                hand = (hand + 1) % nf
            frames[hand] = page
            r[hand] = 1
            hand = (hand + 1) % nf
        if verbose:
            step_line(i, page, frames, fault, f"R={''.join(map(str, r))} hand={hand}")
    return faults


ALGS = [("FIFO", fifo), ("LRU", lru), ("OPT", opt), ("CLOCK", clock)]


def belady_search():
    """Find a string of length 12 where FIFO has more faults with 4 frames than with 3."""
    rnd = random.Random(240108024)
    tries = 0
    while True:
        tries += 1
        s = [rnd.randint(0, 4) for _ in range(12)]
        if fifo(s, 4) > fifo(s, 3):
            return s, tries


def main():
    args = [a for a in sys.argv[1:] if a != "-v"]
    verbose = "-v" in sys.argv
    p = read_params(args[0] if args else "params.txt")
    header(p["sid"])
    ref, F = p["ref"], p["F"]
    print("Reference:", " ".join(map(str, ref)))
    for nf in (F, F + 1):
        for name, func in ALGS:
            if verbose:
                print(f"\n{name} with {nf} frames:")
            n = func(ref, nf, verbose)
            print(f"FAULTS {name} F={nf} {n}")
    s, tries = belady_search()
    print(f"\nBelady string (found after {tries} random tries):", " ".join(map(str, s)))
    print(f"FIFO F=3: {fifo(s, 3)} faults, FIFO F=4: {fifo(s, 4)} faults")


if __name__ == "__main__":
    main()
