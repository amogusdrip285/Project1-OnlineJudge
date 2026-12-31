A fence has `n` boards, all white (colour 0). Handle `q` orders: `1 l r c` paints the boards `l` to
`r` in colour `c`; `2 l r` asks for the largest colour number on the boards `l` to `r`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Each of the next `q` lines has one order (1 ≤ l ≤
r ≤ n, 0 ≤ c ≤ 10^9). There is at least one question.

### Output
One line with the answer to each question.

> Write a colour only at the large nodes of a segment tree, and pass it down to the children when you
> need to look inside.
