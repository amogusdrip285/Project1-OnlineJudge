Answer `q` questions: how many numbers from position `l` to position `r` are at most `x`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers. Each of the next
`q` lines has `l`, `r` and `x` (1 ≤ l ≤ r ≤ n). All values are from 0 to 10^9.

### Output
One line with the count for each question.

> You know all questions in advance. Answer them in the order of `x`, and put each number into a
> Fenwick tree just before it is needed.
