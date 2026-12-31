Choose two numbers of a list so that their xor is as large as possible.

### Input
The first line has `n` (2 ≤ n ≤ 10^5). The second line has `n` integers from 0 to 10^9.

### Output
The largest value of `a[i] xor a[j]` with `i ≠ j`.

> Store the numbers as paths of bits in a tree. For each number, walk down and take the opposite bit
> whenever you can.
