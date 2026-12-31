A sequence begins with `a_1, …, a_k`. Every later number is
`a_i = c_1 · a_(i-1) + c_2 · a_(i-2) + … + c_k · a_(i-k)`. Find `a_n`.

### Input
The first line has `k` and `n` (1 ≤ k ≤ 40, 1 ≤ n ≤ 10^18). The second line has `a_1` to `a_k`, the
third line has `c_1` to `c_k`. All these numbers are from 0 to 10^9.

### Output
The number `a_n` modulo 1000000007.

> Write the last `k` numbers as a column. One step is a multiplication by a fixed matrix.
