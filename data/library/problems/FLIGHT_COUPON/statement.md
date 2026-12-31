You fly from city 1 to city `n` and have one coupon. It halves the price of one flight: a price `c` becomes
`c / 2`, rounded down. How cheap can the trip be?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `m` lines has `a`, `b` and
`c`: a one-way flight from `a` to `b` for the price `c` (1 ≤ c ≤ 10^9).

### Output
The lowest total price, or `-1` if you can't get to city `n`.

> Double the graph: one copy for "coupon not used yet" and one for "coupon used".
