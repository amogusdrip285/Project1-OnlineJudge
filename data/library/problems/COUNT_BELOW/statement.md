For each question `l r x`: how many numbers at the positions `l` to `r` are at most `x`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers with absolute value at
most 10^9. Each of the next `q` lines has `l`, `r` and `x` (1 ≤ l ≤ r ≤ n, |x| ≤ 10^9).

### Output
One line with the count for each question.

> You know all questions in advance. Answer them in the order of `x` and add the numbers to a Fenwick tree as
> they become small enough.
