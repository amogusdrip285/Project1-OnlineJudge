`m` train lines run along a coast. Line `i` stops at all towns from `a_i` to `b_i`, so you can get
on and off anywhere in between. For `q` trips from town `x` to town `y`: how many trains do you need
at least?

### Input
The first line has `n`, `m` and `q` (2 ≤ n ≤ 10^5, 1 ≤ m, q ≤ 10^5). Each of the next `m` lines has
`a_i` and `b_i` (1 ≤ a_i < b_i ≤ n). Each of the next `q` lines has `x` and `y` (1 ≤ x < y ≤ n).

### Output
One line per trip with the smallest number of trains, or `-1` if it is impossible.

> For each town, how far do you get with one train? Then prepare how far you get with 2, 4, 8, …
> trains.
