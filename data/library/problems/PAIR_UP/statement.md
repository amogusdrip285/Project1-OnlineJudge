`n` people (an even number) form pairs for a dance. For each two people you know how well they dance
together. What is the largest total if everybody dances?

### Input
The first line has the even number `n` (2 ≤ n ≤ 18). Each of the next `n` lines has `n` integers
from 0 to 10^9: number `j` in row `i` tells how well `i` and `j` dance together. The table is
symmetric, with zeros on the diagonal.

### Output
The largest total.

> Take the free person with the smallest number and try every partner. So each set of free people only
> needs one short loop.
