A board has the squares 1 to `n`. You start on square 1 and throw a die: you move 1 to 6 squares
ahead, but never past `n`. If you land at the start of a ladder or a snake, you must go to its end
at once. What is the smallest number of throws to reach square `n`?

### Input
The first line has `n` and `k` (2 ≤ n ≤ 10^5, 0 ≤ k < n / 2). Each of the next `k` lines has the
start and the end of a ladder or a snake. No square belongs to two of them, and neither 1 nor `n` is
a start.

### Output
The smallest number of throws, or `-1` if square `n` cannot be reached.

> Squares are places, and throws are steps. Breadth-first search finds the fewest steps.
