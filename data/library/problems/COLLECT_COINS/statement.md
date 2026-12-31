`n` rooms contain coins, and one-way tunnels connect them. You choose any starting room and walk as long as
you like. Rooms can be visited many times, but the coins of a room can be collected only once. How many
coins can you collect at most?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 10^5). The second line has the numbers of coins, from 1 to 10^9.
Each of the next `m` lines has a tunnel from `a` to `b`.

### Output
The largest number of coins.

> Inside a strongly connected component you can visit every room. Between components there are no circles.
