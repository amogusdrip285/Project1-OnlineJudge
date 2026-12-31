Some buses are free, others need one ticket each. What is the smallest number of tickets you need to
get from stop 1 to every other stop?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 10^5). Each of the next `m` lines has `a`, `b` and `c`: a
bus from `a` to `b` that is free (`c = 0`) or needs one ticket (`c = 1`). Buses go only in this
direction.

### Output
One line with the smallest number of tickets for the stops 1 to `n`; `-1` for stops you cannot
reach.

> Put stops reached with a free bus at the front of the queue, and the others at the back.
