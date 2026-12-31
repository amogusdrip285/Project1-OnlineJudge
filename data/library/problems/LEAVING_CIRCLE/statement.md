`n` numbered cards lie in a row. `n` times, somebody takes the `k`-th card of those that are left. Which
cards are taken?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has the numbers on the cards, from 1 to 10^9. The
third line has the `n` values of `k`; each one is at most the number of cards that are left at that time.

### Output
The numbers on the taken cards, in the order in which they are taken.

> Keep a 1 for every card that is left and a 0 for every taken card. Go down the segment tree to find the
> `k`-th 1.
