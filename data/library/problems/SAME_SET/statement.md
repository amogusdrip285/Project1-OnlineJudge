A row of `n` cards has a number on each card. Answer many questions: do two blocks of the row hold the same
cards, when the order doesn't matter? A number that appears twice in one block must also appear twice in the
other.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers from 1 to 10^9. Each of
the next `q` lines has `a`, `b` and `k`: compare the `k` cards from position `a` with the `k` cards from
position `b` (1 ≤ a, b and a + k - 1, b + k - 1 ≤ n, k ≥ 1).

### Output
For each question, `YES` or `NO`.

> Give every number a random 64-bit value. What can you say about the sum of the values in a block?
