Every flight has a duration and a price. You have `k` coins. What is the shortest total duration
from city 1 to city `n` that you can pay for?

### Input
The first line has `n`, `m` and `k` (2 ≤ n ≤ 200, 0 ≤ m ≤ 2000, 0 ≤ k ≤ 500). Each of the next `m`
lines has `a`, `b`, the duration `t` (1 ≤ t ≤ 10^6) and the price `c` (0 ≤ c ≤ 500) of a flight from
`a` to `b`.

### Output
The shortest duration, or `-1` if you cannot get there.

> Use Dijkstra's algorithm on pairs: the city and the coins that are left.
