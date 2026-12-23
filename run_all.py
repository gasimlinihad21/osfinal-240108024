import sys
import subprocess

PROGRAMS = [
    ["sched.py"],
    ["paging.py", "-v"],
    ["disk.py"],
    ["race.py"],
    ["buffer.py"],
    ["buffer_q10.py", "normal"],
    ["buffer_q10.py", "nolock", "pause"],
    ["buffer_q10.py", "lockfirst"],
    ["philo.py", "1"],
    ["philo.py", "2"],
    ["touch.py"],
    ["burn.py"],
    ["sleeper.py"],
    ["fileio.py"],
]

with open("outputs.txt", "w", encoding="utf-8") as out:
    for args in PROGRAMS:
        print("running", " ".join(args))
        res = subprocess.run([sys.executable] + args, capture_output=True, text=True,
                             input="\n\n\n")
        out.write(f"===== python {' '.join(args)} =====\n")
        out.write(res.stdout)
        out.write(res.stderr)
        out.write("\n")
print("saved outputs.txt")
