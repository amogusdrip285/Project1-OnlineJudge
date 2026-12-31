A company can take on `n` projects. Project `i` earns `p[i]` coins, but it needs some machines. Machine `j`
costs `c[j]` coins once and can then be used for all projects. Choose the projects so that the profit is as
large as possible.

### Input
The first line has `n` and `m`, the numbers of projects and machines (1 ≤ n, m ≤ 100). The second line has
`p[1], …, p[n]` and the third line `c[1], …, c[m]`, all from 1 to 10^9. Line `i` of the next `n` lines
describes project `i`: the number `k` of machines that it needs (0 ≤ k ≤ m) and then their `k` different
numbers.

### Output
The largest profit. It is 0 if no project is worth it.

> Start with the sum of all earnings. You lose the earnings of every project you skip and the price of every
> machine you buy: that is a minimum cut.
