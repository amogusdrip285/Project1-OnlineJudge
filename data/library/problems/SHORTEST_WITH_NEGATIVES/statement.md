A shop writes down its profit for `n` days; on bad days it is negative. What is the smallest number
of days in a row with a total profit of at least `k`?

### Input
The first line has `n` and `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^14). The second line has the `n` profits
from -10^9 to 10^9.

### Output
The smallest number of days, or `-1` if it is impossible.

> Use prefix sums and a queue of possible starts. A start with a larger prefix sum than a later one is
> useless, and a start that has been used once is never better again.
