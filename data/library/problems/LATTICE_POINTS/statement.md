The corners of a field are points with integer coordinates; its border does not cross itself. A tree
stands at every point with integer coordinates. How many trees stand inside the field, and how many
exactly on the border?

### Input
The first line has `n` (3 ≤ n ≤ 10^5). Each of the next `n` lines has the coordinates of a corner,
in order around the field. All coordinates are from -10^9 to 10^9.

### Output
The number of trees inside and the number on the border.

> On the side from `P` to `Q` there are `gcd(|dx|, |dy|)` steps between trees. Pick's theorem connects
> the area with both numbers: `A = i + b/2 - 1`.
