`n` piles of stones stand in a row. Merging two neighbouring piles costs as much as the new pile has stones.
Merge everything into one pile and pay as little as possible.

### Input
The first line has `n` (1 ≤ n ≤ 2000). The second line has the sizes of the piles, from 1 to 10^9.

### Output
The smallest total cost.

> For each range, remember where the best last cut is. By Knuth's optimization, it lies between the best cuts
> of the two ranges that are shorter by one pile.
