You have `k` coins. In each of `n` rounds of a game you win or lose exactly one coin. In how many
ways can the `n` rounds go so that you never have less than 0 coins and have exactly `e` coins in
the end?

### Input
One line with `n`, `k` and `e` (1 ≤ n ≤ 10^6, 0 ≤ k, e ≤ 10^6).

### Output
The number of ways modulo 1000000007.

> Count all ways first. For a way that goes below 0, mirror the part up to the first time it reaches
> -1. This gives exactly the ways that start at `-k - 2`.
