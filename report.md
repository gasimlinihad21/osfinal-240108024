# OS Final Project - Report

Nihad Gasimli | Group 24.2 | ID 240108024 | BANM

I wrote the predictions on 23 Dec 2026, after running the programs.

## Part A. My machine

| | Prediction | Result | Why different |
|---|---|---|---|
| CPU cores | 16 physical, 32 logical | 24 physical, 32 logical | I forgot that E-cores run only 1 thread each |
| RAM | 32 GB | 31.7 GB | almost the same |
| Processes | about 420 | 351 | Fewer background services and browser processes were running than I estimated |
| Page size | 4 KB | 4096 bytes | same |

**Q1. Which guess was furthest from the truth, and why?**

I was furthest off with physical cores (16 against 24). I thought all 32 logical processors came from 2 threads per core, and forgot that the E-cores run only 1 thread each. I wrote the guesses after running the programs.

**Q2. How many of the 6 jobs could really run at the same time? Why does a CPU scheduler still make sense?**

All 6 could run at once, because my CPU has 32 logical processors. A scheduler is still needed, because 8382 threads have to share those 32 processors, so the OS must pick which thread runs next.

## Part B. CPU scheduling

Q = 5, variant = preemptive Priority (PRIO-P)

| Algorithm | Waiting | Turnaround | Response |
|---|---|---|---|
| FCFS | 24.67 | 34.83 | 24.67 |
| SJF | 22.00 | 32.17 | 22.00 |
| RR | 43.17 | 53.33 | 11.33 |
| PRIO-P | 24.83 | 35.00 | 23.00 |

| | Prediction | Result | Why different |
|---|---|---|---|
| Lowest waiting | SJF | SJF | same |
| Lowest response | FCFS | RR | RR gives every job a turn early (P3 starts at 25). In FCFS, P3 waits until 50. |

**Paper (photos/b1.jpg, b1_2.jpg, b1_3.jpg) and sched.py: who was wrong?**

The programs were right and my paper was wrong in three places. For P4 in Round Robin I wrote a waiting time of 56, but it is 45 - 7 = 38 (the average 43.17 is correct). I misread the ready queue at t = 51: it should be P3, P1, P5, P2. In the Clock table (photos/c1_2.jpg) four F marks are one row too low: they belong to steps 9, 10, 11 and 13. The charts, the frames and the totals agree with the programs. I did the paper work on 23 Dec, after writing the programs.

**B3. Real scheduler (burn.py)**

| Copies | Average time |
|---|---|
| 1 | 12.15 s |
| 32 | 67.9 s |
| 64 | 192.6 s |
| 128, the 64 normal copies | 199.7 s |
| 128, the 64 low priority copies | 383.0 s |

Context switches in about 8 s: burn.py 9590, sleeper.py 904.

**Q3. Which algorithm had the lowest waiting time and which the lowest response time? Why not the same one?**

SJF had the lowest waiting time (22.00), because short jobs finish quickly and do not get stuck behind long ones. RR had the lowest response time (11.33), because every job gets a short time slice early.

**Q4. Did the low priority copies finish later? Did twice as many copies take twice as long?**

Yes, the low priority copies finished later (383.0 s against 199.7 s), because the OS gives the CPU to normal priority first. Doubling the copies more than doubled the time (67.9 s to 192.6 s, 2.8 times), because 64 copies are more than my 32 logical processors, so they must share them, and this adds contention and scheduling overhead.

**Q5. Why does the sleeping program have a different kind of context switches from burn.py?**

sleeper.py makes voluntary context switches, because it gives up the CPU itself when it sleeps. burn.py makes involuntary ones, because it never stops by itself and the OS takes the CPU away.

## Part C. Memory and paging

| Algorithm | 5 frames | 6 frames |
|---|---|---|
| FIFO | 11 | 10 |
| LRU | 11 | 9 |
| OPT | 7 | 7 |
| CLOCK | 11 | 9 |

| | Prediction | Result | Why different |
|---|---|---|---|
| LRU faults, 5 frames | about 8 | 11 | 7 different pages must be loaded once, and pages 5, 3, 0 and 2 were removed and loaded again: 7 + 4 = 11 |
| 6th frame helps FIFO? | not much | a little, 11 to 10 | The extra frame kept one more page in memory and saved one fault. |

FIFO with more faults on 4 frames (10) than on 3 frames (9): 0 3 2 1 0 3 4 0 3 2 1 4

**C3. First touch (96 MB)**

| Run | Pass 1 | Pass 2 | Faults: start, after pass 1, after pass 2 | Memory (MB) |
|---|---|---|---|---|
| 1 | not noted | not noted | 3518, 28146, 28147 | 13.1, 109.2, 109.1 |
| 2 | 0.020 s | 0.001 s | 3504, 28132, 28152 | 13.2, 109.1, 109.1 |
| 3 | 0.019 s | 0.002 s | 3549, 28177, 28178 | 13.3, 109.3, 109.3 |

Pass 1 added 24628 faults in every run.

**Q6. Why is the first pass slower? How many faults did you expect, and how many did you see?**

In the first pass the pages are not in the memory of the process yet, so each one causes a page fault and the OS must give it a frame. In the second pass they are already there. I expected 96 MB / 4 KB = 24576 faults and saw 24628. The 52 extra faults probably come from Python itself.

**Q7. Are these faults the same kind as in the simulator? What are minor and major faults?**

The idea is the same: the page is not there when it is needed. But my faults in touch.py are minor faults, solved in RAM without reading the disk. The simulator models loading a page from disk, which is a major fault.

**Q8. Which algorithm was best? How far was LRU from OPT? Why can a real OS not use OPT?**

OPT was best with 7 faults. LRU had 11, so it was 4 faults worse. A real OS cannot use OPT, because it cannot know which pages will be needed in the future.

## Part D. Threads and deadlock

| | Prediction | Result | Why different |
|---|---|---|---|
| Lost updates of 600000 | about 250000 | 0 in race.py, 266306 in race_demo.py | see D1 |
| Fastest buffer | 5 slots | 50 slots | With 50 slots the producer sleeps less often than with 5. |

**D1. Race (3 threads, 200000 each)**

| Run | race.py, no lock | race.py, lock | race_demo.py, no lock |
|---|---|---|---|
| 1 | lost 0, 0.014 s | lost 0, 0.027 s | lost 274977 |
| 2 | lost 0, 0.013 s | lost 0, 0.027 s | lost 259145 |
| 3 | lost 0, 0.013 s | lost 0, 0.027 s | lost 263248 |
| 4 | lost 0, 0.013 s | lost 0, 0.028 s | lost 255757 |
| 5 | lost 0, 0.012 s | lost 0, 0.029 s | lost 278405 |

The lock made it 2.16x slower. With switch interval 0.000001, race.py still lost 0.

The switch interval is how often a waiting thread asks for its turn. Python did not switch threads inside `counter += 1`, so nothing was lost. In race_demo.py (`counter += one()`) the function call is between the read and the write, so a switch can happen there and updates are lost.

**D2. Buffer (sum 5781700, correct)**

| Slots | Time |
|---|---|
| 1 | 0.048 s |
| 5 | 0.018 s |
| 50 | 0.005 s |

**D3. Philosophers**

Version 1: deadlock, everyone held one fork and nobody ate (photos/d3_deadlock.png).

Version 2: 30 s without deadlock (photos/d3_fixed.png). P0 to P4 ate 74, 149, 149, 149, 74 times.

**Q9. Draw the wait-for graph. Which Coffman condition does the fix break?**

Each philosopher holds one fork and waits for the next one: P0 waits for P1, P1 for P2, P2 for P3, P3 for P4, and P4 for P0.

![Wait-for graph](photos/d3_waitfor.png)

In my fix P4 takes fork 0 first. This breaks circular wait.

**Q10. What goes wrong without the Lock? What if you take the Lock before the semaphore?**

| Test | Taken | Missing | Duplicates | Result |
|---|---|---|---|---|
| normal | 3400 | 0 | 0 | finished |
| no lock, with a pause | 3402 | 1149 | 1151 | stuck, wrong sum 5782917 |
| lock first | 0 | 3400 | 0 | stuck |

Without the lock (with a small pause added to make it visible), two threads used the same slot, so 1149 items were missing and 1151 were duplicates. With the lock taken first the program got stuck with 0 items taken, because a thread held the lock while it waited on the semaphore, and nobody else could get the lock to wake it up.

**Q11. Explain the times for 1, 5 and 50 slots.**

When the buffer is full, the producer must sleep until a consumer frees a slot. With 50 slots this happens far less often than with 5 or 1, so there are fewer context switches and it is faster.

## Part E. Disk and files

Head = 58, requests: 13 44 24 37 17 194 151 8

| Algorithm | Head movement |
|---|---|
| FCFS | 492 |
| SSTF | 236 |
| SCAN | 332 |
| C-LOOK | 358 |

| | Prediction | Result | Why different |
|---|---|---|---|
| Faster blocks | 4 KB | 1 MB | 192 MB needs 192 write calls with 1 MB blocks, but 49152 with 4 KB blocks. |
| fsync after every block | about 100x slower | 139x (run 1), 32x (run 2) | It forces 512 slow flushes to the disk. The exact number depends on caching. |

**E2. File speed in MB/s (192 MB, median of 3)**

| Test | Run 1 | Run 2 |
|---|---|---|
| write 4 KB, no fsync | 1196.7 | 379.7 |
| write 64 KB, no fsync | 3444.9 | 1968.4 |
| write 1 MB, no fsync | 4001.4 | 2028.9 |
| write 4 KB, fsync at end | 588.7 | 406.5 |
| write 64 KB, fsync at end | 549.9 | 1523.0 |
| write 1 MB, fsync at end | 712.8 | 1464.4 |
| write 2 MB, 4 KB, fsync every block | 8.6 | 11.9 |
| first read | 943.7 | 2045.1 |
| second read | 1124.6 | 1641.2 |

**Q12. Why can writing without fsync be faster than the disk? Where is the data then?**

Because the data goes only to the page cache of the OS in RAM. It is written to the disk later, so the speed I measure is mostly the speed of RAM.

**Q13. Why is the second read faster? What would make it slow again?**

The second read can be faster because the data is already in RAM. In run 1 it was faster, in run 2 it was not. The program writes the file just before reading it, so probably the first read also came from RAM. A restart, or using so much memory that the cache is emptied, would make it slow again.

**Q14. Is disk scheduling still useful for an SSD?**

The head movement itself does not matter on an SSD, so saving it (492 for FCFS, 236 for SSTF) does not help. Scheduling is still useful for joining small requests and reducing the cost of each command. Small requests are slow on an SSD too: 4 KB writes with fsync after every block reached only 8.6 MB/s.

## What surprised me

The result that surprised me most was how much fsync and contention changed workloads that looked simple. 4 KB writes with fsync after every block dropped to 8.6 MB/s, and 64 copies of burn.py jumped to 192.6 s instead of scaling linearly. On paper it is easy to think that doubling the work roughly doubles the time. In practice, OS queues, the cache and blocking calls dominate once you cross a limit, such as my 32 logical processors.

I also did not expect my paper and the simulator to differ so easily in the queue order and the F marks. It needs careful work step by step. Overall, I learned that the behavior of a real system depends more on contention and on when data really reaches the disk than on the raw specs.
