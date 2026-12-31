You have two empty jugs that hold `a` and `b` litres, and a tap. One step fills a jug completely, empties a
jug completely, or pours from one jug into the other until one is empty or the other is full. How many steps
do you need until one of the jugs holds exactly `c` litres?

### Input
One line with `a`, `b` and `c` (1 ≤ a, b ≤ 1000, 0 ≤ c ≤ 1000).

### Output
The smallest number of steps, or `-1` if it is impossible.

> The amounts in the two jugs are the state. Search the states with breadth-first search.
