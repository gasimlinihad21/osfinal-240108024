# Predictions

Written on 23 Dec 2026, after the programs had been run. I did not write predictions before starting. These are what I would have expected, not real predictions.

## Part A
- CPU cores: 32 logical processors and 16 physical cores
- RAM: 32 GB
- Running processes: around 420, mostly browser tabs and background apps
- Page size: 4 KB

## Part B
- Lowest average waiting time: SJF, since shorter tasks finish quickly without getting stuck behind long ones
- Lowest average response time: FCFS, because it runs jobs straight in arrival order without wasting time switching between them

## Part C
- LRU faults with F = 5 frames: around 8
- Will one more frame help FIFO? Probably not much, because it still evicts pages strictly by load order rather than how often they are used

## Part D
- D1, lost updates out of 600,000: around 250,000, since the threads will constantly read stale values and overwrite each other
- D2, fastest buffer size: 5 slots as a middle ground. 1 slot blocks too often, 50 slots feels unnecessarily large

## Part E
- 4 KB or 1 MB blocks: 4 KB might be faster since smaller pieces write out more quickly
- fsync after every block: around 100 times slower, because it forces the disk to flush after every single write
