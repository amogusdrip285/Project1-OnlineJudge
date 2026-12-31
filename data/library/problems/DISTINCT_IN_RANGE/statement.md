Answer many questions about a list: how many different values are there from position `l` to position `r`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 50000). The second line has `n` integers from 1 to 10^9. Each of
the next `q` lines has `l` and `r` (1 ≤ l ≤ r ≤ n).

### Output
For each question, the number of different values on its own line.

> All questions are known from the start, so you can choose the order in which you answer them. Sort them
> by the block of `l`, then by `r`, and move both ends step by step.
