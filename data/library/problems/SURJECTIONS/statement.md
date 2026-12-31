`n` different toys are put into `k` different boxes, and no box stays empty. In how many ways is
this possible?

### Input
One line with `n` and `k` (1 ≤ n ≤ 10^9, 1 ≤ k ≤ 10^5).

### Output
The number of ways modulo 1000000007.

> There are `k^n` ways if boxes may be empty. Subtract those where a certain box is empty, then add
> those where two certain boxes are empty, and so on.
