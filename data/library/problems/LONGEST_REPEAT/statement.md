Find the longest piece of a text that occurs at least twice in it. The two places may overlap. If
there are several, take the one that begins first.

### Input
One text with at most 10^5 small letters.

### Output
The piece, or `-1` if no letter occurs twice.

> If a piece of length `k` occurs twice, then so does one of length `k - 1`. So search for the length
> and compare pieces by their hashes.
