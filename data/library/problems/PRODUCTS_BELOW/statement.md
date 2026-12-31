Choose one number from list `a` and one from list `b`. In how many ways is the product at most `p`?

### Input
The first line has `n`, `m` and `p` (1 ≤ n, m ≤ 10^5, 1 ≤ p ≤ 10^18). The second line has the `n`
numbers of `a`, the third line the `m` numbers of `b`, all from 1 to 10^9.

### Output
The number of pairs.

> Sort one list. For each number `x` of the other list, count the numbers up to `p / x`.
