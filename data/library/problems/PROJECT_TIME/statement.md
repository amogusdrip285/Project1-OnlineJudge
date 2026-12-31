A project has `n` tasks. Task `i` takes `t[i]` days and can start only when all tasks that it depends on are
done. Any number of tasks can run at the same time. How many days does the project take?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). The second line has the times, from 1 to 10^9.
Each of the next `m` lines has `a` and `b`: task `b` can start only after task `a`.

### Output
The smallest number of days, or `-1` if the tasks depend on each other in a circle.
