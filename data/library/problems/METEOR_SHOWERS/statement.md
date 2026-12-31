A round planet is divided into `m` sectors, each owned by one of `n` countries. `k` meteor showers
come one after the other. Shower `l r a` brings `a` grams of stardust to every sector from `l` to
`r`; if `l > r`, it goes over the sectors `l` to `m` and then 1 to `r`. Country `i` wants to collect
`p_i` grams on all its sectors together. After how many showers does it have enough?

### Input
The first line has `n`, `m` and `k` (1 ≤ n, m, k ≤ 5 · 10^4). The second line has the owners of the
sectors, the third line the wishes `p_i` (1 ≤ p_i ≤ 10^9). Each of the next `k` lines has a shower
`l r a` (1 ≤ l, r ≤ m, 1 ≤ a ≤ 10^9).

### Output
`n` lines: the number of showers for each country, or `-1` if it never has enough.

> A binary search for one country would replay all showers again and again. Do all binary searches at
> once: sort the countries by their middle and replay the showers only once per round.
