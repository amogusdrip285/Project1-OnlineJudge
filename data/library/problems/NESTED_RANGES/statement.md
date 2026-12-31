For each of `n` ranges on a line, count how many of the other ranges it contains, and how many of
the others contain it. Range `[a, b]` contains `[c, d]` if `a ≤ c` and `d ≤ b`. All ranges are
different.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has the ends `a` and `b` of a
range (1 ≤ a < b ≤ 10^9).

### Output
The first line has, for each range, how many others it contains. The second line has, for each
range, how many others contain it.

> Sort by the left end, longer ranges first. Then a range can only contain ranges that come later, so
> you just compare right ends.
