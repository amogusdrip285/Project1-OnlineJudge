A garden is a grid of `n` times `m` beds. `k` sunshades are put up; each covers a rectangle of beds.
How many beds still get sun, and how many sunshades lie over the darkest bed?

### Input
The first line has `n`, `m` and `k` (1 ≤ n, m ≤ 500, 1 ≤ k ≤ 10^5). Each of the next `k` lines has
`y1 x1 y2 x2`: the shade covers the rows `y1` to `y2` and the columns `x1` to `x2` (1 ≤ y1 ≤ y2 ≤ n,
1 ≤ x1 ≤ x2 ≤ m).

### Output
The number of beds without any shade, and the largest number of shades over one bed.

> In two dimensions, a rectangle changes four corners of the difference array.
