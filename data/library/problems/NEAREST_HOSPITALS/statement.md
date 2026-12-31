`k` of the `n` towns have a hospital. Which two hospitals are closest to each other? Find the length
of the shortest way between them.

### Input
The first line has `n`, `m` and `k` (2 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5, 2 ≤ k ≤ n). The second line has the
`k` different towns with a hospital. Each of the next `m` lines has two towns and the length (1 to
10^9) of a road, usable in both directions.

### Output
The length of the shortest way between two different hospitals, or `-1` if no two are connected.

> Start at all hospitals at once and remember for each town which hospital reached it first. Look at
> the roads where two areas meet.
