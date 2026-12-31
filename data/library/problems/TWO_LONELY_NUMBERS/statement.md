In a list, every number occurs exactly twice, except for two different numbers that occur only once.
Find these two.

### Input
The first line has the even number `n` (2 ≤ n ≤ 10^5). The second line has `n` integers from 0 to
10^18.

### Output
The two numbers, the smaller one first.

> The XOR of all numbers is the XOR of the two you want. Take a digit where it has a 1: there the two
> numbers differ, so it splits the list into two easier lists.
