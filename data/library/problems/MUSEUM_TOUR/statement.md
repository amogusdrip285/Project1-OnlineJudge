A museum is a grid of rooms. A visitor starts in the upper left room and wants to end in the lower
right room, moving up, down, left or right, and visiting every open room exactly once. How many
different tours are there?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 6, `n · m` ≥ 2). Then come `n` lines with `m` characters
each: `.` for an open room, `#` for a closed one. The first and the last room are open.

### Output
The number of tours.

> Stop early when it cannot work any more, for example when you reach the last room before all others
> have been visited.
