In a league of `n` teams, each win gives one point, and there are no draws. You know the points so
far and how many matches each two teams still play against each other. Which teams can still finish
with at least as many points as every other team?

### Input
The first line has `n` (2 ≤ n ≤ 20). The second line has the points of the teams, from 0 to 1000.
Each of the next `n` lines has `n` numbers from 0 to 50: number `j` in row `i` tells how many
matches `i` and `j` still play. The table is symmetric, with zeros on the diagonal.

### Output
One line with `YES` or `NO` for each team.

> Let the team win all its matches. The points of the other matches must be shared so that nobody gets
> more: points flow from the matches through the teams, and every team has a limit.
