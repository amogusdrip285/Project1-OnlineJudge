There are `k` kinds of fruit, written as the bits 0 to `k - 1`. Each of `n` children has a basket,
given as a number whose bits show the kinds inside. For each of `q` sets of kinds: how many baskets
contain only kinds from this set?

### Input
The first line has `k`, `n` and `q` (1 ≤ k ≤ 17, 1 ≤ n, q ≤ 10^5). The second line has the `n`
baskets, the third line the `q` sets, all as numbers from 0 to `2^k - 1`.

### Output
One line with the count for each set.

> Start with the number of baskets equal to each set. Then go through the bits one by one: a set that
> has the bit also gets the count of the same set without it.
