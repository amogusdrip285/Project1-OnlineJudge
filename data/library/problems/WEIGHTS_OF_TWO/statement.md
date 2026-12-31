You have one weight of each kind: 1, 2, 4, 8, 16 grams and so on. To weigh exactly `n` grams, which
weights do you need? And which is the next larger number that needs the same number of weights?

### Input
One integer `n` (1 ≤ n ≤ 10^17).

### Output
The first line has the weights you need, from small to large. The second line has the smallest
number larger than `n` that needs equally many weights.

> Find the lowest block of ones in the binary form of `n`. Its highest one moves one place up, and the
> others move all the way down.
