Cut a row of `n` numbers into groups of neighbouring numbers. A group with the sum `s` costs `s² + c`. What
is the smallest total cost?

### Input
The first line has `n` and `c` (1 ≤ n ≤ 10^5, 0 ≤ c ≤ 10^12). The second line has `n` integers from 0 to
10^4.

### Output
The smallest total cost. It fits in a signed 64-bit integer.

> Write the cost for a last group that starts after position `j`. For a fixed `j` it is a line in the prefix
> sum, so you need the smallest value of many lines.
