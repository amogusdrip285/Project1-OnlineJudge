A field is a polygon whose sides don't cross. You know its corners in order. Compute twice its area, which
is always a whole number.

### Input
The first line has `n` (3 ≤ n ≤ 10^5). Each of the next `n` lines has a corner `x y` with absolute values at
most 10^9, clockwise or counter-clockwise.

### Output
Twice the area.

> Add up the cross products of neighbouring corners, `x1·y2 - x2·y1`. The sign depends on the direction.
> Partial sums can be larger than 64 bits, so measure all corners from the first one or use a larger type.
