# Daily log

## Day 1 - 2026-12-18
- Time: TODO (commits at 21:10)
- Did: set up the project with params.txt for my ID. Added sched.py, paging.py, burn.py, sleeper.py and touch.py.
- Problem: Initially had some confusion about how the personal parameters were generated from the student ID and how to use them in the other scripts.
- Learned: How to generate reproducible project parameters using hashing and why each student gets different scheduling, memory and disk values.

## Day 2 - 2026-12-20
- Time: TODO (commits at 20:17)
- Did: cleaned up the code in sched.py, paging.py, params.py and the helper scripts.
- Problem: Some parts of the code were repeated across algorithms, making it harder to maintain. I had to reorganize the logic without changing the results.
- Learned: How different page replacement algorithms make their decisions and why following the exact rules, especially tie-breaking, is important.

## Day 3 - 2026-12-21
- Time: TODO (commit at 20:40)
- Did: added race.py, with and without a lock.
- Problem: The race condition was not always easy to reproduce because thread execution order changes between runs.
- Learned: How race conditions happen when multiple threads access shared data and how threading.Lock() protects critical sections.
