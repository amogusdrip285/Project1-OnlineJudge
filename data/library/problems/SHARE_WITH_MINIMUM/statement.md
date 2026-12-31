`n` equal candies are shared among `k` children. Child `i` must get at least `m_i` candies. In how
many ways can this be done?

### Input
The first line has `n` and `k` (0 ≤ n ≤ 10^6, 1 ≤ k ≤ 10^5). The second line has the `k` numbers
`m_i` from 0 to 10^6.

### Output
The number of ways modulo 1000000007.

> Give everybody their minimum first. The rest can be shared freely: put `k - 1` separators between
> the remaining candies.
