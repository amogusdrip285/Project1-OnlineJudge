A sea of `n` times `m` squares is all water. One after the other, single squares become land. After
each step, how many islands are there? Land squares belong to the same island if they share a side.

### Input
The first line has `n`, `m` and `k` (1 ≤ n, m ≤ 500, 1 ≤ k ≤ 10^5). Each of the next `k` lines has
the row and the column of the square that becomes land. A square that is already land can be named
again; then nothing changes.

### Output
One line with the number of islands after each step.

> New land first makes one more island. Then it joins with each neighbouring island, and each join of
> two different islands makes one fewer.
