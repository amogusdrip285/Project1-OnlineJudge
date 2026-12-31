A text consists of the first `k` letters of the alphabet. How many of its pieces of neighbouring
letters contain all `k` letters equally often?

### Input
The first line has `k` (1 ≤ k ≤ 26), the second line a text with at most 10^5 letters, all among the
first `k`.

### Output
The number of pieces.

> Count the letters up to each place, and subtract the count of the letter `a` from each. A piece is
> good exactly if these differences are the same at both ends. A hash of the differences is enough.
