You see the price of rice for `n` days. For each day, how many days in a row up to and including
this day was the price at most the price of this day?

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` prices from 1 to 10^9.

### Output
One line with the `n` numbers.

> Which earlier days still matter? Only those with a higher price than all days after them. Keep them
> on a stack.
