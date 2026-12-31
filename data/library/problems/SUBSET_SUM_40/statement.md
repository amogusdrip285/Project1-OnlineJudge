In how many ways can you choose some of `n` numbers so that they add up to exactly `s`? Choices that
use different positions are different.

This is the same question as "Subsets with a given sum", but now there are too many subsets to try them
all.

### Input
The first line has `n` and `s` (1 ≤ n ≤ 36, 0 ≤ s ≤ 10^11). The second line has `n` integers from 1 to
10^9.

### Output
The number of ways.

> Split the numbers into two halves of 18. Each half has only 262144 subsets.
