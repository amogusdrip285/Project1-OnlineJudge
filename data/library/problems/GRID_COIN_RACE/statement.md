A robot stands in the upper left field of a table of numbers. Two players take turns to move it one
field to the right or down. Whoever moves it onto a field gets the number of points on that field
(it can be negative). The game ends in the lower right field. How many points more than the second
player does the first player get if both play perfectly?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 500). Each of the next `n` lines has `m` integers from
-10^6 to 10^6. The number on the first field doesn't count.

### Output
The points of the first player minus those of the second.

> Think backwards: `lead[y][x]` is the lead that the player to move can get from this field on.
