The heights along a path first go up all the time and then go down all the time. (They may also only
go up or only go down.) Here you don't see all heights: `n` can be very large, and the height at
position `x` is `x · (a - x) + b · x`. At which position from 1 to `n` is the path highest? If two
positions are equally high, take the smaller one.

### Input
One line with `n`, `a` and `b` (1 ≤ n ≤ 10^9, 0 ≤ a, b ≤ 10^9).

### Output
The position of the highest point.

> Compare the heights at `x` and `x + 1`. If the path goes up there, the top lies to the right of `x`.
