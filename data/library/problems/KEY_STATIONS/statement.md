A metro has `n` stations and `m` two-way lines between them, and it is connected. A station is important if
closing it separates some of the other stations from each other. Which stations are important?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `m` lines has a line between
two different stations.

### Output
The first line has the number of important stations. The second line lists them from small to large (empty
if there is none).

> These are the articulation points. In a depth-first search, compare when a station was found with the
> earliest station that the part below a child can reach.
