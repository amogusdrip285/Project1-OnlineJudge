Numbers arrive one by one. After each one, print the median of all numbers so far: the middle one when
they are sorted. When there is an even count, take the smaller of the two middle numbers.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). The second line has `n` integers with absolute value at most
10^9.

### Output
`n` numbers on one line: the median after each number.

> Keep the smaller half in one heap and the larger half in another.
