Coins lie on the steps 1 to `n` of a staircase. Two players take turns: a player chooses a step and
moves one or more of its coins down to the next lower step. Coins on step 0 (the floor) are out of
the game. Whoever cannot move loses. Who wins if both play perfectly?

### Input
The first line has `t` (1 ≤ t ≤ 1000). Each game has two lines: `n` (1 ≤ n ≤ 100), and the numbers
of coins on the steps 1 to `n`, from 0 to 10^9.

### Output
One line with `FIRST` or `SECOND` for each game.

> Coins on even steps don't matter: whenever the other player moves them down, you can move the same
> coins one step further. What is left is a well-known game.
