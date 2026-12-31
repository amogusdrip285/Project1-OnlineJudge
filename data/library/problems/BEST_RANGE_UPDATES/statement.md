One number of a row changes at a time. After every change, what is the largest sum of a range of
neighbouring numbers? An empty range with the sum 0 is allowed.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers with absolute value at
most 10^9. Each of the next `q` lines has `i` and `x`: the number at position `i` becomes `x` (|x| ≤ 10^9).

### Output
The largest sum after each change.

> For a block, store four values: its sum, its best beginning, its best end and its best range. How do two
> neighbouring blocks combine?
