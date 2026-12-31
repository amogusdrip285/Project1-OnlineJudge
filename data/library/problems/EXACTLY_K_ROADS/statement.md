A truck driver must use exactly `k` roads on the way from town 1 to town `n`; roads and towns may be
used several times. How long is the shortest such way?

### Input
The first line has `n`, `m` and `k` (1 ≤ n ≤ 60, 1 ≤ m ≤ 5000, 1 ≤ k ≤ 10^9). Each of the next `m`
lines has a one-way road from `a` to `b` with the length `w` (1 ≤ w ≤ 10^9). A road may lead back to
the same town.

### Output
The length of the shortest way, or `-1` if it is impossible.

> Take a table with the shortest ways of exactly `p` roads. Two such tables can be combined like a
> matrix product, with "minimum" in place of "plus" and "plus" in place of "times".
