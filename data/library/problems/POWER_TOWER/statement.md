Compute `a^(b^c)` modulo the prime number 1000000007. By definition `0^0 = 1`.

### Input
The first line has `t` (1 ≤ t ≤ 10^4). Each of the next `t` lines has `a`, `b` and `c` from 0 to
10^9.

### Output
One line with the result for each line.

> The exponent is far too large, but by Fermat's little theorem you only need it modulo 1000000006.
> Think about `a = 0` separately — this cannot happen for other `a`, because `a ≤ 10^9` is not
> divisible by the prime.
