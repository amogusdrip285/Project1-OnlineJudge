How many points do two circles have in common?

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each of the next `t` lines has two circles: `x1`, `y1`, `r1`,
`x2`, `y2` and `r2`. The coordinates are from -10^9 to 10^9, the radii from 1 to 10^9.

### Output
One line per question with the number of common points, or `-1` if the circles are equal.

> Compare the distance of the centres with `r1 + r2` and `|r1 - r2|`. Compare the squares, so that you
> don't need roots.
