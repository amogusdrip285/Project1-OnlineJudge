Take every piece of `k` neighbouring letters of a text. How many different pieces are there, and how
often does the most common piece occur?

### Input
The first line has `k`, the second line a text with `n` small letters (1 ≤ k ≤ n ≤ 2 · 10^5).

### Output
The number of different pieces and the largest number of occurrences.

> Comparing pieces letter by letter is slow if `k` is large. Compute a number for each piece (a hash)
> from the number of the piece before.
