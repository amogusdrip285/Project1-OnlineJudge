How many ranges of a list have the greatest common divisor `d`? Answer this for `q` values of `d`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers from 1 to 10^9.
The third line has the `q` values of `d` from 1 to 10^9.

### Output
One line with the number of ranges for each `d`.

> Fix the right end of a range. When the left end moves away, the greatest common divisor only changes
> a few times, because each time it becomes at most half as large.
