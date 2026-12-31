Answer `q` questions about a list: how often does the most common number occur from position `l` to
position `r`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 5 · 10^4). The second line has `n` integers from 0 to
10^9. Each of the next `q` lines has `l` and `r` (1 ≤ l ≤ r ≤ n).

### Output
One line with the answer to each question.

> Answer the questions in a clever order (Mo's algorithm). Next to the count of each number, store how
> many numbers have each count. Then the maximum changes by at most 1 per step.
