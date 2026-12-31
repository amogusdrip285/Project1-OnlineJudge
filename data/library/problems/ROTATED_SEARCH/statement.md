A list of different numbers was sorted from small to large. Then it was cut in two parts and the parts were
swapped, so `1 2 4 6 9` may have become `6 9 1 2 4`. For each question `x`, find the position of `x`.

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has the `n` different numbers after the
swap, with absolute value at most 10^9. One part may have been empty. The third line has the `q` questions.

### Output
For each question, a line with the position, counted from 1, or `-1` if `x` does not occur.

> First find the smallest number with a binary search: compare the middle with the last number. Then search in
> the correct part.
