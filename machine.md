# Machine profile (Part A)

| Value | Result | Command / tool used |
|---|---|---|
| OS name and version | Windows 11 Pro, 10.0.26300 | PowerShell: (Get-CimInstance Win32_OperatingSystem).Caption and .Version |
| CPU model | Intel Core i9-14900HX | Task Manager, Performance, CPU |
| Physical cores / logical processors | 24 / 32 | Task Manager, Performance, CPU |
| Total / free RAM | 31.7 GB / about 11.3 GB (20.4 GB in use) | Task Manager, Performance |
| Page size | 4096 bytes | mmap.PAGESIZE, printed by touch.py |
| Running processes / threads | 351 / 8382 | Task Manager, Performance, CPU |
| File system of main disk, cluster size | NTFS, 4096 bytes | PowerShell: Get-Volume -DriveLetter C, FileSystem and AllocationUnitSize |
| Last boot time | 2026-12-23 09:51:16 | PowerShell: (Get-CimInstance Win32_OperatingSystem).LastBootUpTime |

Q1. I was furthest off with physical cores (16 against 24). I thought all 32 logical processors came from 2 threads per core, and forgot that the E-cores run only 1 thread each. I wrote the guesses after running the programs.

Q2. All 6 could run at once, because my CPU has 32 logical processors. A scheduler is still needed, because 8382 threads have to share those 32 processors, so the OS must pick which thread runs next.
