For each pair of line segments, say whether they have at least one point in common. Touching counts.

### Input
The first line has `t` (1 ≤ t ≤ 10^5). Each of the next `t` lines has eight integers
`x1 y1 x2 y2 x3 y3 x4 y4`: the first segment goes from point 1 to point 2, the second one from point 3 to
point 4. Absolute values are at most 10^9 and the two ends of a segment are different.

### Output
`YES` or `NO` for each pair.

> The cross product tells on which side of a line a point lies. Treat the case where all four points lie on
> one line separately.
