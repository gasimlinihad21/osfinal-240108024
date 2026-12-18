# common.py - shared helpers: header line and reading params.txt
import socket
import datetime


def header(sid):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"ID={sid} HOST={socket.gethostname()} TIME={now}")


def read_params(path="params.txt"):
    """Read the output of params.py back into a dict."""
    p = {"jobs": []}
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    in_jobs = False
    for line in lines:
        key, _, val = line.partition(":")
        key = key.strip()
        val = val.strip()
        if key == "Jobs (name, arrival, burst, priority)":
            in_jobs = True
            continue
        if in_jobs and line.strip().startswith("P"):
            name, arr, burst, prio = line.split()
            p["jobs"].append((name, int(arr), int(burst), int(prio)))
            continue
        in_jobs = False
        if key == "Student ID":
            p["sid"] = val
        elif key == "Variant V":
            p["V"] = int(val.split()[0])
        elif key == "RR quantum Q":
            p["Q"] = int(val)
        elif key == "Frames F":
            p["F"] = int(val)
        elif key == "Reference str":
            p["ref"] = [int(x) for x in val.split()]
        elif key == "Buffer slots":
            parts = val.replace(":", " ").split()
            p["BUF"] = int(parts[0])
            p["PROD"] = int(parts[2])
            p["CONS"] = int(parts[4])
            p["K"] = int(parts[7])
        elif key == "File size":
            p["S"] = int(val.split()[0])
        elif key == "Disk head":
            p["HEAD"] = int(val.split()[0])
        elif key == "Disk requests":
            p["disk"] = [int(x) for x in val.split()]
    return p
