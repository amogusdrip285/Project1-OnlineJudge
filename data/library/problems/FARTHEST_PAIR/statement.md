Find the largest distance between two of `n` given points. Print its square.

### Input
The first line has `n` (2 ≤ n ≤ 10^5). Each of the next `n` lines has the coordinates of a point,
from -10^9 to 10^9.

### Output
The square of the largest distance.

> Both points are corners of the convex hull. Walk around the hull with two opposite pointers
> (rotating calipers): the area of a triangle tells you when to move the second one.
