How many ranges of neighbouring numbers add up to exactly `s`?

### Input
The first line has `n` and `s` (1 ≤ n ≤ 10^5, |s| ≤ 10^14). The second line has `n` integers with absolute
value at most 10^9.

### Output
The number of ranges.

> The sum of a range is the difference of two prefix sums. While you walk to the right, remember how often
> each prefix sum has occurred.
