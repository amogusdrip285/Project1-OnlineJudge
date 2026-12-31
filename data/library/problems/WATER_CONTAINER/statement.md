`n` walls stand in a row, one metre apart. Two walls at positions `i < j` hold `(j - i) · min(h[i], h[j])`
litres of water between them; the walls in between don't matter. How much can the best pair hold?

### Input
The first line has `n` (2 ≤ n ≤ 10^5). The second line has the heights of the walls, from 0 to 10^9.

### Output
The largest amount of water.

> Start with the outer two walls. The lower one can never be part of a better pair, so leave it out.
