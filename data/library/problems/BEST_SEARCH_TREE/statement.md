The numbers 1 to `n` are stored in a binary search tree. Number `i` is looked up `f_i` times.
Looking up a number costs its depth, where the root has the depth 1. What is the smallest total
cost, if you choose the best tree?

### Input
The first line has `n` (1 ≤ n ≤ 2000). The second line has the numbers `f_i` from 0 to 10^6.

### Output
The smallest total cost.

> Trying every root for every range takes about `n^3` steps. Knuth's observation: the best root for a
> range lies between the best roots of the two ranges that are shorter by one.
