Write down all orders of the numbers 1 to `n`, sorted like words in a dictionary: `1 2 3`, `1 3 2`, `2 1 3`,
… At which position, counted from 1, is the given order?

### Input
The first line has `n` (1 ≤ n ≤ 20). The second line has the numbers 1 to `n` in some order.

### Output
The position. It fits in a signed 64-bit integer.

> How many orders start with a smaller first number? Each choice leaves `(n-1)!` orders for the rest.
