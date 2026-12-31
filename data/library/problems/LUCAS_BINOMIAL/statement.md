In how many ways can you choose `k` of `n` things? Print the remainder when the answer is divided by
the prime `p`. Here `n` can be much larger than `p`.

### Input
The first line has the prime `p` (2 ≤ p ≤ 10^5) and the number of questions `t` (1 ≤ t ≤ 10^4). Each
of the next `t` lines has `n` and `k` (0 ≤ k ≤ n ≤ 10^18).

### Output
One line with the remainder for each question.

> `n!` contains the factor `p`, so you cannot divide by factorials. Lucas' theorem: write `n` and `k`
> in base `p`, and multiply the results for the single digits.
