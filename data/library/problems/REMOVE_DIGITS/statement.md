Cross out exactly `k` digits of a number so that the remaining number is as small as possible. The
order of the digits stays the same.

### Input
One line with the number (1 to 10^5 digits, no leading zeros) and `k` (0 ≤ k ≤ number of digits).

### Output
The smallest possible number without leading zeros. If no digit is left, print `0`.

> A digit should go if a smaller digit follows it directly. With a stack you find all these places in
> one pass.
