A board of `n` × `m` cells starts with zeros. Each step adds `x` to every cell of a rectangle. Show the
board after all steps.

### Input
The first line has `n`, `m` and `q` (1 ≤ n, m ≤ 300, 1 ≤ q ≤ 10^5). Each of the next `q` lines has `a`, `b`,
`c`, `d` and `x`: the rectangle covers the rows `a` to `c` and the columns `b` to `d` (1 ≤ a ≤ c ≤ n, 1 ≤ b
≤ d ≤ m, |x| ≤ 10^6).

### Output
The `n` rows of the board.

> Change only four corners for each step, and add everything up once at the end.
