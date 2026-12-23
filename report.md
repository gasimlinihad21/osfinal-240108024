# OS Final Project - Report

Student: Nihad Gasimli | Group: 24.2 | Student ID: 240108024 | University: BANM

## Part A. Machine profile

| Value | Prediction | Result | Why different |
|---|---|---|---|
| CPU cores | | | |
| RAM | | | |
| Running processes | | | |
| Page size | | | |

Q1.

Q2.

## Part B. CPU scheduling

Jobs: P1 (0, 11, 2), P2 (2, 11, 1), P3 (4, 11, 3), P4 (1, 7, 2), P5 (0, 12, 4), P6 (0, 9, 5). Q = 5, variant = PRIO-P.

| Algorithm | Avg W | Avg TAT | Avg R |
|---|---|---|---|
| FCFS | 24.67 | 34.83 | 24.67 |
| SJF | 22.00 | 32.17 | 22.00 |
| RR (Q=5) | 43.17 | 53.33 | 11.33 |
| PRIO-P | 24.83 | 35.00 | 23.00 |

| | Prediction | Result | Why different |
|---|---|---|---|
| Lowest avg waiting | | SJF | |
| Lowest avg response | | RR | |

Paper (photos/b1.jpg) vs sched.py:

B3. Real scheduler

| Copies | Normal priority time | Low priority time |
|---|---|---|
| 1 (baseline) | 12.15 s | - |
| 32 (= logical processors) | avg 67.9 s (64.38 - 71.10) | - |
| 64 (2x) | avg 192.6 s (179.35 - 198.18) | - |
| 128 (4x, half low) | avg 199.7 s (162.31 - 220.65) | avg 383.0 s (282.08 - 491.76) |

| Program | Context switches |
|---|---|
| burn.py | |
| sleeper.py | |

Q3.

Q4.

Q5.

## Part C. Memory and paging

Reference string: 5 5 3 2 0 4 6 6 5 1 3 3 0 5 0 3 1 0 1 2

| Algorithm | F = 5 | F = 6 |
|---|---|---|
| FIFO | 11 | 10 |
| LRU | 11 | 9 |
| OPT | 7 | 7 |
| CLOCK | 11 | 9 |

| | Prediction | Result | Why different |
|---|---|---|---|
| LRU faults with F = 5 | | 11 | |
| One more frame helps FIFO? | | yes, 11 -> 10 | |

Belady string (FIFO 3 frames: 9 faults, 4 frames: 10 faults): 0 3 2 1 0 3 4 0 3 2 1 4

C3. First touch (S/2 = 96 MB)

| Run | Pass 1 time | Pass 2 time | Faults before | Faults after pass 1 | Faults after pass 2 | Memory used |
|---|---|---|---|---|---|---|
| 1 | not noted | not noted | 3518 | 28146 (+24628) | 28147 (+1) | 13.1 / 109.2 / 109.1 MB |
| 2 | 0.020 s | 0.001 s | 3504 | 28132 (+24628) | 28152 (+20) | 13.2 / 109.1 / 109.1 MB |
| 3 | 0.019 s | 0.002 s | 3549 | 28177 (+24628) | 28178 (+1) | 13.3 / 109.3 / 109.3 MB |

Q6.

Q7.

Q8.

## Part D. Threads, synchronization and deadlock

D1. Race (3 threads x 200,000)

| Run | Without lock | With lock |
|---|---|---|
| 1-5 | | |

D2. Bounded buffer (3 producers, 3 consumers, K = 3400, expected sum 5781700)

| Slots | Time |
|---|---|
| 1 | |
| 5 | |
| 50 | |

D3. Dining philosophers: wait-for graph, times each philosopher ate.

Q9.

Q10.

Q11.

## Part E. Disk scheduling and file I/O

Head = 58, requests: 13 44 24 37 17 194 151 8

| Algorithm | Total head movement |
|---|---|
| FCFS | 492 |
| SSTF | 236 |
| SCAN | 332 |
| C-LOOK | 358 |

E2. File I/O (192 MB, median of 3)

| Test | MB/s |
|---|---|
| write 4 KB, no fsync | |
| write 64 KB, no fsync | |
| write 1 MB, no fsync | |
| write 4 KB, fsync at end | |
| write 64 KB, fsync at end | |
| write 1 MB, fsync at end | |
| write 2 MB, 4 KB, fsync every block | |
| first read | |
| second read | |

Q12.

Q13.

Q14.

## What surprised me
