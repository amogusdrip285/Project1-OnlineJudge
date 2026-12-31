A city has streets from west to east and streets from south to north. At how many places does a street of
one kind meet one of the other kind? Touching with an end counts too.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has `x1 y1 x2 y2`, the ends of a street,
with coordinates from 0 to 10^6. Either `y1 = y2` and `x1 < x2`, or `x1 = x2` and `y1 < y2`. Two streets of
the same kind never have a point in common.

### Output
The number of meeting points.

> Move a vertical line to the right. Keep the heights of the west-east streets that it touches, and count them
> in a range for each south-north street.
