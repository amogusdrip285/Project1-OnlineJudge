Answer many questions about the same list: what is the sum of the numbers from position `l` to
position `r`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers, each with absolute
value at most 10^9. Each of the next `q` lines has `l` and `r` (1 ≤ l ≤ r ≤ n).

### Output
For each question, the sum on its own line.

> Adding up each range again is too slow. Store the sum of the first `i` numbers for every `i`; every
> range is then the difference of two stored sums.
