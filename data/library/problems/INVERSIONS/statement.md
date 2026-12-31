An inversion is a pair of positions `i < j` with `a[i] > a[j]`. The number of inversions says how far
a list is from being sorted: it is the number of swaps bubble sort makes.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` integers from 1 to 10^9.

### Output
The number of inversions.

> Merge sort can count them on the way: when a number from the right half is taken before the numbers
> left in the left half, it forms an inversion with each of those.
