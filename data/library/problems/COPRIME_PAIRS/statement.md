How many pairs of the given numbers have no common divisor except 1?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` integers from 1 to 10^6.

### Output
The number of pairs of positions `i < j` with `gcd(a[i], a[j]) = 1`.

> For every `d`, count the numbers that are divisible by `d`. Start with the largest `d` to find how many
> pairs have exactly the greatest common divisor `d`.
