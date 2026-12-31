There are `n` heaps of stones and a set `S` of numbers. In each turn, a player chooses a heap and
removes `s` stones from it, where `s` is a number from `S`. Whoever cannot move loses. Who wins if
both play perfectly?

### Input
The first line has `k` and the `k` different numbers of the set `S` (1 ≤ k ≤ 50, numbers from 1 to
10^4). The second line has `t` (1 ≤ t ≤ 1000). Each game has one line: `n` (1 ≤ n ≤ 100) and the
sizes of the heaps, from 0 to 10^4.

### Output
One line with `FIRST` or `SECOND` for each game.

> Every heap has a Grundy number: the smallest number that is not among the Grundy numbers you can
> move to. Combine the heaps with XOR.
