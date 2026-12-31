`n` friends each bring one gift. The gifts are mixed and everyone gets one. In how many ways can this happen
so that nobody gets their own gift?

### Input
One integer `n` (1 ≤ n ≤ 10^6).

### Output
The number of ways, modulo 10^9 + 7.

> Let `d(n)` be the answer. Friend `n` gets the gift of somebody else, `k`. Either `k` gets the gift of `n`,
> or not: this gives a rule with `d(n-1)` and `d(n-2)`.
