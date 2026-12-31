`k` boxes must go from town 1 to town `n`. Each one-way road can carry a limited number of boxes in
total and has a price per box. What is the lowest total price?

### Input
The first line has `n`, `m` and `k` (2 ≤ n ≤ 200, 1 ≤ m ≤ 1000, 1 ≤ k ≤ 100). Each of the next `m`
lines has a road: from `a`, to `b`, at most `r` boxes (1 ≤ r ≤ 100), price `c` per box (0 ≤ c ≤
10^6).

### Output
The lowest total price, or `-1` if it is impossible to bring all boxes to town `n`.

> Send the boxes one after the other along the cheapest way. Sending a box "backwards" over a used
> road gives its price back, so later boxes can correct earlier decisions.
