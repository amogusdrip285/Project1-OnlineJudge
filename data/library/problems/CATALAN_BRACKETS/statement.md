A row of brackets is correct if every `(` has its own `)` to the right of it. You are given the beginning of
a row. In how many ways can it be continued to a correct row with exactly `n` pairs?

### Input
The first line has `n` (1 ≤ n ≤ 10^6). The second line has the beginning: 1 to 2n characters `(` or `)`.

### Output
The number of ways, modulo 10^9 + 7.

> Without the rule there are binomial many continuations. Those that break the rule can be matched with others
> by mirroring the row after the first mistake.
