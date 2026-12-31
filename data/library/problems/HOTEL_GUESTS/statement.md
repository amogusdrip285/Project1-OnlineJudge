Each of `n` guests stays in a hotel from day `a` to day `b`, both included. On which day are the
most guests there? Take the first such day.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has `a` and `b` (1 ≤ a ≤ b ≤
10^9).

### Output
The day and the number of guests on that day.

> An array with 10^9 entries is too large. But the number of guests only changes on at most `2n` days:
> store those in a sorted map.
