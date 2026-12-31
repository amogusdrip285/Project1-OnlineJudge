A bar chart has `n` bars of width 1 next to each other. What is the area of the largest rectangle that fits
inside the bars?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the heights, from 0 to 10^9.

### Output
The largest area.

> For each bar, take a rectangle with exactly that height. It ends at the first lower bar on each side, which
> a stack finds quickly.
