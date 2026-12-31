Answer `q` questions about a row of towers: which tower from position `l` to position `r` is the
highest? If several are equally high, take the leftmost one.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` heights from 1 to 10^9.
Each of the next `q` lines has `l` and `r` (1 ≤ l ≤ r ≤ n).

### Output
One line with the position of the tower for each question.

> Store positions in the sparse table instead of heights.
