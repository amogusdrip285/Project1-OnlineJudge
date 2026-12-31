`n` stones lie in a river, and stone `i` has `a_i` coins (a negative number means that you must
pay). You start on stone 1 and end on stone `n`; each jump goes 1 to `k` stones ahead. You collect
the coins of every stone you step on. How many coins can you have at most?

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 10^5). The second line has the numbers `a_i` from -10^9
to 10^9.

### Output
The largest number of coins.

> The best result at stone `i` is `a_i` plus the largest result of the last `k` stones. That is a
> sliding window maximum.
