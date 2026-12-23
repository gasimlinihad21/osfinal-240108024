# Daily log

## Day 1 - 2026-12-18
- Time: commits at 21:10
- Did: set up the project with params.txt for my ID. Added sched.py, paging.py, burn.py, sleeper.py and touch.py.
- Problem: Initially had some confusion about how the personal parameters were generated from the student ID and how to use them in the other scripts.
- Learned: How to generate reproducible project parameters using hashing and why each student gets different scheduling, memory and disk values.

## Day 2 - 2026-12-20
- Time: commits at 20:17
- Did: cleaned up the code in sched.py, paging.py, params.py and the helper scripts.
- Problem: Some parts of the code were repeated across algorithms, making it harder to maintain. I had to reorganize the logic without changing the results.
- Learned: How different page replacement algorithms make their decisions and why following the exact rules, especially tie-breaking, is important.

## Day 3 - 2026-12-21
- Time: commit at 20:40
- Did: added race.py, with and without a lock.
- Problem: The race condition was not always easy to reproduce because thread execution order changes between runs.
- Learned: How race conditions happen when multiple threads access shared data and how threading.Lock() protects critical sections.

## Day 4 - 2026-12-22
- Time: commits from 18:59 to 21:48
- Did: added buffer.py, disk.py, philo.py and fileio.py. sched.py can now take the quantum from the command line.
- Problem: Managing synchronization between producers and consumers required careful ordering of semaphore and lock operations. I also had to make sure that all produced items were consumed exactly once.
- Learned: How semaphores and locks coordinate threads, how deadlocks can occur in dining philosophers, and how disk scheduling algorithms calculate head movement.

## Day 5 - 2026-12-23
- Time: first commit at 11:05
- Did: ran the measurements and took screenshots, filled in machine.md, did b1 and c1 on paper, wrote the late predictions, worked on the report. Fixed the missing output in philo.py, extended run_all.py and wrote race_demo.py.
- Problem: One run of run_all.py was much slower than normal (burn.py took 45.72 s instead of about 12 s). I ran it again and got 12.07 s. I did not find the exact reason.
- Learned: `counter += 1` lost no updates in my Python, but `counter += one()` lost about 266,000 of 600,000, because a thread switch can happen at the function call.
NOTE: The log and AI-use entries for 18–23 Dec were committed on 23 Dec after 16:50, with earlier dates set on the commits

