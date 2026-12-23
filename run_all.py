import sys
import subprocess

PROGRAMS = [
    ["sched.py"],
    ["paging.py", "-v"],
    ["disk.py"],
    ["race.py"],
    ["buffer.py"],
    ["philo.py", "2"],
]

with open("outputs.txt", "w", encoding="utf-8") as out:
    for args in PROGRAMS:
        print("running", " ".join(args))
        res = subprocess.run([sys.executable] + args, capture_output=True, text=True)
        out.write(f"===== python {' '.join(args)} =====\n")
        out.write(res.stdout)
        out.write(res.stderr)
        out.write("\n")
print("saved outputs.txt")
