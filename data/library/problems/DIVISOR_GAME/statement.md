Two players share a number `n`. In each turn, a player chooses a divisor `d` of the current number
with `d < n` and subtracts it. Whoever cannot move loses; that happens at 1. A perfect winner wants
to win as fast as possible, a perfect loser wants to hold out as long as possible. Who wins, and
after how many moves?

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each of the next `t` lines has an integer `n` (1 ≤ n ≤
50000).

### Output
One line per game: `FIRST` or `SECOND` and the number of moves.

> Store two things for each number: who wins, and how many moves it takes. Go through the multiples of
> each `d` as in the sieve.
