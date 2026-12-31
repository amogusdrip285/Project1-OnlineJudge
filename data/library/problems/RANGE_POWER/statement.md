In a range of numbers, let `c` be how often a value `x` occurs. The power of the range is the sum of
`c² · x` over all different values `x`. Answer `q` questions about ranges.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers from 1 to 10^5. Each of
the next `q` lines has `l` and `r` (1 ≤ l ≤ r ≤ n).

### Output
One line with the power for each question.

> Adding or removing one number at the end of a range changes the power in a simple way. Mo's algorithm sorts
> the questions so that the ends move little.
