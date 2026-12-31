Ski runs lead from one point to a lower one, so you can never ski in a circle. In how many ways can you ski
from point 1 to point `n`?

### Input
The first line has `n` and `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has a run from `a`
to `b`. Two runs between the same points give different ways.

### Output
The number of ways, modulo 10^9 + 7.

> The number of ways to a point is the sum over all runs that end there. In which order must you compute them?
