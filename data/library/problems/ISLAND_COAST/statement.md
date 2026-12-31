A map consists of land `#` and water `.`. Everything outside the map is water. How long is the
longest coast of a single island? The coast is the number of sides between a land square and water.
Land squares belong to the same island if they share a side.

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 500). Then come `n` lines with `m` characters each.

### Output
The length of the longest coast, or 0 if there is no land.

> Visit an island square by square. Each of the four sides of a square either leads to more land or
> belongs to the coast.
