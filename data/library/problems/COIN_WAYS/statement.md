You have coins of `n` different values, as many of each as you like. In how many ways can you pay exactly
`s`? The order of the coins doesn't matter.

### Input
The first line has `n` and `s` (1 ≤ n ≤ 100, 1 ≤ s ≤ 10^5). The second line has the `n` different values,
from 1 to 10^5.

### Output
The number of ways, modulo 10^9 + 7.

> Add the kinds of coins one after another. That way `1 + 2` and `2 + 1` are not counted twice.
