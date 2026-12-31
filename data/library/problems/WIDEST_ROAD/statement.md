Each road between two towns carries trucks up to a certain weight. For `q` pairs of towns: what is
the heaviest truck that can drive from one to the other?

### Input
The first line has `n`, `m` and `q` (2 ≤ n ≤ 1000, 0 ≤ m ≤ 10^5, 1 ≤ q ≤ 10^5). Each of the next `m`
lines has `a`, `b` and the weight limit `w` (1 ≤ w ≤ 10^9) of a road. Each of the next `q` lines has
two different towns.

### Output
One line per pair: the weight of the heaviest truck, or `-1` if there is no way.

> Add the roads from the strongest to the weakest. The road that joins the groups of two towns for the
> first time gives the answer for all pairs between these groups.
