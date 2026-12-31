For every range of a list, multiply its largest number by its smallest number. What is the sum of
all these products?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` integers from 0 to 10^9.

### Output
The sum modulo 1000000007.

> Cut the list in the middle and look at the ranges that cross the cut. When the left end moves away,
> the places up to which the left part decides the maximum and the minimum only move to the right. In
> between, prefix sums help.
