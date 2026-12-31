`n` equal candies are shared among `k` children. Child `i` may get none, but at most `c_i` candies.
In how many ways can all candies be shared?

### Input
The first line has `n` and `k` (0 ≤ n ≤ 10^9, 1 ≤ k ≤ 16). The second line has the `k` limits `c_i`
from 0 to 10^9.

### Output
The number of ways modulo 1000000007.

> Without limits it is easy. Choose a set of children who break their limit: give each of them
> `c_i + 1` candies first and share the rest freely. Add or subtract, depending on the size of the
> set.
