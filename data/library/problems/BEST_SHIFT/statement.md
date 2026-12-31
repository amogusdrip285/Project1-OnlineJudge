Put a pattern of the letters `a` and `b` over a longer text of the same letters. For each position, count
the letters that agree. Find the position with the most agreeing letters.

### Input
Two lines: the text and the pattern, each with 1 to 10^5 letters `a` or `b`. The pattern is not longer than
the text.

### Output
The best position, counted from 1, and the number of agreeing letters there. If several positions are
equally good, take the first.

> Count the agreements of the `a`s and of the `b`s separately. With a reversed pattern, each count is a
> product of two polynomials.
