Handle `q` orders on a list: `1 i x` changes the number at position `i` to `x`; `2 l r` asks for the
sum `a_l - a_(l+1) + a_(l+2) - …` up to position `r`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers from 0 to 10^9.
Each of the next `q` lines has one order (1 ≤ i ≤ n, 0 ≤ x ≤ 10^9, 1 ≤ l ≤ r ≤ n). There is at least
one question.

### Output
One line with the answer to each question.

> Put the numbers at even positions into the tree with a minus sign. Then a question is a normal range
> sum, perhaps with the opposite sign.
