Day `i` of the holidays costs `a_i`. A trip lasts one or more days in a row. How many different
trips cost at most `s`?

### Input
The first line has `n` and `s` (1 ≤ n ≤ 10^5, 1 ≤ s ≤ 10^14). The second line has the costs `a_i`
from 1 to 10^9.

### Output
The number of trips.

> For each last day, find the earliest first day that is still cheap enough. All later first days work
> too.
