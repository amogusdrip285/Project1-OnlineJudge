`m` roads between `n` places are opened one after the other. For each question `x y z`: two friends
start at `x` and `y` and want to visit at least `z` different places together, counting the starts.
After how many opened roads is this possible for the first time?

### Input
The first line has `n` and `m` (3 ≤ n ≤ 5 · 10^4, 2 ≤ m ≤ 5 · 10^4). Each of the next `m` lines has
a road between two places, in the order of opening. With all roads, every place can be reached. The
next line has `q` (1 ≤ q ≤ 5 · 10^4). Each of the next `q` lines has `x`, `y` and `z` (x ≠ y, 3 ≤ z
≤ n).

### Output
One line with the number of roads for each question.

> For a fixed number of roads, look at the groups of `x` and `y`: add their sizes, or take one if it
> is the same group. Run all binary searches at once with a disjoint-set structure.
