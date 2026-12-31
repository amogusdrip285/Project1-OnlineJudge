Two players write `X` and `O` on a board with 3 rows and 3 columns. `X` begins, then they take
turns. Whoever has three in a row, column or diagonal wins, and the game ends. What is the state of
the game?

### Input
Three lines with three characters each: `X`, `O` or `.` for a free square. The position comes from a
real game.

### Output
`X` or `O` if this player has won, `DRAW` if the board is full without a winner, and `OPEN`
otherwise.
