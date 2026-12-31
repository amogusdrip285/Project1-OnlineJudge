A town has `n` sights. One-way walks always lead from a sight to one with a larger number, and each walk
takes some minutes. You start at sight 1 and must be at sight `n` after at most `T` minutes. How many sights
can you visit at most, including the first and the last?

### Input
The first line has `n`, `m` and `T` (2 ≤ n ≤ 1000, 1 ≤ m ≤ 5000, 1 ≤ T ≤ 10^9). Each of the next `m` lines
has `a`, `b` and `t`: a walk from `a` to `b` that takes `t` minutes (a < b, 1 ≤ t ≤ 10^9).

### Output
The largest number of sights, or `0` if you can't reach sight `n` in time.

> `T` is too large for a table. Store the smallest time for each sight and each number of visited sights.
