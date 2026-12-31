Solve a system of `n` linear equations with `n` unknowns. All calculations are modulo the prime number
998244353.

### Input
The first line has `n` (1 ≤ n ≤ 200). Each of the next `n` lines has `n + 1` integers from 0 to 998244352:
the factors of `x[1], …, x[n]` and the right side.

### Output
`x[1], …, x[n]` if there is exactly one solution, `NONE` if there is no solution, or `MANY` if there are
several.

> Gaussian elimination: use one equation to remove an unknown from all the others. Dividing means multiplying
> by the inverse modulo the prime.
