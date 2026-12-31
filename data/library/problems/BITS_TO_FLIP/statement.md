In one step you change a single binary digit of a number. How many steps turn `a` into `b`? Add up
the answers for all pairs of numbers from a list.

### Input
The first line has `n` (2 ≤ n ≤ 10^5). The second line has `n` integers from 0 to 10^9.

### Output
The sum of the steps over all pairs of different positions.

> Look at each binary digit on its own. If `k` of the `n` numbers have a 1 there, then `k · (n - k)`
> pairs differ in this digit.
