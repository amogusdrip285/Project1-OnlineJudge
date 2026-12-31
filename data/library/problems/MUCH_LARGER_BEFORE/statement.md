In a list of prices, a pair of days `i < j` is a crash if the price on day `i` was more than twice
the price on day `j`. How many such pairs are there?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` prices from 1 to 10^9.

### Output
The number of pairs.

> Use merge sort. Before you merge two sorted halves, count the pairs between them with two pointers.
