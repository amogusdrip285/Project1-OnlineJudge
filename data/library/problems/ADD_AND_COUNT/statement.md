Handle `q` orders on a list of points: `1 l r x` adds `x` to all numbers from position `l` to
position `r`; `2 l r x` asks how many numbers from position `l` to position `r` are equal to `x`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 3 · 10^4). The second line has `n` integers. Each of the
next `q` lines has one order. All values are from -10^9 to 10^9. There is at least one question.

### Output
One line with the answer to each question.

> For each block, keep a sorted copy and one number that was added to the whole block. Only the two
> blocks at the ends of a range must be rebuilt.
