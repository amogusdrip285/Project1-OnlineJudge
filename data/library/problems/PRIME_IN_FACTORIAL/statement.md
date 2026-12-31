What is the largest `k` such that `m^k` divides `n!`, the product of all numbers from 1 to `n`?

### Input
One line with `n` and `m` (1 ≤ n ≤ 10^18, 2 ≤ m ≤ 10^12).

### Output
The largest `k`.

> First let `m` be a prime `p`. Among 1 to `n`, there are `n / p` multiples of `p`, `n / p²` multiples
> of `p²`, and so on. For other `m`, look at each prime factor.
