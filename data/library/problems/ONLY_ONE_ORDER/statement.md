In a tournament, some pairs of players have met, and the better player always wins. After how many
of the matches is the complete ranking of all `n` players certain for the first time?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Each of the next `m` lines has the
winner and the loser of a match. The results don't contradict each other.

### Output
The smallest number of matches after which the ranking is certain, or `-1` if it is never certain.

> The ranking is certain exactly if each player has beaten the next one directly. If the ranking is
> certain in the end, you know the order and can look for these matches.
