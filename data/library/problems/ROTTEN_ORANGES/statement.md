A box of oranges is a grid: `R` is a rotten orange, `F` a fresh one, `.` an empty place. Every
minute, fresh oranges that share a side with a rotten one become rotten too. After how many minutes
is no fresh orange left?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 500). Then come `n` lines with `m` characters each.

### Output
The number of minutes, or `-1` if some orange stays fresh forever.

> Put all rotten oranges into the queue at the start, all with time 0.
