`n` plants stand in a row. Every day for `m` days you water `w` neighbouring plants, and each of
them grows by 1. You want the smallest plant to be as tall as possible in the end. How tall can it
be?

### Input
The first line has `n`, `m` and `w` (1 ≤ w ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). The second line has the
heights of the plants, from 1 to 10^9.

### Output
The largest possible height of the smallest plant.

> Guess the height. Then go from left to right: a plant that is still too small must be watered by
> ranges that start at it. A difference array keeps track of them.
