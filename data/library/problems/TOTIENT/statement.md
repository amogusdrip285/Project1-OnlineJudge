Two numbers have nothing in common if 1 is their only common divisor. How many numbers from 1 to `n`
have nothing in common with `n`? (This is Euler's function φ.)

### Input
The first line has `t` (1 ≤ t ≤ 100). Each of the next `t` lines has an integer `n` (1 ≤ n ≤ 10^9).

### Output
One line with the count for each number.

> If `p` is a prime factor of `n`, then exactly one of every `p` numbers is divisible by `p`. So
> multiply `n` by `(p - 1) / p` for each different prime factor.
