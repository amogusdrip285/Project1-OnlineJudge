A frame with `n` rows and `n` columns contains tiles with the numbers 1 to `n^2 - 1` and one hole. A
tile next to the hole can slide into it. Can you reach the order `1, 2, 3, …` row by row, with the
hole in the lower right corner?

### Input
The first line has `t` (1 ≤ t ≤ 100). Each puzzle begins with a line with `n` (2 ≤ n ≤ 30). Then
come `n` lines with `n` numbers each; 0 is the hole.

### Output
One line with `YES` or `NO` for each puzzle.

> Every move swaps the hole with one tile. How do the parity of the permutation and the place of the
> hole change together? This gives a condition that can never be broken — and it is the only one.
